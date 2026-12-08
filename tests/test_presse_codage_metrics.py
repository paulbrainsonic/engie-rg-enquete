import pytest
import json
from datetime import date

import responses

from enquete import coding
from enquete.collectors.base import Run
from enquete.collectors.press import gnews, month_slices
from enquete.config import Period
from enquete.metrics import build
from enquete.storage import Item

RSS = """<?xml version="1.0"?><rss version="2.0"><channel><title>t</title>
<item><title>ENGIE et Roland-Garros - Le Média</title><link>https://news.google.com/rss/articles/abc</link>
<pubDate>Mon, 01 Jun 2026 08:00:00 GMT</pubDate><source url="https://lemedia.fr">Le Média</source></item>
</channel></rss>"""


def test_tranches_mensuelles():
    slices = month_slices(Period(date(2025, 12, 15), date(2026, 2, 10)))
    assert slices == [(date(2025, 12, 15), date(2025, 12, 31)), (date(2026, 1, 1), date(2026, 1, 31)),
                      (date(2026, 2, 1), date(2026, 2, 10))]


@responses.activate
def test_google_news(settings, store, pseudo):
    responses.get("https://news.google.com/rss/search", body=RSS, content_type="application/rss+xml")
    run = Run("press", settings, store, pseudo=pseudo, needs_scrapecreators=False)
    gnews(run, "engie", "ENGIE", date(2026, 6, 1), date(2026, 6, 30))
    rows = store.read_items(["press"])
    assert rows[0]["published_at"] == "2026-06-01T08:00:00+00:00"
    assert rows[0]["extra"]["source"] == "Le Média" and rows[0]["extra"]["theme"] == "engie"
    assert "after%3A2026-06-01" in responses.calls[0].request.url


def _post(i, text, likes, rg=True):
    return Item(item_id=f"instagram:post:{i}", platform="instagram", kind="post", collector="owned", org="engie",
                author="engie_test", author_is_public=True, published_at="2026-06-01T10:00:00+00:00", text=text,
                likes=likes, comments=1, shares=0, followers=1000)


def test_metrics_et_codage(settings, store):
    store.write_items("owned", [
        _post(1, "Roland-Garros : concours, à gagner 2 places", 300),
        _post(2, "Roland-Garros alimenté en électricité verte", 40),
        _post(3, "Nos résultats", 20, rg=False),
        _post(4, "Une journée ordinaire", 30, rg=False),
        Item(item_id="instagram:comment:a", platform="instagram", kind="comment", collector="owned", org="engie",
             parent_id="instagram:post:1", author="u_1", text="@u_2 @u_3 je tente"),
        Item(item_id="instagram:comment:b", platform="instagram", kind="comment", collector="owned", org="engie",
             parent_id="instagram:post:2", author="u_4", text="Super, l'énergie solaire au tournoi"),
    ])
    paths = build(store, settings)
    import pandas as pd
    synth = pd.read_csv(paths["synthese_comptes"]).iloc[0]
    assert synth["posts"] == 4 and synth["posts_rg"] == 2
    assert synth["part_posts_rg_expliquant_lien"] == 0.5
    assert round(synth["part_engagement_rg_venant_jeux"], 3) == round(301 / 342, 3)
    comments = pd.read_csv(paths["commentaires"])
    assert comments.set_index("item_id").loc["instagram:comment:a", "participation_jeu_probable"]

    lots = coding.export_batches(store, settings, "commentaires_dispositif", size=10)
    assert len(lots) == 1
    lines = [json.loads(l) for l in lots[0].read_text(encoding="utf-8").splitlines()]
    assert {l["id"] for l in lines} == {"instagram:comment:a", "instagram:comment:b"}
    # l'agent codeur écrit ses codes (un hors grille pour tester la validation)
    codes = [{"id": "instagram:comment:a", "tonalite": "neutre", "couleur": "neutre", "theme": "sponsoring_evenements",
              "role_engagement": "participation_jeu", "locuteur": "particulier"},
             {"id": "instagram:comment:b", "tonalite": "positive", "couleur": "vert", "theme": "inventé",
              "role_engagement": "comprehension_lien", "locuteur": "particulier"}]
    lots[0].with_name("lot_001.codes.jsonl").write_text("\n".join(json.dumps(c) for c in codes), encoding="utf-8")
    lots[0].with_name("lot_001_controle.codes.jsonl").write_text(
        "\n".join(json.dumps({**c, "tonalite": "neutre"}) for c in codes), encoding="utf-8")
    coding.import_codes(store, settings)
    assert "inventé" in (store.root / "analysis" / "codes_erreurs.txt").read_text(encoding="utf-8")
    results = {r["dimension"]: r for r in coding.agreement(store, settings)}
    assert results["tonalite"]["accord"] == 0.5 and results["tonalite"]["a_recoder"]
    assert results["couleur"]["accord"] == 1.0


def test_kappa():
    assert coding.cohen_kappa(["a", "b", "a", "b"], ["a", "b", "a", "b"]) == 1.0
    assert round(coding.cohen_kappa(["a", "a", "b", "b"], ["a", "b", "a", "b"]), 3) == 0.0


def test_cli_parse():
    from enquete.cli import build_parser
    args = build_parser().parse_args(["collect", "owned", "--groupe", "partenaire", "--plateformes",
                                      "instagram,tiktok", "--top-commentaires", "5"])
    assert args.plateformes == ["instagram", "tiktok"] and args.top_commentaires == 5


def test_ecriture_tolere_les_caracteres_isoles(store):
    store.write_items("listening", [Item(item_id="x:post:1", platform="x", kind="post", collector="listening",
                                         text="éolien \ud83c coupé")])
    assert store.read_items(["listening"])[0]["text"].startswith("éolien ")


@responses.activate
def test_gdelt_attend_et_reessaie_sur_429(settings, store, pseudo, monkeypatch):
    from enquete.collectors import press
    monkeypatch.setattr(press.time, "sleep", lambda s: None)
    monkeypatch.setattr(press, "_gdelt_failures", [0])
    responses.get(press.GDELT_URL, status=429, body="Please limit requests")
    responses.get(press.GDELT_URL, json={"articles": [{"url": "https://lemedia.fr/a", "title": "A",
                                                       "seendate": "20261201T080000Z", "domain": "lemedia.fr"}]})
    run = Run("press", settings, store, pseudo=pseudo, needs_scrapecreators=False)
    press.gdelt_articles(run, "engie", "ENGIE", Period(date(2026, 11, 1), date(2026, 11, 30)))
    assert store.read_items(["press"])[0]["url"] == "https://lemedia.fr/a"


@responses.activate
def test_wayback_sans_capture(settings, store, pseudo):
    from enquete.collectors.pages import collect_wayback
    settings.watchlist = {"wayback": [{"url": "engie.fr/*roland*", "de": "2026-03-01", "a": "2026-07-31"}]}
    responses.get("https://web.archive.org/cdx/search/cdx", json=[])
    run = Run("pages", settings, store, pseudo=pseudo, needs_scrapecreators=False)
    collect_wayback(run)
    assert run.errors == []


@responses.activate
def test_gdelt_coupe_apres_refus_repetes(monkeypatch):
    from enquete.collectors import press
    monkeypatch.setattr(press.time, "sleep", lambda s: None)
    monkeypatch.setattr(press, "_gdelt_failures", [0])
    responses.get(press.GDELT_URL, status=429, body="Please limit requests")
    for _ in range(press.GDELT_MAX_FAILURES):
        assert press.gdelt_get({"query": "x"}).status_code == 429
    calls = len(responses.calls)
    with pytest.raises(RuntimeError):
        press.gdelt_get({"query": "x"})
    assert len(responses.calls) == calls  # plus aucun appel
