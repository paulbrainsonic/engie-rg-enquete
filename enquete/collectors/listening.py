"""Volet II : écoute par mots-clés sur les plateformes (cercles 2 et 3).

Les recherches X, LinkedIn, hashtag et reels Instagram passent par l'index de Google
(ScrapeCreators) : elles remontent un échantillon des posts publics de moins d'un an.
"""
from __future__ import annotations

from enquete.collectors.base import Run, date_posted_option, engagement, in_period
from enquete.config import Period
from enquete.normalize import (ig_post, li_search_post, reddit_item, threads_post, tt_video, x_post,
                               yt_comment, yt_video)
from enquete.scrapecreators import cursor_from, google_cursor, page_number

CERCLES = {"2": ("cercle_2_pendant_rg", "ecoute_rg"), "3": ("cercle_3_annee", "annee")}

TIKTOK_DATES = [(1, "yesterday"), (7, "this-week"), (30, "this-month"), (90, "last-3-months"),
                (180, "last-6-months"), (100_000, "all-time")]
GOOGLE_DATES = [(7, "last-week"), (31, "last-month"), (366, "last-year")]
YOUTUBE_DATES = [(1, "today"), (7, "this_week"), (31, "this_month"), (366, "this_year")]


def collect_listening(run: Run, cercle: str, platforms: list[str] | None = None) -> None:
    section, period_name = CERCLES[cercle]
    conf = run.settings.requetes.get("ecoute", {}).get(section, {})
    period = run.settings.period(period_name)
    platforms = platforms or conf.get("plateformes") or ["tiktok", "x", "threads", "reddit", "linkedin",
                                                         "youtube", "instagram"]
    for query in conf.get("requetes", []):
        print(f"→ « {query} »")
        for platform in platforms:
            fn = SEARCH.get(platform)
            if fn:
                run.guarded(f"{platform}/{query}", fn, run, query, period)
    for tag in conf.get("hashtags", []):
        run.guarded(f"instagram/#{tag}", ig_hashtag, run, tag, period)
        run.guarded(f"tiktok/#{tag}", tt_hashtag, run, tag, period)


def _pages(run: Run) -> int:
    return int(run.settings.budget("pages_max_recherche", 3))


def _keep(items, period: Period):
    """Garde les éléments de la période ; ceux sans date sont gardés et marqués."""
    for item in items:
        if item.published_at is None:
            item.extra["date_inconnue"] = True
            yield item
        elif in_period(item, period):
            yield item


def tt_search(run: Run, query: str, period: Period) -> None:
    ctx = run.ctx(query=query)
    params = {"query": query, "date_posted": date_posted_option(period, TIKTOK_DATES),
              "sort_by": "relevance", "region": run.settings.country}
    for page in run.client.paginate("/v1/tiktok/search/keyword", params, "cursor", cursor_from("cursor"),
                                    _pages(run)):
        run.save(_keep((tt_video(v, ctx) for v in page.get("search_item_list") or []), period))


def tt_hashtag(run: Run, tag: str, period: Period) -> None:
    ctx = run.ctx(query=f"#{tag}")
    for page in run.client.paginate("/v1/tiktok/search/hashtag", {"hashtag": tag, "region": run.settings.country},
                                    "cursor", cursor_from("cursor"), _pages(run)):
        videos = page.get("aweme_list") or page.get("search_item_list") or []
        run.save(_keep((tt_video(v, ctx) for v in videos), period))


def ig_search(run: Run, query: str, period: Period) -> None:
    ctx = run.ctx(query=query)
    params = {"query": query, "date_posted": date_posted_option(period, GOOGLE_DATES)}
    for page in run.client.paginate("/v2/instagram/reels/search", params, "page", page_number(11), _pages(run)):
        run.save(_keep((ig_post(r, ctx) for r in page.get("reels") or []), period))


def ig_hashtag(run: Run, tag: str, period: Period) -> None:
    ctx = run.ctx(query=f"#{tag}")
    params = {"hashtag": tag, "date_posted": date_posted_option(period, GOOGLE_DATES)}
    for page in run.client.paginate("/v1/instagram/search/hashtag", params, "cursor", google_cursor(), _pages(run)):
        run.save(_keep((ig_post(p, ctx) for p in page.get("posts") or []), period))


def x_search(run: Run, query: str, period: Period) -> None:
    ctx = run.ctx(query=query)
    for page in run.client.paginate("/v1/twitter/search/posts", {"query": query}, "cursor", google_cursor(),
                                    _pages(run)):
        run.save(_keep((x_post(p, ctx) for p in page.get("posts") or []), period))


def threads_search(run: Run, query: str, period: Period) -> None:
    ctx = run.ctx(query=query)
    data = run.client.get("/v1/threads/search", query=query, trim=True)
    run.save(_keep((threads_post(p, ctx) for p in data.get("posts") or []), period))


def reddit_search(run: Run, query: str, period: Period) -> None:
    ctx = run.ctx(query=query)
    for kind in ("posts", "comments"):
        params = {"query": query, "filter": kind, "sort": "relevance", "timeframe": "year"}
        for page in run.client.paginate("/v1/reddit/search", params, "after", cursor_from("after"), _pages(run)):
            rows = page.get("posts") or page.get("comments") or []
            run.save(_keep((reddit_item(p, ctx) for p in rows), period))


def li_search(run: Run, query: str, period: Period) -> None:
    ctx = run.ctx(query=query)
    params = {"query": query, "date_posted": date_posted_option(period, GOOGLE_DATES)}
    for page in run.client.paginate("/v1/linkedin/search/posts", params, "cursor", google_cursor(), _pages(run)):
        run.save(_keep((li_search_post(p, ctx) for p in page.get("posts") or []), period))


def yt_search(run: Run, query: str, period: Period, comments_for_top: int = 3) -> None:
    ctx = run.ctx(query=query)
    params = {"query": query, "uploadDate": date_posted_option(period, YOUTUBE_DATES), "sortBy": "relevance",
              "region": run.settings.country}
    found = []
    for page in run.client.paginate("/v1/youtube/search", params, "continuationToken",
                                    cursor_from("continuationToken"), _pages(run)):
        rows = (page.get("videos") or []) + (page.get("shorts") or [])
        found += run.save(_keep((yt_video(v, ctx) for v in rows), period))
    found.sort(key=lambda i: i.views or 0, reverse=True)
    for video in found[:comments_for_top]:
        data = run.guarded(f"youtube/comments/{video.url}", run.client.get, "/v1/youtube/video/comments",
                           url=video.url, order="top")
        if data:
            run.save(yt_comment(c, video.item_id, ctx) for c in data.get("comments") or [])


SEARCH = {"tiktok": tt_search, "instagram": ig_search, "x": x_search, "threads": threads_search,
          "reddit": reddit_search, "linkedin": li_search, "youtube": yt_search}

__all__ = ["collect_listening", "engagement"]
