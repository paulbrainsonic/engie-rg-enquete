"""Volets I et III : publicités (Meta, LinkedIn, TikTok, Google/YouTube).

ATTENTION : les bibliothèques ne conservent les publicités qu'environ un an après leur
dernière diffusion. Les ads de Roland-Garros 2026 (mai-juin 2026) doivent être
collectées avant mai 2027.
"""
from __future__ import annotations

from datetime import datetime, time, timezone

import requests

from enquete.collectors.base import Run, ads_window
from enquete.config import env
from enquete.normalize import ad_google, ad_linkedin, ad_meta, ad_meta_official, ad_tiktok
from enquete.scrapecreators import cursor_from

PERIOD_BY_GROUP = {"cible": "dispositif", "contexte": "dispositif", "partenaire": "dispositif",
                   "concurrent": "concurrents"}

META_FIELDS = ",".join([
    "id", "page_id", "page_name", "ad_snapshot_url", "ad_creative_bodies", "ad_creative_link_titles",
    "ad_creative_link_captions", "ad_delivery_start_time", "ad_delivery_stop_time", "publisher_platforms",
    "eu_total_reach", "target_ages", "target_gender", "target_locations",
    "age_country_gender_reach_breakdown", "beneficiary_payers",
])


def collect_ads(run: Run, groupe: str, libraries: list[str], linkedin_details: int = 40) -> None:
    for key, org in run.settings.organisations(groupe).items():
        period = run.settings.period(PERIOD_BY_GROUP.get(org.get("groupe"), "dispositif"))
        start, end = ads_window(period)
        if start > end:
            print(f"  ! {key} : période hors de la fenêtre d'un an des bibliothèques publicitaires")
            continue
        print(f"→ {org.get('nom', key)} : ads du {start} au {end}")
        if "meta" in libraries:
            run.guarded(f"{key}/meta", meta_ads, run, key, org, start, end)
        if "meta_officiel" in libraries and env("META_ACCESS_TOKEN"):
            run.guarded(f"{key}/meta_officiel", meta_official_ads, run, key, org, start, end)
        if "linkedin" in libraries:
            run.guarded(f"{key}/linkedin", linkedin_ads, run, key, org, start, end, linkedin_details)
        if "tiktok" in libraries:
            run.guarded(f"{key}/tiktok", tiktok_ads, run, key, org, start, end)
        if "google" in libraries:
            run.guarded(f"{key}/google", google_ads, run, key, org, start, end)


def _pages(run: Run) -> int:
    return int(run.settings.budget("pages_max_posts", 8))


def meta_ads(run: Run, key: str, org: dict, start, end) -> None:
    params = {"country": run.settings.country, "status": "ALL", "start_date": start.isoformat(),
              "end_date": end.isoformat(), "sort_by": "total_impressions"}
    if org.get("facebook_page_id"):
        params["pageId"] = org["facebook_page_id"]
    else:
        params["companyName"] = org.get("recherche") or org.get("nom")
        print(f"  (meta) pas de facebook_page_id pour {key} : recherche par nom, moins fiable")
    ctx = run.ctx(org=key)
    for page in run.client.paginate("/v1/facebook/adLibrary/company/ads", params, "cursor", cursor_from("cursor"),
                                    _pages(run)):
        run.save(ad_meta(r, ctx) for r in page.get("results") or [])


def meta_official_ads(run: Run, key: str, org: dict, start, end) -> None:
    """API officielle Meta Ad Library : ajoute la couverture UE et la répartition âge × genre × pays."""
    version = env("META_API_VERSION") or "v26.0"
    params = {
        "access_token": env("META_ACCESS_TOKEN", required=True),
        "ad_reached_countries": f'["{run.settings.country}"]',
        "ad_active_status": "ALL",
        "ad_delivery_date_min": start.isoformat(),
        "ad_delivery_date_max": end.isoformat(),
        "fields": META_FIELDS,
        "limit": 100,
    }
    if org.get("facebook_page_id"):
        params["search_page_ids"] = f'[{org["facebook_page_id"]}]'
    else:
        params["search_terms"] = org.get("recherche") or org.get("nom")
    url = f"https://graph.facebook.com/{version}/ads_archive"
    ctx = run.ctx(org=key)
    for _ in range(_pages(run)):
        resp = requests.get(url, params=params, timeout=60)
        resp.raise_for_status()
        data = resp.json()
        run.store.append_raw(run.raw_file, {"path": "meta_official/ads_archive", "data": data})
        run.save(ad_meta_official(r, ctx) for r in data.get("data") or [])
        url = (data.get("paging") or {}).get("next")
        if not url:
            break
        params = {}


def linkedin_ads(run: Run, key: str, org: dict, start, end, max_details: int) -> None:
    params = {"company": org.get("linkedin_annonceur") or org.get("recherche") or org.get("nom"),
              "countries": run.settings.country, "startDate": start.isoformat(), "endDate": end.isoformat()}

    def _next(data: dict, _i: int):
        return None if data.get("isLastPage") else data.get("paginationToken")

    ctx = run.ctx(org=key)
    ads = []
    for page in run.client.paginate("/v1/linkedin/ads/search", params, "paginationToken", _next, _pages(run)):
        ads += run.save(ad_linkedin(r, ctx) for r in page.get("ads") or [])
    # Le détail apporte le ciblage et, pour l'UE, les fourchettes d'impressions
    for ad in ads[:max_details]:
        if not ad.url:
            continue
        detail = run.guarded(f"{key}/linkedin/ad", run.client.get, "/v1/linkedin/ad", url=ad.url)
        if detail:
            enriched = ad_linkedin(detail, ctx)
            enriched.item_id = ad.item_id
            enriched.extra["detail"] = True
            run.store.write_items(run.name, [enriched])


def tiktok_ads(run: Run, key: str, org: dict, start, end) -> None:
    to_ts = lambda d, t: int(datetime.combine(d, t, tzinfo=timezone.utc).timestamp())  # noqa: E731
    params = {"advertiser_name": org.get("tiktok_annonceur") or org.get("recherche") or org.get("nom"),
              "region": run.settings.country, "ad_status": "all", "sort": "last_shown_date,desc",
              "start_time": to_ts(start, time.min), "end_time": to_ts(end, time.max)}
    ctx = run.ctx(org=key)
    for page in run.client.paginate("/v1/tiktok/ad-library/search", params, "cursor",
                                    cursor_from("cursor", more_flag="has_more"), _pages(run)):
        run.save(ad_tiktok(r, ctx) for r in page.get("ads") or [])


def google_ads(run: Run, key: str, org: dict, start, end) -> None:
    if not org.get("domaine"):
        return
    params = {"domain": org["domaine"], "region": run.settings.country, "start_date": start.isoformat(),
              "end_date": end.isoformat()}
    ctx = run.ctx(org=key)
    for page in run.client.paginate("/v1/google/company/ads", params, "cursor", cursor_from("cursor"),
                                    _pages(run)):
        run.save(ad_google(r, ctx) for r in page.get("ads") or [])
