"""Ligne de commande : python -m enquete <commande> [options]

Ordre conseillé (voir README.md) :
  discover → (validation humaine de config/comptes.yaml) → collect owned/ads/advocacy/listening/press
  → collect articles/pages/wayback → metrics → coding export → (agent codeur) → coding import/accord
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import requests

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover
    load_dotenv = None

from enquete.config import ROOT, Settings, env
from enquete.storage import Store

ALL_PLATFORMS = ["instagram", "tiktok", "linkedin", "facebook", "youtube", "x", "threads"]
ALL_LIBRARIES = ["meta", "meta_officiel", "linkedin", "tiktok", "google"]
GROUPES = ["tous", "cible", "contexte", "partenaire", "concurrent"]


def _csv(value: str) -> list[str]:
    return [v.strip() for v in value.split(",") if v.strip()]


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="enquete", description="Collecte et analyse — enquête ENGIE × Roland-Garros")
    sub = p.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("discover", help="Proposer les comptes officiels de chaque organisation (≈ 7 crédits/org)")
    d.add_argument("--groupe", default="tous", choices=GROUPES + ["engie", "edf", "totalenergies"])
    d.add_argument("--plateformes", type=_csv, default=None,
                   help="Limiter à certaines plateformes (instagram,tiktok,youtube,threads,facebook_page,"
                        "google_ads,linkedin) et compléter le fichier existant")

    c = sub.add_parser("collect", help="Lancer une collecte")
    csub = c.add_subparsers(dest="what", required=True)
    o = csub.add_parser("owned", help="Posts des comptes suivis + commentaires des posts RG")
    o.add_argument("--groupe", default="cible", choices=GROUPES)
    o.add_argument("--plateformes", type=_csv, default=ALL_PLATFORMS)
    o.add_argument("--sans-commentaires", action="store_true")
    o.add_argument("--top-commentaires", type=int, default=None,
                   help="Nombre de posts RG (les plus engageants) dont on récupère les commentaires")
    o.add_argument("--pages-max", type=int, default=None, help="Pages de posts par compte (remplace la config)")
    a = csub.add_parser("ads", help="Bibliothèques publicitaires")
    a.add_argument("--groupe", default="cible", choices=GROUPES)
    a.add_argument("--bibliotheques", type=_csv, default=ALL_LIBRARIES)
    a.add_argument("--details-linkedin", type=int, default=40)
    a.add_argument("--pages-max", type=int, default=None, help="Pages par bibliothèque (remplace la config)")
    v = csub.add_parser("advocacy", help="Posts LinkedIn de personnes citant ENGIE et le tournoi")
    v.add_argument("--max-details", type=int, default=120)
    l = csub.add_parser("listening", help="Écoute par mots-clés")
    l.add_argument("--cercle", choices=["2", "3"], required=True)
    l.add_argument("--plateformes", type=_csv, default=None)
    pr = csub.add_parser("press", help="Veille presse (Google News, GDELT, Media Cloud) — sans crédits")
    pr.add_argument("--sources", type=_csv, default=["gnews", "gdelt", "mediacloud"])
    pr.add_argument("--themes", type=_csv, default=None)
    pr.add_argument("--depuis-jours", type=int, default=None, help="Mode veille : seulement les N derniers jours")
    ar = csub.add_parser("articles", help="Texte intégral des articles repérés")
    ar.add_argument("--max", type=int, default=500)
    csub.add_parser("pages", help="Texte des pages de config/watchlist.yaml")
    csub.add_parser("wayback", help="Pages retirées, via la Wayback Machine")

    z = sub.add_parser("import-zeeschuimer", help="Importer un export .ndjson de Zeeschuimer")
    z.add_argument("fichier", type=Path)
    z.add_argument("--org", default=None)

    sub.add_parser("metrics", help="Construire les tables d'analyse (data/analysis/)")
    t = sub.add_parser("topics", help="Regroupement thématique BERTopic (optionnel)")
    t.add_argument("--collecteurs", type=_csv, default=["listening"])

    cd = sub.add_parser("coding", help="Lots de codage pour l'agent codeur")
    cdsub = cd.add_subparsers(dest="action", required=True)
    ex = cdsub.add_parser("export")
    ex.add_argument("--cible", choices=["commentaires_dispositif", "ecoute"], required=True)
    ex.add_argument("--taille", type=int, default=200)
    cdsub.add_parser("import")
    cdsub.add_parser("accord")

    ps = sub.add_parser("pseudonymiser",
                        help="Réappliquer aux données déjà collectées les règles de pseudonymisation (URL, titres)")
    ps.add_argument("--essai", action="store_true", help="Compter les éléments à corriger sans rien écrire")
    sub.add_parser("budget", help="Crédits consommés par collecte (data/logs/runs.jsonl)")
    sub.add_parser("watch-import", help="Envoyer config/watchlist.yaml à changedetection.io")
    return p


def main(argv: list[str] | None = None) -> int:
    if load_dotenv:
        load_dotenv(ROOT / ".env")
    args = build_parser().parse_args(argv)
    try:
        return _dispatch(args)
    except RuntimeError as exc:  # configuration manquante, erreur d'API explicite
        print(f"ERREUR : {exc}", file=sys.stderr)
        return 1


def _dispatch(args) -> int:
    settings = Settings.load()
    store = Store()

    if args.cmd == "discover":
        from enquete.collectors.base import Run
        from enquete.collectors.discover import collect_discover
        run = Run("discover", settings, store)
        collect_discover(run, args.groupe, platforms=args.plateformes)
        run.finish()
    elif args.cmd == "collect":
        return _collect(args, settings, store)
    elif args.cmd == "import-zeeschuimer":
        from enquete.collectors.base import Run
        from enquete.collectors.zeeschuimer import import_zeeschuimer
        run = Run("import", settings, store, needs_scrapecreators=False)
        import_zeeschuimer(run, args.fichier, org=args.org)
        run.finish(fichier=str(args.fichier))
    elif args.cmd == "metrics":
        from enquete.metrics import build
        build(store, settings)
    elif args.cmd == "topics":
        from enquete.topics import build_topics
        build_topics(store, args.collecteurs)
    elif args.cmd == "coding":
        from enquete import coding
        if args.action == "export":
            coding.export_batches(store, settings, args.cible, args.taille)
        elif args.action == "import":
            coding.import_codes(store, settings)
        else:
            coding.agreement(store, settings)
    elif args.cmd == "pseudonymiser":
        changed = store.reharden(dry_run=args.essai)
        verb = "à corriger" if args.essai else "corrigés"
        for name, n in changed.items():
            print(f"{name} : {n} élément(s) {verb}")
    elif args.cmd == "budget":
        _budget(store)
    elif args.cmd == "watch-import":
        _watch_import(settings)
    return 0


def _collect(args, settings: Settings, store: Store) -> int:
    from enquete.collectors.base import Run
    from enquete.scrapecreators import BudgetExceeded

    if getattr(args, "pages_max", None):
        settings.enquete.setdefault("budget", {})["pages_max_posts"] = args.pages_max
    needs_sc = args.what not in ("press", "articles", "pages", "wayback")
    name = {"owned": "owned", "ads": "ads", "advocacy": "advocacy", "listening": "listening", "press": "press",
            "articles": "articles", "pages": "pages", "wayback": "pages"}[args.what]
    run = Run(name, settings, store, needs_scrapecreators=needs_sc)
    details: dict = {"commande": args.what}
    try:
        if args.what == "owned":
            from enquete.collectors.owned import collect_owned
            details.update(groupe=args.groupe, plateformes=args.plateformes)
            collect_owned(run, args.groupe, args.plateformes, not args.sans_commentaires, args.top_commentaires)
        elif args.what == "ads":
            from enquete.collectors.ads import collect_ads
            details.update(groupe=args.groupe, bibliotheques=args.bibliotheques)
            collect_ads(run, args.groupe, args.bibliotheques, args.details_linkedin)
        elif args.what == "advocacy":
            from enquete.collectors.advocacy import collect_advocacy
            collect_advocacy(run, max_details=args.max_details)
        elif args.what == "listening":
            from enquete.collectors.listening import collect_listening
            details.update(cercle=args.cercle)
            collect_listening(run, args.cercle, args.plateformes)
        elif args.what == "press":
            from enquete.collectors.press import collect_press
            details.update(sources=args.sources)
            collect_press(run, args.sources, args.themes, args.depuis_jours)
        elif args.what == "articles":
            from enquete.collectors.pages import collect_articles
            collect_articles(run, args.max)
        elif args.what == "pages":
            from enquete.collectors.pages import collect_pages
            collect_pages(run)
        elif args.what == "wayback":
            from enquete.collectors.pages import collect_wayback
            collect_wayback(run)
    except BudgetExceeded as exc:
        print(f"ARRÊT : {exc}")
        run.finish(**details, arret="budget")
        return 2
    except Exception as exc:  # noqa: BLE001 — on garde la trace de ce qui a été collecté
        run.error(f"{args.what} (arrêt)", exc)
        run.finish(**details, arret="erreur")
        return 1
    run.finish(**details)
    return 0


def _budget(store: Store) -> None:
    path = store.root / "logs" / "runs.jsonl"
    if not path.exists():
        print("Aucune collecte journalisée.")
        return
    total = 0
    for line in path.open(encoding="utf-8"):
        rec = json.loads(line)
        total += rec.get("credits_spent") or 0
        print(f"{rec['at']}  {rec['collector']:10s}  {rec.get('credits_spent', 0):6d} crédits  "
              f"{rec.get('saved', 0):6d} éléments  {len(rec.get('errors') or []):3d} erreurs")
    print(f"Total : {total} crédits")


def _watch_import(settings: Settings) -> None:
    base = env("CHANGEDETECTION_URL") or "http://localhost:5000"
    key = env("CHANGEDETECTION_API_KEY", required=True)
    conf = settings.watchlist
    for page in (conf.get("pages") or []) + (conf.get("candidats") or []):
        resp = requests.post(f"{base}/api/v1/watch", headers={"x-api-key": key},
                             json={"url": page["url"], "tag": page.get("tag", "enquete"), "title": page.get("tag")},
                             timeout=30)
        print(f"{resp.status_code}  {page['url']}")


if __name__ == "__main__":
    sys.exit(main())
