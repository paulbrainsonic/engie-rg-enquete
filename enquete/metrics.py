"""Tables d'analyse lues par les agents (data/analysis/*.csv).

- items.csv                    toutes les données dédoublonnées (une ligne par élément)
- posts_comptes.csv            posts des comptes suivis + étiquettes + surperformance
- synthese_comptes.csv         par organisation × plateforme : volumes, médianes, parts clés
- commentaires_preetiquetes.csv commentaires + pré-étiquettes (participation, énergie, marque)
- ads_resume.csv               publicités par organisation × bibliothèque
- ecoute_volumes.csv           messages d'écoute par mois × plateforme × requête
- presse_volumes.csv           articles par mois × thème
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from enquete.classify import PreTagger
from enquete.coding import compile_rows
from enquete.config import Settings
from enquete.storage import Store


def _frame(rows: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(rows)
    if df.empty:
        return df
    for col in ("likes", "comments", "shares", "views", "followers"):
        if col in df:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    df["published_at"] = pd.to_datetime(df.get("published_at"), errors="coerce", utc=True)
    df["mois"] = df["published_at"].dt.strftime("%Y-%m")
    return df


def build(store: Store, settings: Settings) -> dict[str, Path]:
    out_dir = store.root / "analysis"
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = compile_rows(store)
    df = _frame(rows)
    paths: dict[str, Path] = {}
    if df.empty:
        print("Aucune donnée : lancer d'abord une collecte.")
        return paths
    tagger = PreTagger(settings)

    flat = df.drop(columns=["extra"], errors="ignore")
    paths["items"] = out_dir / "items.csv"
    flat.to_csv(paths["items"], index=False)

    # --- posts des comptes suivis -----------------------------------------------------
    posts = df[(df["kind"] == "post") & (df["collector"] == "owned")].copy()
    if not posts.empty:
        tags = pd.DataFrame([tagger.tag_post(r) for r in posts.to_dict("records")], index=posts.index)
        posts = pd.concat([posts, tags], axis=1)
        posts["engagement"] = posts[["likes", "comments", "shares"]].fillna(0).sum(axis=1)
        posts["taux_engagement_abonnes"] = posts["engagement"] / posts["followers"]
        posts["taux_engagement_vues"] = posts["engagement"] / posts["views"]
        base = (posts[~posts["rg"]].groupby(["org", "platform"])["engagement"].median()
                .rename("mediane_hors_rg").reset_index())
        posts = posts.merge(base, on=["org", "platform"], how="left")
        posts["surperformance"] = posts["engagement"] / posts["mediane_hors_rg"]
        cols = ["item_id", "org", "platform", "published_at", "url", "text", "likes", "comments", "shares", "views",
                "followers", "engagement", "taux_engagement_abonnes", "taux_engagement_vues", "mediane_hors_rg",
                "surperformance", "rg", "jeu_concours", "lien_energie", "btob", "appel_action", "influence",
                "is_paid_partnership"]
        paths["posts_comptes"] = out_dir / "posts_comptes.csv"
        posts[[c for c in cols if c in posts]].to_csv(paths["posts_comptes"], index=False)

        def _summary(g: pd.DataFrame) -> pd.Series:
            rg = g[g["rg"]]
            total_eng = g["engagement"].sum()
            return pd.Series({
                "posts": len(g), "posts_rg": len(rg),
                "mediane_engagement_rg": rg["engagement"].median(),
                "mediane_engagement_hors_rg": g[~g["rg"]]["engagement"].median(),
                "surperformance_mediane_rg": rg["surperformance"].median(),
                "part_posts_rg_expliquant_lien": rg["lien_energie"].mean() if len(rg) else None,
                "part_posts_rg_jeu": rg["jeu_concours"].mean() if len(rg) else None,
                "part_engagement_rg_venant_jeux": (rg[rg["jeu_concours"]]["engagement"].sum() / rg["engagement"].sum()
                                                   if len(rg) and rg["engagement"].sum() else None),
                "part_engagement_total_rg": (rg["engagement"].sum() / total_eng) if total_eng else None,
                "part_posts_rg_btob_avec_cta": (rg["btob"] & rg["appel_action"]).mean() if len(rg) else None,
            })

        summary = posts.groupby(["org", "platform"]).apply(_summary, include_groups=False).reset_index()
        paths["synthese_comptes"] = out_dir / "synthese_comptes.csv"
        summary.to_csv(paths["synthese_comptes"], index=False)

    # --- commentaires ------------------------------------------------------------------
    comments = df[(df["kind"] == "comment") & (df["collector"].isin(["owned", "advocacy"]))].copy()
    if not comments.empty:
        tags = pd.DataFrame([tagger.tag_comment(r) for r in comments.to_dict("records")], index=comments.index)
        comments = pd.concat([comments, tags], axis=1)
        paths["commentaires"] = out_dir / "commentaires_preetiquetes.csv"
        comments.drop(columns=["extra"], errors="ignore").to_csv(paths["commentaires"], index=False)

    # --- publicités --------------------------------------------------------------------
    ads = df[df["kind"] == "ad"].copy()
    if not ads.empty:
        tags = pd.DataFrame([tagger.tag_post(r) for r in ads.to_dict("records")], index=ads.index)
        ads = pd.concat([ads, tags], axis=1)
        summary = ads.groupby(["org", "platform"]).agg(
            ads=("item_id", "count"), premiere=("published_at", "min"), derniere=("published_at", "max"),
            part_mention_rg=("rg", "mean"), part_btob=("btob", "mean"), part_cta=("appel_action", "mean"),
            part_lien_energie=("lien_energie", "mean")).reset_index()
        paths["ads"] = out_dir / "ads_resume.csv"
        summary.to_csv(paths["ads"], index=False)
        paths["ads_detail"] = out_dir / "ads_detail.csv"
        ads.to_csv(paths["ads_detail"], index=False)

    # --- écoute ------------------------------------------------------------------------
    listening = df[df["collector"] == "listening"]
    if not listening.empty:
        vol = listening.groupby(["mois", "platform", "query"]).size().rename("messages").reset_index()
        paths["ecoute"] = out_dir / "ecoute_volumes.csv"
        vol.to_csv(paths["ecoute"], index=False)

    # --- presse ------------------------------------------------------------------------
    press = df[df["collector"] == "press"].copy()
    if not press.empty:
        press["theme"] = press["extra"].apply(lambda e: (e or {}).get("theme") if isinstance(e, dict) else None)
        vol = press.groupby(["mois", "theme"]).size().rename("articles").reset_index()
        paths["presse"] = out_dir / "presse_volumes.csv"
        vol.to_csv(paths["presse"], index=False)

    for name, path in paths.items():
        print(f"  {name:22s} → {path.relative_to(store.root.parent) if store.root.parent in path.parents else path}")
    return paths
