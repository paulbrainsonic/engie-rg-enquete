"""Volet IV : veille presse.

Sources :
- Google News RSS (requêtes en français, découpées par mois avec after:/before:) : titres,
  médias et dates. Les liens sont des redirections Google ; le texte intégral vient des
  autres sources ou du décodage optionnel (paquet googlenewsdecoder).
- GDELT DOC 2.0 : listes d'articles sur les 3 derniers mois seulement ; courbes de volume
  et de tonalité sur toute l'année (modes timeline).
- Media Cloud (optionnel, clé gratuite MEDIACLOUD_API_KEY) : archive complète, par collection.
Aucune de ces sources ne consomme de crédits ScrapeCreators.
"""
from __future__ import annotations

import csv
import time
from datetime import date, datetime, timedelta, timezone
from urllib.parse import quote_plus, urlparse

import feedparser
import requests

from enquete.collectors.base import Run
from enquete.config import Period, env
from enquete.normalize import to_iso
from enquete.storage import Item

GDELT_URL = "https://api.gdeltproject.org/api/v2/doc/doc"
GDELT_PAUSE = 6  # GDELT limite à une requête toutes les 5 secondes
_last_gdelt = [0.0]


_gdelt_failures = [0]
GDELT_MAX_FAILURES = 3


def gdelt_get(params: dict) -> requests.Response:
    """Appel GDELT espacé. Après 3 requêtes refusées d'affilée (429), GDELT est considéré
    indisponible pour le reste de la collecte, au lieu de faire attendre des heures."""
    if _gdelt_failures[0] >= GDELT_MAX_FAILURES:
        raise RuntimeError("GDELT indisponible depuis cette machine (trop de refus 429) : étape ignorée")
    for attempt in range(2):
        wait = _last_gdelt[0] + GDELT_PAUSE - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        resp = requests.get(GDELT_URL, params=params, headers={"User-Agent": USER_AGENT}, timeout=60)
        _last_gdelt[0] = time.monotonic()
        if resp.status_code != 429:
            _gdelt_failures[0] = 0
            return resp
        time.sleep(20)
    _gdelt_failures[0] += 1
    return resp


USER_AGENT = "Mozilla/5.0 (enquete-engie-rg; veille presse)"


def month_slices(period: Period) -> list[tuple[date, date]]:
    slices, cur = [], period.start.replace(day=1)
    while cur <= period.end:
        nxt = (cur.replace(day=28) + timedelta(days=4)).replace(day=1)
        slices.append((max(cur, period.start), min(nxt - timedelta(days=1), period.end)))
        cur = nxt
    return slices


def collect_press(run: Run, sources: list[str], themes: list[str] | None = None, since_days: int | None = None) -> None:
    conf = run.settings.requetes.get("presse", {})
    period = run.settings.period("annee")
    if since_days:  # mode « veille quotidienne »
        today = date.today()
        period = Period(today - timedelta(days=since_days), today)
    for theme, queries in conf.items():
        if themes and theme not in themes:
            continue
        for query in queries:
            print(f"→ [{theme}] {query}")
            if "gnews" in sources:
                for start, end in month_slices(period):
                    run.guarded(f"gnews/{query}/{start}", gnews, run, theme, query, start, end)
            if "gdelt" in sources:
                run.guarded(f"gdelt/{query}", gdelt_articles, run, theme, query, period)
            if "mediacloud" in sources and env("MEDIACLOUD_API_KEY"):
                run.guarded(f"mediacloud/{query}", mediacloud_stories, run, theme, query, period)
    if "gdelt" in sources and not since_days:
        run.guarded("gdelt/timelines", gdelt_timelines, run, conf, run.settings.period("annee"))


def _article(run: Run, theme: str, query: str, url: str, title: str | None, published: str | None,
             source: str | None, origin: str, extra: dict | None = None) -> Item:
    return Item(
        item_id=f"press:article:{url}", platform="press", kind="article", collector=run.name,
        query=query, url=url, title=title, published_at=published, author=source, author_is_public=True,
        extra={"theme": theme, "source": source, "origin": origin, **(extra or {})},
    )


def gnews(run: Run, theme: str, query: str, start: date, end: date) -> None:
    q = f"{query} after:{start.isoformat()} before:{(end + timedelta(days=1)).isoformat()}"
    url = f"https://news.google.com/rss/search?q={quote_plus(q)}&hl=fr&gl=FR&ceid=FR:fr"
    resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=30)
    resp.raise_for_status()
    feed = feedparser.parse(resp.content)
    items = []
    for e in feed.entries:
        source = getattr(getattr(e, "source", None), "title", None) or e.get("source", {}).get("title")
        items.append(_article(run, theme, query, e.get("link"), e.get("title"), to_iso(e.get("published")),
                              source, "google_news"))
    run.save(items)


def _gdelt_dt(d: date, end: bool = False) -> str:
    return d.strftime("%Y%m%d") + ("235959" if end else "000000")


def gdelt_articles(run: Run, theme: str, query: str, period: Period) -> None:
    # La liste d'articles GDELT ne couvre que les 3 derniers mois
    today = date.today()
    start = max(period.start, today - timedelta(days=89))
    if start > period.end:
        return
    params = {"query": f'"{query}" sourcelang:french' if " " in query else f"{query} sourcelang:french",
              "mode": "artlist", "format": "json", "maxrecords": 250, "sort": "datedesc",
              "startdatetime": _gdelt_dt(start), "enddatetime": _gdelt_dt(min(period.end, today), end=True)}
    resp = gdelt_get(params)
    resp.raise_for_status()
    try:
        data = resp.json()
    except ValueError:  # GDELT renvoie du texte en cas de requête trop courte ou invalide
        raise RuntimeError(f"GDELT : réponse non JSON ({resp.text[:120]})")
    items = []
    for a in data.get("articles") or []:
        seen = a.get("seendate")  # ex. 20260601T101500Z
        published = None
        if seen:
            published = datetime.strptime(seen, "%Y%m%dT%H%M%SZ").replace(tzinfo=timezone.utc).isoformat()
        items.append(_article(run, theme, query, a.get("url"), a.get("title"), published, a.get("domain"), "gdelt",
                              {"language": a.get("language"), "sourcecountry": a.get("sourcecountry")}))
    run.save(items)


def gdelt_timelines(run: Run, conf: dict, period: Period) -> None:
    """Volume et tonalité par jour, par thème, écrits dans data/analysis/presse_gdelt_timelines.csv."""
    out = run.store.root / "analysis" / "presse_gdelt_timelines.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["theme", "requete", "mode", "date", "valeur"])
        for theme, queries in conf.items():
            for query in queries[:2]:  # deux requêtes représentatives par thème
                for mode in ("timelinevolraw", "timelinetone"):
                    params = {"query": f'"{query}" sourcelang:french' if " " in query else f"{query} sourcelang:french",
                              "mode": mode, "format": "json", "startdatetime": _gdelt_dt(period.start),
                              "enddatetime": _gdelt_dt(min(period.end, date.today()), end=True)}
                    resp = gdelt_get(params)
                    if resp.status_code != 200:
                        continue
                    try:
                        data = resp.json()
                    except ValueError:
                        continue
                    for series in data.get("timeline") or []:
                        for point in series.get("data") or []:
                            writer.writerow([theme, query, mode, point.get("date"), point.get("value")])


def mediacloud_stories(run: Run, theme: str, query: str, period: Period) -> None:
    import mediacloud.api  # dépendance optionnelle : pip install mediacloud

    collections = run.settings.enquete.get("presse", {}).get("mediacloud_collections") or []
    if not collections:
        raise RuntimeError("Renseigner presse.mediacloud_collections dans config/enquete.yaml "
                           "(identifiants des collections France sur search.mediacloud.org).")
    api = mediacloud.api.SearchApi(env("MEDIACLOUD_API_KEY", required=True))
    token, pages = None, 0
    while pages < 10:
        stories, token = api.story_list(query, period.start, period.end, collection_ids=collections,
                                        pagination_token=token)
        run.save(_article(run, theme, query, s.get("url"), s.get("title"), to_iso(str(s.get("publish_date") or "")),
                          s.get("media_name") or urlparse(s.get("url") or "").netloc, "mediacloud")
                 for s in stories)
        pages += 1
        if not token:
            break
