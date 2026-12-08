"""Transforme les réponses brutes des API en enregistrements `Item` pseudonymisés.

Chaque fonction est tolérante : un champ absent donne None, jamais une exception.
Les noms de champs suivent les réponses d'exemple de la documentation ScrapeCreators.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Any

from enquete.privacy import Pseudonymizer
from enquete.storage import Item


@dataclass
class Ctx:
    collector: str
    pseudo: Pseudonymizer
    org: str | None = None
    query: str | None = None
    org_handle: str | None = None      # identifiant du compte suivi (pour reconnaître ses propres posts)
    followers: int | None = None       # abonnés du compte suivi, si connus


# --- utilitaires -------------------------------------------------------------------

def dig(obj: Any, *path: Any, default: Any = None) -> Any:
    for key in path:
        if obj is None:
            return default
        if isinstance(key, int):
            if isinstance(obj, list) and -len(obj) <= key < len(obj):
                obj = obj[key]
            else:
                return default
        elif isinstance(obj, dict):
            obj = obj.get(key)
        else:
            return default
    return default if obj is None else obj


def first(*values: Any) -> Any:
    for value in values:
        if value not in (None, "", [], {}):
            return value
    return None


def to_int(value: Any) -> int | None:
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return int(value)
    text = str(value).strip().replace(" ", "").replace("\xa0", "").replace(" ", "").replace(",", "")
    match = re.fullmatch(r"(\d+(?:\.\d+)?)([kKmM]?)", text)
    if not match:
        digits = re.sub(r"\D", "", text)
        return int(digits) if digits else None
    number = float(match.group(1))
    factor = {"k": 1_000, "m": 1_000_000}.get(match.group(2).lower(), 1)
    return int(number * factor)


def to_iso(value: Any) -> str | None:
    """Accepte un timestamp Unix (s ou ms), une date ISO ou une date au format Twitter/RSS."""
    if value in (None, "", 0):
        return None
    try:
        if isinstance(value, (int, float)) or (isinstance(value, str) and value.isdigit()):
            ts = float(value)
            if ts > 1e12:
                ts /= 1000
            return datetime.fromtimestamp(ts, tz=timezone.utc).replace(microsecond=0).isoformat()
        text = str(value).strip()
        try:
            dt = datetime.fromisoformat(text.replace("Z", "+00:00"))
        except ValueError:
            try:
                dt = parsedate_to_datetime(text)
            except (TypeError, ValueError):
                dt = datetime.strptime(text, "%a %b %d %H:%M:%S %z %Y")
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc).replace(microsecond=0).isoformat()
    except (TypeError, ValueError, OverflowError):
        return None


def parse_iso(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        return None


def followers_bucket(n: int | None) -> str | None:
    if n is None:
        return None
    if n < 1_000:
        return "<1k"
    if n < 10_000:
        return "1k-10k"
    if n < 100_000:
        return "10k-100k"
    return ">100k"


def _author(ctx: Ctx, platform: str, handle: str | None) -> tuple[str | None, bool]:
    return ctx.pseudo.author(platform, handle)


def _text(ctx: Ctx, platform: str, text: str | None) -> str | None:
    return ctx.pseudo.scrub_text(platform, text)


# --- Instagram ---------------------------------------------------------------------

def ig_post(p: dict, ctx: Ctx) -> Item:
    code = first(p.get("code"), p.get("shortcode"))
    handle = first(dig(p, "user", "username"), dig(p, "owner", "username"), ctx.org_handle)
    author, public = _author(ctx, "instagram", handle)
    native = first(p.get("pk"), p.get("id"), code)
    return Item(
        item_id=f"instagram:post:{native}",
        platform="instagram", kind="post", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=first(p.get("url"), f"https://www.instagram.com/p/{code}/" if code else None),
        author=author, author_is_public=public,
        published_at=to_iso(first(p.get("taken_at"), p.get("taken_at_timestamp"))),
        text=_text(ctx, "instagram", first(dig(p, "caption", "text"), p.get("caption") if isinstance(p.get("caption"), str) else None)),
        likes=to_int(first(p.get("like_count"), dig(p, "edge_liked_by", "count"))),
        comments=to_int(first(p.get("comment_count"), dig(p, "edge_media_to_comment", "count"))),
        shares=to_int(p.get("reshare_count")),
        views=to_int(first(p.get("play_count"), p.get("ig_play_count"), p.get("view_count"), p.get("video_view_count"))),
        followers=ctx.followers if public else None,
        is_paid_partnership=bool(first(p.get("is_paid_partnership"), False)),
        extra={"product_type": p.get("product_type"), "media_type": p.get("media_type"),
               "coauthors": [_author(ctx, "instagram", dig(c, "username"))[0] for c in (p.get("coauthor_producers") or [])]},
    )


def ig_comment(c: dict, parent_id: str, ctx: Ctx) -> Item:
    author, public = _author(ctx, "instagram", dig(c, "user", "username"))
    return Item(
        item_id=f"instagram:comment:{first(c.get('id'), c.get('pk'))}",
        platform="instagram", kind="comment", collector=ctx.collector, org=ctx.org, query=ctx.query,
        parent_id=parent_id, author=author, author_is_public=public,
        published_at=to_iso(c.get("created_at")),
        text=_text(ctx, "instagram", c.get("text")),
        likes=to_int(c.get("comment_like_count")),
        comments=to_int(c.get("child_comment_count")),
    )


# --- TikTok ------------------------------------------------------------------------

def tt_video(v: dict, ctx: Ctx) -> Item:
    v = v.get("aweme_info", v)
    handle = first(dig(v, "author", "unique_id"), dig(v, "author", "uniqueId"), ctx.org_handle)
    author, public = _author(ctx, "tiktok", handle)
    vid = first(v.get("aweme_id"), v.get("id"))
    stats = first(v.get("statistics"), v.get("stats"), {})
    return Item(
        item_id=f"tiktok:post:{vid}",
        platform="tiktok", kind="post", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=first(v.get("share_url"), f"https://www.tiktok.com/@{handle}/video/{vid}" if handle else None),
        author=author, author_is_public=public,
        published_at=to_iso(first(v.get("create_time"), v.get("createTime"))),
        text=_text(ctx, "tiktok", v.get("desc")),
        likes=to_int(first(stats.get("digg_count"), stats.get("diggCount"))),
        comments=to_int(first(stats.get("comment_count"), stats.get("commentCount"))),
        shares=to_int(first(stats.get("share_count"), stats.get("shareCount"))),
        views=to_int(first(stats.get("play_count"), stats.get("playCount"))),
        followers=ctx.followers if public else None,
        is_paid_partnership=bool(first(dig(v, "commerce_info", "branded_content_type"), v.get("is_ads"), False)),
        extra={"duration": dig(v, "video", "duration")},
    )


def tt_comment(c: dict, parent_id: str, ctx: Ctx) -> Item:
    author, public = _author(ctx, "tiktok", first(dig(c, "user", "unique_id"), dig(c, "user", "uniqueId")))
    return Item(
        item_id=f"tiktok:comment:{c.get('cid')}",
        platform="tiktok", kind="comment", collector=ctx.collector, org=ctx.org, query=ctx.query,
        parent_id=parent_id, author=author, author_is_public=public,
        published_at=to_iso(c.get("create_time")),
        text=_text(ctx, "tiktok", c.get("text")),
        likes=to_int(c.get("digg_count")),
        comments=to_int(c.get("reply_comment_total")),
    )


# --- LinkedIn ----------------------------------------------------------------------

def _li_id(url: str | None, fallback: Any = None) -> str:
    if url:
        match = re.search(r"activity[-:](\d+)", url) or re.search(r"(\d{15,})", url)
        if match:
            return match.group(1)
    return str(fallback or url)


def li_company_post(p: dict, ctx: Ctx) -> Item:
    return Item(
        item_id=f"linkedin:post:{_li_id(p.get('url'), p.get('id'))}",
        platform="linkedin", kind="post", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=p.get("url"), author=ctx.org_handle or ctx.org, author_is_public=True,
        published_at=to_iso(p.get("datePublished")),
        text=_text(ctx, "linkedin", p.get("text")),
        followers=ctx.followers,
    )


def li_post_detail(d: dict, ctx: Ctx, org_slug: str | None = None) -> tuple[Item, list[Item]]:
    """Détail d'un post (/v1/linkedin/post) : renvoie le post et ses commentaires visibles."""
    author_url = dig(d, "author", "url") or ""
    is_org = bool(org_slug) and f"/company/{org_slug}" in author_url
    if is_org:
        author, public = (org_slug, True)
    else:
        author, public = _author(ctx, "linkedin", author_url or dig(d, "author", "name"))
    post = Item(
        item_id=f"linkedin:post:{_li_id(d.get('url'))}",
        platform="linkedin", kind="post", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=d.get("url"), author=author, author_is_public=public,
        published_at=to_iso(d.get("datePublished")),
        title=d.get("name"),
        text=_text(ctx, "linkedin", d.get("description")),
        likes=to_int(d.get("likeCount")), comments=to_int(d.get("commentCount")),
        followers=to_int(dig(d, "author", "followers")) if public else None,
        extra={
            "author_followers_bucket": followers_bucket(to_int(dig(d, "author", "followers"))),
            # le titre de profil n'est pas conservé : seulement s'il mentionne l'organisation
            "headline_mentions_org": bool(ctx.org and d.get("headline") and ctx.org.split("_")[0].lower() in d["headline"].lower()),
        },
    )
    comments = []
    for c in d.get("comments") or []:
        c_author, c_public = _author(ctx, "linkedin", first(c.get("linkedinUrl"), c.get("author")))
        comments.append(Item(
            item_id=f"linkedin:comment:{first(c.get('id'), c.get('urn'))}",
            platform="linkedin", kind="comment", collector=ctx.collector, org=ctx.org, query=ctx.query,
            parent_id=post.item_id, author=c_author, author_is_public=c_public,
            published_at=to_iso(c.get("datePublished")),
            text=_text(ctx, "linkedin", c.get("text")),
            likes=to_int(c.get("reactionCount")),
        ))
    return post, comments


def li_search_post(p: dict, ctx: Ctx) -> Item:
    author, public = _author(ctx, "linkedin", first(dig(p, "author", "url"), dig(p, "author", "name")))
    return Item(
        item_id=f"linkedin:post:{_li_id(p.get('url'))}",
        platform="linkedin", kind="post", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=p.get("url"), author=author, author_is_public=public,
        published_at=to_iso(p.get("datePublished")),
        text=_text(ctx, "linkedin", p.get("description")),
        likes=to_int(p.get("likeCount")), comments=to_int(p.get("commentCount")),
        extra={"author_followers_bucket": followers_bucket(to_int(dig(p, "author", "followers")))},
    )


# --- Facebook ----------------------------------------------------------------------

def fb_post(p: dict, ctx: Ctx) -> Item:
    return Item(
        item_id=f"facebook:post:{p.get('id')}",
        platform="facebook", kind="post", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=first(p.get("permalink"), p.get("url")),
        author=ctx.org_handle or ctx.org, author_is_public=True,
        published_at=to_iso(p.get("publishTime")),
        text=_text(ctx, "facebook", p.get("text")),
        likes=to_int(p.get("reactionCount")), comments=to_int(p.get("commentCount")),
        views=to_int(p.get("videoViewCount")),
        followers=ctx.followers,
        is_paid_partnership=bool(p.get("is_paid_partnership")),
    )


def fb_comment(c: dict, parent_id: str, ctx: Ctx) -> Item:
    author, public = _author(ctx, "facebook", first(dig(c, "author", "id"), dig(c, "author", "name")))
    return Item(
        item_id=f"facebook:comment:{c.get('id')}",
        platform="facebook", kind="comment", collector=ctx.collector, org=ctx.org, query=ctx.query,
        parent_id=parent_id, author=author, author_is_public=public,
        published_at=to_iso(c.get("created_at")),
        text=_text(ctx, "facebook", c.get("text")),
        likes=to_int(c.get("reaction_count")), comments=to_int(c.get("reply_count")),
        extra={"reactions": c.get("reactions")},
    )


# --- YouTube -----------------------------------------------------------------------

def yt_video(v: dict, ctx: Ctx) -> Item:
    handle = first(dig(v, "channel", "handle"), dig(v, "channel", "title"), ctx.org_handle)
    author, public = _author(ctx, "youtube", handle)
    return Item(
        item_id=f"youtube:post:{v.get('id')}",
        platform="youtube", kind="post", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=first(v.get("url"), f"https://www.youtube.com/watch?v={v.get('id')}" if v.get("id") else None),
        author=author, author_is_public=public,
        published_at=to_iso(first(v.get("publishDate"), v.get("publishedTime"))),
        title=v.get("title"),
        text=_text(ctx, "youtube", v.get("description") if isinstance(v.get("description"), str) else None),
        likes=to_int(v.get("likeCountInt")), comments=to_int(v.get("commentCountInt")),
        views=to_int(first(v.get("viewCountInt"), v.get("viewCountText"))),
        followers=ctx.followers if public else None,
        extra={"duration_s": v.get("lengthSeconds"), "type": v.get("type")},
    )


def yt_comment(c: dict, parent_id: str, ctx: Ctx) -> Item:
    author, public = _author(ctx, "youtube", first(dig(c, "author", "channelId"), dig(c, "author", "name")))
    return Item(
        item_id=f"youtube:comment:{c.get('id')}",
        platform="youtube", kind="comment", collector=ctx.collector, org=ctx.org, query=ctx.query,
        parent_id=parent_id, author=author, author_is_public=public,
        published_at=to_iso(c.get("publishedTime")),
        text=_text(ctx, "youtube", c.get("content")),
        likes=to_int(dig(c, "engagement", "likes")), comments=to_int(dig(c, "engagement", "replies")),
    )


# --- X, Threads, Reddit, Google -----------------------------------------------------

def x_post(p: dict, ctx: Ctx) -> Item:
    url = p.get("url") or ""
    match = re.search(r"(?:x|twitter)\.com/([^/]+)/status", url)
    handle = match.group(1) if match else ctx.org_handle
    author, public = _author(ctx, "x", handle)
    leg = p.get("legacy") or {}
    rest_id = first(p.get("rest_id"), leg.get("id_str"))
    if not url and handle and rest_id:
        url = f"https://x.com/{handle}/status/{rest_id}"
    return Item(
        item_id=f"x:post:{rest_id}",
        platform="x", kind="post", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=url or None, author=author, author_is_public=public,
        published_at=to_iso(leg.get("created_at")),
        text=_text(ctx, "x", first(leg.get("full_text"), p.get("text"))),
        likes=to_int(leg.get("favorite_count")), comments=to_int(leg.get("reply_count")),
        shares=to_int((leg.get("retweet_count") or 0) + (leg.get("quote_count") or 0)) if leg else None,
        views=to_int(dig(p, "views", "count")),
    )


def threads_post(p: dict, ctx: Ctx) -> Item:
    handle = dig(p, "user", "username")
    author, public = _author(ctx, "threads", handle)
    info = p.get("text_post_app_info") or {}
    code = p.get("code")
    return Item(
        item_id=f"threads:post:{first(p.get('pk'), p.get('id'))}",
        platform="threads", kind="post", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=f"https://www.threads.net/@{handle}/post/{code}" if handle and code else None,
        author=author, author_is_public=public,
        published_at=to_iso(p.get("taken_at")),
        text=_text(ctx, "threads", dig(p, "caption", "text")),
        likes=to_int(p.get("like_count")), comments=to_int(info.get("direct_reply_count")),
        shares=to_int((info.get("repost_count") or 0) + (info.get("quote_count") or 0)) if info else None,
    )


def reddit_item(p: dict, ctx: Ctx) -> Item:
    is_comment = "body" in p and "title" not in p
    author, public = _author(ctx, "reddit", p.get("author"))
    permalink = p.get("permalink")
    return Item(
        item_id=f"reddit:{'comment' if is_comment else 'post'}:{first(p.get('name'), p.get('id'))}",
        platform="reddit", kind="comment" if is_comment else "post", collector=ctx.collector,
        org=ctx.org, query=ctx.query,
        url=f"https://www.reddit.com{permalink}" if permalink else p.get("url"),
        author=author, author_is_public=public,
        published_at=to_iso(p.get("created_utc")),
        title=p.get("title"),
        text=_text(ctx, "reddit", first(p.get("selftext"), p.get("body"))),
        likes=to_int(p.get("ups")), comments=to_int(p.get("num_comments")),
        extra={"subreddit": p.get("subreddit")},
    )


def google_result(r: dict, ctx: Ctx) -> Item:
    url = r.get("url")
    return Item(
        item_id=f"web:search_result:{url}",
        platform="web", kind="search_result", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=url, title=r.get("title"), text=r.get("description"),
    )


# --- Publicités --------------------------------------------------------------------

def ad_meta(r: dict, ctx: Ctx) -> Item:
    snap = r.get("snapshot") or {}
    body = first(dig(snap, "body", "text"), dig(snap, "cards", 0, "body"))
    return Item(
        item_id=f"meta:ad:{r.get('ad_archive_id')}",
        platform="meta", kind="ad", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=f"https://www.facebook.com/ads/library/?id={r.get('ad_archive_id')}",
        author=r.get("page_name"), author_is_public=True,
        published_at=to_iso(r.get("start_date")),
        title=first(snap.get("title"), dig(snap, "cards", 0, "title")),
        text=body,
        extra={
            "end_date": to_iso(r.get("end_date")),
            "is_active": r.get("is_active"),
            "platforms": r.get("publisher_platform"),
            "cta": first(snap.get("cta_text"), dig(snap, "cards", 0, "cta_text")),
            "link_url": first(snap.get("link_url"), dig(snap, "cards", 0, "link_url")),
            "display_format": snap.get("display_format"),
            "collation_count": r.get("collation_count"),
            "impressions_text": dig(r, "impressions_with_index", "impressions_text"),
            "eu_total_reach": first(r.get("eu_total_reach"), dig(r, "aaa_info", "eu_total_reach")),
            "page_id": r.get("page_id"),
        },
    )


def ad_meta_official(r: dict, ctx: Ctx) -> Item:
    """Réponse de l'API officielle Meta Ad Library (graph.facebook.com/.../ads_archive)."""
    return Item(
        item_id=f"meta:ad:{r.get('id')}",
        platform="meta", kind="ad", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=r.get("ad_snapshot_url"), author=r.get("page_name"), author_is_public=True,
        published_at=to_iso(r.get("ad_delivery_start_time")),
        title=first(*(r.get("ad_creative_link_titles") or [None])),
        text=first(*(r.get("ad_creative_bodies") or [None])),
        extra={
            "source": "meta_official_api",
            "end_date": to_iso(r.get("ad_delivery_stop_time")),
            "platforms": r.get("publisher_platforms"),
            "eu_total_reach": r.get("eu_total_reach"),
            "target_ages": r.get("target_ages"),
            "target_gender": r.get("target_gender"),
            "target_locations": r.get("target_locations"),
            "age_country_gender_reach_breakdown": r.get("age_country_gender_reach_breakdown"),
            "beneficiary_payers": r.get("beneficiary_payers"),
        },
    )


def ad_linkedin(r: dict, ctx: Ctx) -> Item:
    return Item(
        item_id=f"linkedin:ad:{first(r.get('id'), r.get('url'))}",
        platform="linkedin", kind="ad", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=r.get("url"), author=r.get("advertiser"), author_is_public=True,
        title=r.get("headline"), text=r.get("description"),
        published_at=to_iso(first(r.get("firstImpressionDate"), r.get("startDate"))),
        extra={
            "ad_type": r.get("adType"), "creative_type": r.get("creativeType"), "cta": r.get("cta"),
            "destination_url": r.get("destinationUrl"), "targeting": r.get("targeting"),
            "impressions": first(r.get("impressions"), r.get("totalImpressions")),
            "impressions_by_country": r.get("impressionsByCountry"),
            "end_date": to_iso(first(r.get("lastImpressionDate"), r.get("endDate"))),
        },
    )


def ad_tiktok(r: dict, ctx: Ctx) -> Item:
    return Item(
        item_id=f"tiktok:ad:{r.get('id')}",
        platform="tiktok", kind="ad", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=r.get("url"), author=r.get("name"), author_is_public=True,
        published_at=to_iso(r.get("first_shown_date")),
        extra={
            "end_date": to_iso(r.get("last_shown_date")), "type": r.get("type"),
            "estimated_audience": r.get("estimated_audience"), "spent": r.get("spent"),
            "impression": r.get("impression"),
        },
    )


def ad_google(r: dict, ctx: Ctx) -> Item:
    return Item(
        item_id=f"google:ad:{r.get('creativeId')}",
        platform="google", kind="ad", collector=ctx.collector, org=ctx.org, query=ctx.query,
        url=r.get("adUrl"), author=r.get("advertiserName"), author_is_public=True,
        published_at=to_iso(r.get("firstShown")),
        extra={"end_date": to_iso(r.get("lastShown")), "format": r.get("format"),
               "advertiser_id": r.get("advertiserId")},
    )
