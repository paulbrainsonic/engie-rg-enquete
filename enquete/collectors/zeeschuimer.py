"""Import des exports Zeeschuimer (.ndjson) — collecte manuelle de secours depuis Firefox.

Zeeschuimer (github.com/digitalmethodsinitiative/zeeschuimer) enregistre les posts affichés
pendant qu'on navigue sur TikTok, Instagram, X ou Threads. Utile quand une collecte par API
échoue ou pour vérifier un échantillon à la main.
"""
from __future__ import annotations

import json
from pathlib import Path

from enquete.collectors.base import Run
from enquete.normalize import dig, first, ig_post, threads_post, to_int, to_iso, tt_video, x_post
from enquete.storage import Item


def _tiktok_web(d: dict, ctx) -> Item:
    """Format de l'interface web TikTok (camelCase) capturé par Zeeschuimer."""
    if "aweme_id" in d:
        return tt_video(d, ctx)
    stats = d.get("stats") or {}
    handle = dig(d, "author", "uniqueId")
    author, public = ctx.pseudo.author("tiktok", handle)
    return Item(
        item_id=f"tiktok:post:{d.get('id')}", platform="tiktok", kind="post", collector=ctx.collector,
        org=ctx.org, query=ctx.query, url=f"https://www.tiktok.com/@{handle}/video/{d.get('id')}" if handle else None,
        author=author, author_is_public=public, published_at=to_iso(d.get("createTime")),
        text=ctx.pseudo.scrub_text("tiktok", d.get("desc")),
        likes=to_int(stats.get("diggCount")), comments=to_int(stats.get("commentCount")),
        shares=to_int(stats.get("shareCount")), views=to_int(stats.get("playCount")),
        extra={"source": "zeeschuimer"},
    )


PARSERS = {"tiktok.com": _tiktok_web, "instagram.com": ig_post, "x.com": x_post, "twitter.com": x_post,
           "threads.net": threads_post, "threads.com": threads_post}


def import_zeeschuimer(run: Run, path: Path, org: str | None = None, query: str | None = None) -> None:
    ctx = run.ctx(org=org, query=query or f"zeeschuimer:{path.name}")
    items, skipped = [], 0
    with path.open(encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            row = json.loads(line)
            platform = first(row.get("source_platform"), row.get("platform"), "")
            parser = next((fn for dom, fn in PARSERS.items() if dom in platform), None)
            if parser is None:
                skipped += 1
                continue
            item = parser(row.get("data") or row, ctx)
            item.extra["source"] = "zeeschuimer"
            items.append(item)
    run.save(items)
    print(f"{len(items)} éléments importés, {skipped} ignorés (plateforme non prise en charge)")
