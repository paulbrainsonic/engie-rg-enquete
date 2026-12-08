"""Volet I : advocacy — posts LinkedIn de personnes (salariés, dirigeants) citant ENGIE et le tournoi.

On ne garde jamais l'identité : l'auteur est pseudonymisé, son titre de profil n'est pas
conservé (seulement s'il mentionne l'organisation) et ses abonnés sont réduits à une tranche.
"""
from __future__ import annotations

import re

from enquete.collectors.base import Run, in_period
from enquete.collectors.owned import linkedin_slug
from enquete.normalize import li_post_detail
from enquete.scrapecreators import google_cursor, page_number


def collect_advocacy(run: Run, org_key: str = "engie", max_details: int = 120) -> None:
    conf = run.settings.requetes.get("advocacy", {})
    period = run.settings.period("dispositif")
    org = run.settings.comptes.get("organisations", {}).get(org_key, {})
    org_slug = linkedin_slug(org.get("linkedin"))
    urls: dict[str, str] = {}
    pages = int(run.settings.budget("pages_max_recherche", 3))

    def _linkedin(query: str) -> None:
        for page in run.client.paginate("/v1/linkedin/search/posts", {"query": query, "date_posted": "last-year"},
                                        "cursor", google_cursor(), pages):
            for p in page.get("posts") or []:
                if p.get("url"):
                    urls.setdefault(p["url"], query)

    def _google(query: str) -> None:
        for page in run.client.paginate("/v1/google/search", {"query": query, "date_posted": "last-year"},
                                        "page", page_number(11), pages):
            for r in page.get("results") or []:
                if re.search(r"linkedin\.com/posts/", r.get("url") or ""):
                    urls.setdefault(r["url"], query)

    for query in conf.get("requetes", []):
        run.guarded(f"linkedin/search/{query}", _linkedin, query)
    for query in conf.get("recherche_google", []):
        run.guarded(f"google/{query}", _google, query)

    print(f"{len(urls)} posts LinkedIn candidats")
    for url, query in list(urls.items())[:max_details]:
        is_org_post = bool(org_slug) and f"/posts/{org_slug}_" in url
        detail = run.guarded(f"linkedin/post/{url}", run.client.get, "/v1/linkedin/post", url=url)
        if not detail:
            continue
        ctx = run.ctx(org=org_key, query=query)
        post, comments = li_post_detail(detail, ctx, org_slug=org_slug)
        post.extra["type_auteur"] = "page_organisation" if (is_org_post or post.author_is_public) else "personne"
        if in_period(post, period):
            run.save([post])
            run.save(comments)
