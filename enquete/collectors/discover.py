"""Étape 0 : propose les comptes officiels de chaque organisation, pour validation humaine.

Écrit config/comptes_decouverts.yaml. Rien n'est collecté tant qu'un humain n'a pas recopié
les bons comptes dans config/comptes.yaml et passé `verifie: true`.
Coût indicatif : 6 à 7 crédits par organisation.
"""
from __future__ import annotations

import yaml

from enquete.collectors.base import Run
from enquete.config import CONFIG_DIR
from enquete.normalize import dig, first, to_int


def collect_discover(run: Run, groupe: str = "tous", top: int = 3) -> dict:
    orgs = run.settings.organisations(groupe, only_verified=False)
    out: dict[str, dict] = {}
    for key, org in orgs.items():
        query = org.get("recherche") or org.get("nom") or key
        print(f"→ {query}")
        found: dict[str, list] = {}

        data = run.guarded(f"{key}/instagram", run.client.get, "/v1/instagram/search/profiles", query=query) or {}
        found["instagram"] = [{"handle": p.get("username"), "nom": p.get("full_name"), "certifie": p.get("is_verified"),
                               "abonnes": to_int(p.get("follower_count"))} for p in (data.get("profiles") or [])[:top]]

        data = run.guarded(f"{key}/tiktok", run.client.get, "/v1/tiktok/search/users", query=query, trim=True) or {}
        found["tiktok"] = [{"handle": dig(u, "user_info", "unique_id"), "nom": dig(u, "user_info", "nickname"),
                            "certifie": bool(dig(u, "user_info", "custom_verify")),
                            "abonnes": to_int(dig(u, "user_info", "follower_count"))}
                           for u in (data.get("users") or [])[:top]]

        data = run.guarded(f"{key}/youtube", run.client.get, "/v1/youtube/search", query=query, type="channels") or {}
        found["youtube"] = [{"handle": first(c.get("handle"), c.get("channelId"), c.get("id")),
                             "nom": c.get("title"), "abonnes": c.get("subscriberCountText")}
                            for c in (data.get("channels") or [])[:top]]

        data = run.guarded(f"{key}/threads", run.client.get, "/v1/threads/search/users", query=query) or {}
        found["threads"] = [{"handle": u.get("username"), "nom": u.get("full_name"), "certifie": u.get("is_verified")}
                            for u in (data.get("users") or [])[:top]]

        data = run.guarded(f"{key}/meta", run.client.get, "/v1/facebook/adLibrary/search/companies", query=query) or {}
        found["facebook_page"] = [{"facebook_page_id": r.get("page_id"), "nom": r.get("name"),
                                   "certifie": r.get("verification"), "likes": r.get("likes"),
                                   "instagram": r.get("ig_username"), "abonnes_instagram": r.get("ig_followers")}
                                  for r in (data.get("searchResults") or [])[:top]]

        data = run.guarded(f"{key}/google_ads", run.client.get, "/v1/google/adLibrary/advertisers/search",
                           query=query, region=run.settings.country) or {}
        found["google_ads"] = {"annonceurs": [{"advertiser_id": a.get("advertiser_id"), "nom": a.get("name"),
                                               "nb_ads_estime": a.get("number_of_ads_estimate")}
                                              for a in (data.get("advertisers") or [])[:top]],
                               "domaines": [w.get("domain") for w in (data.get("websites") or [])[:top]]}
        out[key] = {"nom": org.get("nom"), "propositions": found}

    path = CONFIG_DIR / "comptes_decouverts.yaml"
    with path.open("w", encoding="utf-8") as fh:
        fh.write("# Propositions automatiques : à vérifier une par une avant de les recopier dans comptes.yaml\n")
        yaml.safe_dump(out, fh, allow_unicode=True, sort_keys=False)
    print(f"Propositions écrites dans {path}")
    return out
