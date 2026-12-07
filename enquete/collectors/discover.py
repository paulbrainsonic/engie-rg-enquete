"""Étape 0 : propose les comptes officiels de chaque organisation, pour validation humaine.

Écrit config/comptes_decouverts.yaml. Rien n'est collecté tant qu'un humain n'a pas recopié
les bons comptes dans config/comptes.yaml et passé `verifie: true`.
Coût indicatif : environ 1 crédit par organisation et par plateforme.
Avec `plateformes`, seules ces plateformes sont recherchées et le fichier existant est complété.
"""
from __future__ import annotations

import re

import yaml

from enquete.collectors.base import Run
from enquete.config import CONFIG_DIR
from enquete.normalize import dig, first, to_int

PLATEFORMES = ["instagram", "tiktok", "youtube", "threads", "facebook_page", "google_ads", "linkedin"]


def _tiktok_user(u: dict) -> dict:
    """Accepte la forme complète (user_info) et la forme allégée (trim)."""
    info = u.get("user_info") or u.get("user") or u
    return {"handle": first(info.get("unique_id"), info.get("uniqueId")),
            "nom": first(info.get("nickname"), info.get("nickName")),
            "certifie": bool(first(info.get("custom_verify"), info.get("verified"), info.get("enterprise_verify_reason"))),
            "abonnes": to_int(first(info.get("follower_count"), info.get("followerCount"),
                                    dig(u, "stats", "followerCount")))}


def search(run: Run, key: str, query: str, platform: str, top: int):
    if platform == "instagram":
        data = run.guarded(f"{key}/instagram", run.client.get, "/v1/instagram/search/profiles", query=query) or {}
        return [{"handle": p.get("username"), "nom": p.get("full_name"), "certifie": p.get("is_verified"),
                 "abonnes": to_int(p.get("follower_count"))} for p in (data.get("profiles") or [])[:top]]
    if platform == "tiktok":
        data = run.guarded(f"{key}/tiktok", run.client.get, "/v1/tiktok/search/users", query=query) or {}
        return [_tiktok_user(u) for u in (data.get("users") or data.get("user_list") or [])[:top]]
    if platform == "youtube":
        data = run.guarded(f"{key}/youtube", run.client.get, "/v1/youtube/search", query=query, type="channels") or {}
        return [{"handle": first(c.get("handle"), c.get("channelId"), c.get("id")), "nom": c.get("title"),
                 "abonnes": c.get("subscriberCountText")} for c in (data.get("channels") or [])[:top]]
    if platform == "threads":
        data = run.guarded(f"{key}/threads", run.client.get, "/v1/threads/search/users", query=query) or {}
        return [{"handle": u.get("username"), "nom": u.get("full_name"), "certifie": u.get("is_verified")}
                for u in (data.get("users") or [])[:top]]
    if platform == "facebook_page":
        data = run.guarded(f"{key}/meta", run.client.get, "/v1/facebook/adLibrary/search/companies", query=query) or {}
        return [{"facebook_page_id": r.get("page_id"), "nom": r.get("name"), "certifie": r.get("verification"),
                 "likes": r.get("likes"), "instagram": r.get("ig_username"), "abonnes_instagram": r.get("ig_followers")}
                for r in (data.get("searchResults") or [])[:top]]
    if platform == "google_ads":
        data = run.guarded(f"{key}/google_ads", run.client.get, "/v1/google/adLibrary/advertisers/search",
                           query=query, region=run.settings.country) or {}
        return {"annonceurs": [{"advertiser_id": a.get("advertiser_id"), "nom": a.get("name"),
                                "nb_ads_estime": a.get("number_of_ads_estimate")}
                               for a in (data.get("advertisers") or [])[:top]],
                "domaines": [w.get("domain") for w in (data.get("websites") or [])[:top]]}
    if platform == "linkedin":
        # Pas de recherche d'entreprise LinkedIn : on passe par l'index Google
        data = run.guarded(f"{key}/linkedin", run.client.get, "/v1/google/search",
                           query=f'site:linkedin.com/company "{query}"') or {}
        seen, pages = set(), []
        for r in data.get("results") or []:
            match = re.search(r"linkedin\.com/company/([^/?#]+)", r.get("url") or "")
            if match and match.group(1).lower() not in seen:
                seen.add(match.group(1).lower())
                pages.append({"url": f"https://www.linkedin.com/company/{match.group(1)}/", "titre": r.get("title")})
        return pages[:top]
    raise ValueError(f"Plateforme inconnue : {platform}")


def collect_discover(run: Run, groupe: str = "tous", top: int = 3, platforms: list[str] | None = None) -> dict:
    platforms = platforms or PLATEFORMES
    orgs = run.settings.organisations(groupe, only_verified=False)
    path = CONFIG_DIR / "comptes_decouverts.yaml"
    out: dict[str, dict] = {}
    if path.exists() and platforms != PLATEFORMES:
        out = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    for key, org in orgs.items():
        query = org.get("recherche") or org.get("nom") or key
        print(f"→ {query}")
        entry = out.setdefault(key, {"nom": org.get("nom"), "propositions": {}})
        for platform in platforms:
            entry["propositions"][platform] = search(run, key, query, platform, top)

    with path.open("w", encoding="utf-8") as fh:
        fh.write("# Propositions automatiques : à vérifier une par une avant de les recopier dans comptes.yaml\n")
        yaml.safe_dump(out, fh, allow_unicode=True, sort_keys=False)
    print(f"Propositions écrites dans {path}")
    return out
