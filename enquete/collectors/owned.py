"""Volets I et III : posts des comptes suivis (ENGIE, partenaires RG, EDF, TotalEnergies)
et commentaires des posts liés au tournoi."""
from __future__ import annotations

import re

from enquete.collectors.base import Run, engagement, in_period, mentions_any, page_is_older_than
from enquete.config import Period
from enquete.normalize import (dig, fb_comment, fb_post, first, ig_comment, ig_post, li_company_post,
                               li_post_detail, to_int, tt_comment, tt_video, x_post, threads_post,
                               yt_comment, yt_video)
from enquete.scrapecreators import cursor_from, google_cursor, page_number
from enquete.storage import Item

PERIOD_BY_GROUP = {"cible": "dispositif", "contexte": "dispositif", "partenaire": "dispositif",
                   "concurrent": "concurrents"}


def collect_owned(run: Run, groupe: str, platforms: list[str], with_comments: bool = True,
                  comments_top_n: int | None = None) -> None:
    orgs = run.settings.organisations(groupe)
    if not orgs:
        print(f"Aucune organisation vérifiée pour le groupe « {groupe} » (voir config/comptes.yaml).")
        return
    for key, org in orgs.items():
        period = run.settings.period(PERIOD_BY_GROUP.get(org.get("groupe"), "dispositif"))
        print(f"→ {org.get('nom', key)} ({period.start} → {period.end})")
        for platform in platforms:
            fn = OWNED.get(platform)
            if fn is None:
                continue
            posts = run.guarded(f"{key}/{platform}/posts", fn, run, key, org, period) or []
            if not with_comments or not posts:
                continue
            targets = select_for_comments(run, posts, comments_top_n)
            for post in targets:
                run.guarded(f"{key}/{platform}/comments/{post.item_id}", COMMENTS[platform], run, key, post)


def select_for_comments(run: Run, posts: list[Item], top_n: int | None) -> list[Item]:
    keywords = run.settings.rg_keywords()
    rg_posts = [p for p in posts if p.kind == "post" and mentions_any(p, keywords)]
    rg_posts.sort(key=engagement, reverse=True)
    limit = top_n or int(run.settings.budget("posts_max_avec_commentaires", 80))
    return rg_posts[:limit]


def _track(run: Run, label: str, items: list[Item], period: Period) -> None:
    """Bilan par compte : pages lues, posts vus et gardés, dates couvertes (journalisé en fin de collecte)."""
    s = run.stats.setdefault(label, {"pages": 0, "vus": 0, "dans_periode": 0, "plus_ancien": None,
                                     "plus_recent": None})
    s["pages"] += 1
    s["vus"] += len(items)
    s["dans_periode"] += sum(1 for i in items if in_period(i, period))
    dates = sorted(i.published_at for i in items if i.published_at)
    if dates:
        s["plus_ancien"] = min(filter(None, [s["plus_ancien"], dates[0]]))
        s["plus_recent"] = max(filter(None, [s["plus_recent"], dates[-1]]))


def _max_pages(run: Run, key: str = "pages_max_posts", default: int = 8) -> int:
    return int(run.settings.budget(key, default))


# --- Instagram ---------------------------------------------------------------------

def ig_posts(run: Run, key: str, org: dict, period: Period) -> list[Item]:
    handle = org.get("instagram")
    if not handle:
        return []
    profile = run.client.get("/v1/instagram/profile", handle=handle, trim=True)
    followers = to_int(first(dig(profile, "data", "user", "edge_followed_by", "count"),
                             dig(profile, "user", "follower_count"), dig(profile, "follower_count")))
    ctx = run.ctx(org=key, org_handle=handle, followers=followers)
    kept: list[Item] = []
    for page in run.client.paginate("/v2/instagram/user/posts", {"handle": handle}, "next_max_id",
                                    cursor_from("next_max_id", more_flag="more_available"), _max_pages(run)):
        items = [ig_post(p, ctx) for p in page.get("items") or []]
        kept += run.save(i for i in items if in_period(i, period))
        _track(run, f"{key}/instagram", items, period)
        if page_is_older_than(items, period):
            break
    return kept


def ig_comments(run: Run, key: str, post: Item) -> None:
    ctx = run.ctx(org=key)
    for page in run.client.paginate("/v2/instagram/post/comments", {"url": post.url}, "cursor",
                                    cursor_from("cursor"), _max_pages(run, "pages_max_commentaires", 3)):
        run.save(ig_comment(c, post.item_id, ctx) for c in page.get("comments") or [])


# --- TikTok ------------------------------------------------------------------------

def tt_posts(run: Run, key: str, org: dict, period: Period) -> list[Item]:
    handle = org.get("tiktok")
    if not handle:
        return []
    kept: list[Item] = []
    followers = None
    for page in run.client.paginate("/v3/tiktok/profile/videos",
                                    {"handle": handle, "sort_by": "latest", "region": run.settings.country},
                                    "max_cursor", cursor_from("max_cursor", more_flag="has_more"), _max_pages(run)):
        awemes = page.get("aweme_list") or []
        if followers is None and awemes:
            followers = to_int(dig(awemes[0], "author", "follower_count"))
        ctx = run.ctx(org=key, org_handle=handle, followers=followers)
        items = [tt_video(a, ctx) for a in awemes]
        kept += run.save(i for i in items if in_period(i, period))
        _track(run, f"{key}/tiktok", items, period)
        if page_is_older_than(items, period):
            break
    return kept


def tt_comments(run: Run, key: str, post: Item) -> None:
    ctx = run.ctx(org=key)
    for page in run.client.paginate("/v1/tiktok/video/comments", {"url": post.url}, "cursor",
                                    cursor_from("cursor", more_flag="has_more"),
                                    _max_pages(run, "pages_max_commentaires", 3)):
        run.save(tt_comment(c, post.item_id, ctx) for c in page.get("comments") or [])


# --- LinkedIn ----------------------------------------------------------------------

def linkedin_slug(url: str | None) -> str | None:
    if not url:
        return None
    match = re.search(r"/company/([^/?#]+)", url)
    return match.group(1).lower() if match else None


def li_posts(run: Run, key: str, org: dict, period: Period) -> list[Item]:
    url = org.get("linkedin")
    slug = linkedin_slug(url)
    if not url or not slug:
        return []
    company = run.client.get("/v1/linkedin/company", url=url)
    followers = to_int(first(company.get("followers"), company.get("followerCount")))
    ctx = run.ctx(org=key, org_handle=slug, followers=followers)
    found: list[Item] = []
    # 1) Les 7 dernières pages de posts (limite LinkedIn)
    for page in run.client.paginate("/v1/linkedin/company/posts", {"url": url}, "page", page_number(7), 7):
        items = [li_company_post(p, ctx) for p in page.get("posts") or []]
        found += [i for i in items if in_period(i, period)]
        _track(run, f"{key}/linkedin", items, period)
        if page_is_older_than(items, period):
            break
    # 2) Posts plus anciens liés au tournoi, retrouvés par la recherche Google
    urls = {i.url for i in found if i.url}

    def _google(query: str) -> None:
        for page in run.client.paginate("/v1/google/search", {"query": query, "date_posted": "last-year"},
                                        "page", page_number(3), 3):
            for r in page.get("results") or []:
                u = r.get("url") or ""
                if f"/posts/{slug}_" in u and u not in urls:
                    urls.add(u)
                    found.append(Item(item_id=f"linkedin:post:pending:{u}", platform="linkedin", kind="post",
                                      collector=run.name, org=key, url=u))

    for query in (f'site:linkedin.com/posts/{slug} "Roland-Garros"', f'site:linkedin.com/posts/{slug} "Roland Garros"'):
        run.guarded(f"{key}/linkedin/google", _google, query)
    # 3) Détail de chaque post lié au tournoi (likes, commentaires visibles)
    keywords = run.settings.rg_keywords()
    final: list[Item] = []
    for item in found:
        needs_detail = item.item_id.startswith("linkedin:post:pending:") or mentions_any(item, keywords)
        if not needs_detail:
            final += run.save([item])
            continue
        detail = run.guarded(f"{key}/linkedin/post", run.client.get, "/v1/linkedin/post", url=item.url)
        if not detail:
            continue
        post, comments = li_post_detail(detail, ctx, org_slug=slug)
        post.followers = followers
        if in_period(post, period):
            final += run.save([post])
            run.save(comments)
    return final


def li_comments(run: Run, key: str, post: Item) -> None:
    """Les commentaires LinkedIn visibles sont déjà récupérés avec le détail du post."""
    return None


# --- Facebook ----------------------------------------------------------------------

def fb_posts(run: Run, key: str, org: dict, period: Period) -> list[Item]:
    url, page_id = org.get("facebook"), org.get("facebook_page_id")
    if not url and not page_id:
        return []
    ctx = run.ctx(org=key, org_handle=key)
    kept: list[Item] = []
    # Le paramètre pageId ne renvoie rien pour les pages de marque : on passe par l'URL de la page
    params = {"url": url or f"https://www.facebook.com/{page_id}"}
    for page in run.client.paginate("/v1/facebook/profile/posts", params, "cursor", cursor_from("cursor"),
                                    _max_pages(run)):
        items = [fb_post(p, ctx) for p in page.get("posts") or []]
        kept += run.save(i for i in items if in_period(i, period))
        _track(run, f"{key}/facebook", items, period)
        if page_is_older_than(items, period):
            break
    return kept


def fb_comments(run: Run, key: str, post: Item) -> None:
    ctx = run.ctx(org=key)
    for page in run.client.paginate("/v1/facebook/post/comments", {"url": post.url, "sort": "all"}, "cursor",
                                    cursor_from("cursor", more_flag="has_next_page"),
                                    _max_pages(run, "pages_max_commentaires", 3)):
        run.save(fb_comment(c, post.item_id, ctx) for c in page.get("comments") or [])


# --- YouTube -----------------------------------------------------------------------

def yt_posts(run: Run, key: str, org: dict, period: Period) -> list[Item]:
    handle = org.get("youtube")
    if not handle:
        return []
    ctx = run.ctx(org=key, org_handle=handle)
    listed: list[Item] = []
    for page in run.client.paginate("/v1/youtube/channel-videos", {"handle": handle, "sort": "latest"},
                                    "continuationToken", cursor_from("continuationToken"), _max_pages(run)):
        items = [yt_video(v, ctx) for v in page.get("videos") or []]
        listed += [i for i in items if in_period(i, period)]
        _track(run, f"{key}/youtube", items, period)
        if page_is_older_than(items, period):
            break
    keywords = run.settings.rg_keywords()
    kept: list[Item] = []
    for item in listed:
        if mentions_any(item, keywords):  # détail complet (likes, commentaires) pour les vidéos RG
            detail = run.guarded(f"{key}/youtube/video", run.client.get, "/v1/youtube/video", url=item.url)
            if detail:
                item = yt_video(detail, ctx)
        kept += run.save([item])
    return kept


def yt_comments(run: Run, key: str, post: Item) -> None:
    ctx = run.ctx(org=key)
    for page in run.client.paginate("/v1/youtube/video/comments", {"url": post.url, "order": "top"},
                                    "continuationToken", cursor_from("continuationToken"),
                                    _max_pages(run, "pages_max_commentaires", 3)):
        run.save(yt_comment(c, post.item_id, ctx) for c in page.get("comments") or [])


# --- X et Threads ------------------------------------------------------------------

def x_posts(run: Run, key: str, org: dict, period: Period) -> list[Item]:
    handle = org.get("x")
    if not handle:
        return []
    ctx = run.ctx(org=key, org_handle=handle)
    kept: list[Item] = []
    # Fil récent du compte, puis recherche indexée pour remonter à la période du tournoi
    recent = run.client.get("/v1/twitter/user-tweets", handle=handle, trim=True)
    tweets = recent.get("tweets") or recent.get("posts") or []
    kept += run.save(i for i in (x_post(t, ctx) for t in tweets) if in_period(i, period))
    for page in run.client.paginate("/v1/twitter/search/posts", {"query": f"from:{handle} Roland-Garros"},
                                    "cursor", google_cursor(), int(run.settings.budget("pages_max_recherche", 3))):
        kept += run.save(i for i in (x_post(p, ctx) for p in page.get("posts") or []) if in_period(i, period))
    return kept


def th_posts(run: Run, key: str, org: dict, period: Period) -> list[Item]:
    handle = org.get("threads")
    if not handle:
        return []
    ctx = run.ctx(org=key, org_handle=handle)
    data = run.client.get("/v1/threads/user/posts", handle=handle, trim=True)
    return run.save(i for i in (threads_post(p, ctx) for p in data.get("posts") or []) if in_period(i, period))


def _no_comments(run: Run, key: str, post: Item) -> None:
    return None


OWNED = {"instagram": ig_posts, "tiktok": tt_posts, "linkedin": li_posts, "facebook": fb_posts,
         "youtube": yt_posts, "x": x_posts, "threads": th_posts}
COMMENTS = {"instagram": ig_comments, "tiktok": tt_comments, "linkedin": li_comments, "facebook": fb_comments,
            "youtube": yt_comments, "x": _no_comments, "threads": _no_comments}
