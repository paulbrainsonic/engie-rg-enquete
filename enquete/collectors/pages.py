"""Volets III et IV : texte intégral des articles et des pages (newsrooms, pages partenaires,
programmes des candidats), et pages retirées retrouvées via la Wayback Machine."""
from __future__ import annotations

import json
from datetime import date

import requests
import trafilatura

from enquete.collectors.base import Run
from enquete.normalize import to_iso
from enquete.storage import Item

USER_AGENT = "Mozilla/5.0 (enquete-engie-rg; lecture de pages publiques)"


def extract(url: str, html: str | None = None) -> dict | None:
    if html is None:
        resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=30)
        if resp.status_code != 200:
            raise RuntimeError(f"HTTP {resp.status_code}")
        html = resp.text
    result = trafilatura.extract(html, url=url, output_format="json", with_metadata=True,
                                 include_comments=False, favor_precision=True)
    return json.loads(result) if result else None


def resolve_google_news(url: str) -> str:
    """Décode un lien Google News si le paquet optionnel googlenewsdecoder est installé."""
    if "news.google.com" not in url:
        return url
    try:
        from googlenewsdecoder import gnewsdecoder  # type: ignore
    except ImportError:
        return url
    decoded = gnewsdecoder(url)
    return decoded.get("decoded_url") if decoded.get("status") else url


def collect_articles(run: Run, limit: int = 500) -> None:
    """Ajoute le texte intégral aux articles de presse déjà repérés (collecteur `press`)."""
    done = {r["item_id"] for r in run.store.read_items(["articles"])}
    try:
        import googlenewsdecoder  # noqa: F401  (paquet optionnel)
        decoder = True
    except ImportError:
        decoder = False
    todo = [r for r in run.store.read_items(["press"]) if f"article_text:{r['url']}" not in done
            and (decoder or "news.google.com" not in (r.get("url") or ""))]
    print(f"{len(todo)} articles à extraire" + ("" if decoder else " (liens Google News ignorés : googlenewsdecoder absent)"))
    for row in todo[:limit]:
        url = resolve_google_news(row["url"])
        if "news.google.com" in url:
            continue
        data = run.guarded(f"article/{url}", extract, url)
        if not data:
            continue
        run.save([Item(
            item_id=f"article_text:{row['url']}", platform="press", kind="article", collector=run.name,
            query=row.get("query"), url=url, parent_id=row["item_id"], title=data.get("title") or row.get("title"),
            text=data.get("text"), published_at=to_iso(data.get("date")) or row.get("published_at"),
            author=data.get("sitename") or row.get("author"), author_is_public=True,
            extra={"theme": (row.get("extra") or {}).get("theme"), "origin": (row.get("extra") or {}).get("origin")},
        )])


def collect_pages(run: Run) -> None:
    conf = run.settings.watchlist
    for page in (conf.get("pages") or []) + (conf.get("candidats") or []):
        if not page.get("extraire"):
            continue
        data = run.guarded(f"page/{page['url']}", extract, page["url"])
        if data:
            run.save([Item(item_id=f"page:{page['url']}:{date.today().isoformat()}", platform="web", kind="page",
                           collector=run.name, url=page["url"], title=data.get("title"), text=data.get("text"),
                           published_at=to_iso(data.get("date")), extra={"tag": page.get("tag")})])


def _wayback_date(ts: str) -> str | None:
    if len(ts) < 8:
        return None
    return to_iso(f"{ts[:4]}-{ts[4:6]}-{ts[6:8]}T00:00:00+00:00")


def collect_wayback(run: Run, max_snapshots: int = 40) -> None:
    for entry in run.settings.watchlist.get("wayback") or []:
        params = {"url": entry["url"], "output": "json", "filter": "statuscode:200", "collapse": "urlkey",
                  "from": str(entry["de"]).replace("-", ""), "to": str(entry["a"]).replace("-", ""),
                  "limit": max_snapshots}
        resp = run.guarded(f"wayback/{entry['url']}", requests.get, "https://web.archive.org/cdx/search/cdx",
                           params=params, timeout=60, headers={"User-Agent": USER_AGENT})
        if resp is None or resp.status_code != 200 or not resp.text.strip():
            continue
        rows = resp.json()
        if len(rows) < 2:  # aucune capture pour ce motif
            continue
        header, snapshots = rows[0], rows[1:]
        for snap in snapshots:
            rec = dict(zip(header, snap))
            archived = f"https://web.archive.org/web/{rec['timestamp']}id_/{rec['original']}"
            data = run.guarded(f"wayback/{rec['original']}", extract, archived)
            if data:
                run.save([Item(item_id=f"wayback:{rec['timestamp']}:{rec['original']}", platform="web", kind="page",
                               collector=run.name, url=rec["original"], title=data.get("title"),
                               text=data.get("text"), published_at=_wayback_date(rec["timestamp"]),
                               extra={"wayback_url": archived, "wayback_ts": rec["timestamp"]})])
