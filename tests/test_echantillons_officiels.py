"""Test de bout en bout sur les réponses d'exemple officielles de ScrapeCreators
(tests/fixtures/scrapecreators_samples.json, extraites du dépôt MIT ScrapeCreators/scrapecreators-cli).

Vérifie que chaque collecteur sait lire la vraie forme des réponses, sans appel réseau.
"""
import json
import re
from collections import Counter
from pathlib import Path

import pytest
import responses

from enquete.collectors.ads import collect_ads
from enquete.collectors.advocacy import collect_advocacy
from enquete.collectors.base import Run
from enquete.collectors.discover import collect_discover
from enquete.collectors.listening import collect_listening
from enquete.collectors.owned import collect_owned
from enquete.metrics import build
from enquete.scrapecreators import BASE_URL, CreditBudget, ScrapeCreatorsClient

SAMPLES = json.loads((Path(__file__).parent / "fixtures" / "scrapecreators_samples.json").read_text(encoding="utf-8"))
WIDE = {"debut": "2000-01-01", "fin": "2100-01-01"}


@pytest.fixture
def wide_settings(settings):
    settings.enquete["periodes"] = {k: WIDE for k in ("dispositif", "annee", "ecoute_rg", "concurrents")}
    # tous les posts « parlent » de RG, pour déclencher la collecte des commentaires et des détails
    settings.enquete["mots_roland_garros"] = ["a", "e"]
    settings.comptes["organisations"]["engie"].update({
        "instagram": "engie_test", "tiktok": "engie_test", "youtube": "engie_test", "x": "engie_test",
        "threads": "engie_test", "facebook": "https://www.facebook.com/engie", "facebook_page_id": "123",
        "domaine": "engie.fr", "verifie": True})
    settings.requetes = {
        "ecoute": {"cercle_2_pendant_rg": {"requetes": ["ENGIE Roland-Garros"], "hashtags": ["rolandgarros"]}},
        "advocacy": {"requetes": ["ENGIE Roland-Garros"],
                     "recherche_google": ['site:linkedin.com/posts "ENGIE" "Roland-Garros"']},
    }
    return settings


def _register_all():
    for path, sample in SAMPLES.items():
        responses.add(responses.GET, re.compile(re.escape(BASE_URL + path) + r"(\?.*)?$"), json=sample)


def _run(name, settings, store, pseudo):
    client = ScrapeCreatorsClient("cle", CreditBudget(10_000), pause=0)
    return Run(name, settings, store, client=client, pseudo=pseudo)


@responses.activate
def test_owned_toutes_plateformes(wide_settings, store, pseudo):
    _register_all()
    run = _run("owned", wide_settings, store, pseudo)
    collect_owned(run, "cible", ["instagram", "tiktok", "linkedin", "facebook", "youtube", "x", "threads"])
    record = run.finish()
    assert record["errors"] == []
    rows = store.read_items(["owned"])
    kinds = Counter((r["platform"], r["kind"]) for r in rows)
    for platform in ("instagram", "tiktok", "linkedin", "facebook", "youtube", "x", "threads"):
        assert kinds[(platform, "post")] > 0, platform
    for platform in ("instagram", "tiktok", "facebook", "youtube"):
        assert kinds[(platform, "comment")] > 0, platform
    # les dates et les auteurs sont bien lus
    assert all(r["published_at"] for r in rows if r["kind"] == "post" and r["platform"] != "linkedin")
    assert all(r["author"] for r in rows if r["kind"] == "comment")


@responses.activate
def test_listening_advocacy_ads_discover(wide_settings, store, pseudo, monkeypatch, tmp_path):
    _register_all()
    for name, fn, args in [
        ("listening", collect_listening, ("2", ["tiktok", "instagram", "x", "threads", "reddit", "linkedin", "youtube"])),
        ("advocacy", collect_advocacy, ()),
        ("ads", collect_ads, ("cible", ["meta", "linkedin", "tiktok", "google"])),
    ]:
        run = _run(name, wide_settings, store, pseudo)
        fn(run, *args)
        assert run.finish()["errors"] == [], name

    rows = store.read_items()
    by = Counter((r["collector"], r["platform"]) for r in rows)
    for platform in ("tiktok", "instagram", "x", "threads", "reddit", "linkedin", "youtube"):
        assert by[("listening", platform)] > 0, platform
    assert by[("advocacy", "linkedin")] > 0
    for platform in ("meta", "linkedin", "tiktok", "google"):
        assert by[("ads", platform)] > 0, platform
    # aucun auteur non public en clair
    assert all(r["author"] is None or r["author_is_public"] or r["author"].startswith("u_") for r in rows)

    monkeypatch.setattr("enquete.collectors.discover.CONFIG_DIR", tmp_path)
    run = _run("discover", wide_settings, store, pseudo)
    out = collect_discover(run, "tous")
    assert out["engie"]["propositions"]["instagram"] and out["engie"]["propositions"]["facebook_page"]
    assert (tmp_path / "comptes_decouverts.yaml").exists()

    paths = build(store, wide_settings)
    assert {"items", "ads", "ecoute"} <= set(paths)


@responses.activate
def test_discover_complement_linkedin(wide_settings, store, pseudo, monkeypatch, tmp_path):
    monkeypatch.setattr("enquete.collectors.discover.CONFIG_DIR", tmp_path)
    (tmp_path / "comptes_decouverts.yaml").write_text("engie:\n  nom: ENGIE\n  propositions:\n    instagram: [{handle: engie}]\n",
                                                     encoding="utf-8")
    responses.get(BASE_URL + "/v1/google/search", json={"results": [
        {"url": "https://fr.linkedin.com/company/engie?trk=x", "title": "ENGIE | LinkedIn"},
        {"url": "https://www.linkedin.com/company/engie/posts", "title": "doublon"},
        {"url": "https://www.linkedin.com/company/engie-france", "title": "ENGIE France"}]})
    responses.add(responses.GET, re.compile(re.escape(BASE_URL + "/v1/tiktok/search/users") + r"(\?.*)?$"),
                  json=SAMPLES["/v1/tiktok/search/users"])
    run = _run("discover", wide_settings, store, pseudo)
    out = collect_discover(run, "cible", platforms=["tiktok", "linkedin"])
    props = out["engie"]["propositions"]
    assert props["instagram"] == [{"handle": "engie"}]          # conservé
    assert [p["url"] for p in props["linkedin"]] == ["https://www.linkedin.com/company/engie/",
                                                     "https://www.linkedin.com/company/engie-france/"]
    assert props["tiktok"] and props["tiktok"][0]["handle"]
