import json

import pytest
import responses

from enquete.collectors.base import Run, ads_window, date_posted_option
from enquete.collectors.owned import collect_owned
from enquete.config import Period
from enquete.scrapecreators import BASE_URL, BudgetExceeded, CreditBudget, ScrapeCreatorsClient, cursor_from

from datetime import date


def _client(budget=50):
    return ScrapeCreatorsClient("cle-test", CreditBudget(budget), pause=0)


@responses.activate
def test_pagination_et_credits():
    responses.get(BASE_URL + "/v1/x", json={"items": [1], "cursor": "c2", "credits_charged": 1, "credits_remaining": 99})
    responses.get(BASE_URL + "/v1/x", json={"items": [2], "cursor": None, "credits_charged": 1, "credits_remaining": 98})
    client = _client()
    pages = list(client.paginate("/v1/x", {"q": "a"}, "cursor", cursor_from("cursor"), 5))
    assert [p["items"][0] for p in pages] == [1, 2]
    assert client.budget.spent == 2 and client.budget.remaining_reported == 98
    assert "cursor=c2" in responses.calls[1].request.url


@responses.activate
def test_reprise_apres_429(monkeypatch):
    monkeypatch.setattr("time.sleep", lambda s: None)
    responses.get(BASE_URL + "/v1/x", status=429, body="trop vite")
    responses.get(BASE_URL + "/v1/x", json={"ok": True})
    assert _client().get("/v1/x")["ok"] is True


@responses.activate
def test_budget_bloque():
    responses.get(BASE_URL + "/v1/x", json={"credits_charged": 1})
    client = _client(budget=1)
    client.get("/v1/x")
    with pytest.raises(BudgetExceeded):
        client.get("/v1/x")


def test_fenetres_de_dates():
    p = Period(date(2026, 4, 1), date(2026, 6, 30))
    opts = [(7, "last-week"), (31, "last-month"), (366, "last-year")]
    assert date_posted_option(p, opts, today=date(2026, 12, 7)) == "last-year"
    start, end = ads_window(Period(date(2025, 6, 1), date(2026, 12, 31)), today=date(2026, 12, 7))
    assert start == date(2025, 12, 8) and end == date(2026, 12, 6)


@responses.activate
def test_collecte_instagram_owned(settings, store, pseudo):
    responses.get(BASE_URL + "/v1/instagram/profile",
                  json={"data": {"user": {"edge_followed_by": {"count": 5000}}}})
    in_period_rg = {"pk": "1", "code": "A", "taken_at": 1780300000, "caption": {"text": "Roland-Garros #RG2026"},
                    "like_count": 50, "comment_count": 3, "user": {"username": "engie_test"}}
    in_period = {"pk": "2", "code": "B", "taken_at": 1780200000, "caption": {"text": "Autre sujet"},
                 "like_count": 5, "comment_count": 0, "user": {"username": "engie_test"}}
    too_old = {"pk": "3", "code": "C", "taken_at": 1740000000, "caption": {"text": "Hiver"},
               "like_count": 1, "comment_count": 0, "user": {"username": "engie_test"}}
    responses.get(BASE_URL + "/v2/instagram/user/posts",
                  json={"items": [in_period_rg, in_period], "next_max_id": "n2", "more_available": True})
    responses.get(BASE_URL + "/v2/instagram/user/posts",
                  json={"items": [too_old], "next_max_id": "n3", "more_available": True})
    responses.get(BASE_URL + "/v2/instagram/post/comments",
                  json={"comments": [{"id": "k1", "text": "je tente @ami", "user": {"username": "fan"}}],
                        "cursor": None})
    client = ScrapeCreatorsClient("cle", CreditBudget(100), pause=0)
    run = Run("owned", settings, store, client=client, pseudo=pseudo)
    collect_owned(run, "cible", ["instagram"])
    rows = store.read_items(["owned"])
    ids = {r["item_id"] for r in rows}
    assert ids == {"instagram:post:1", "instagram:post:2", "instagram:comment:k1"}
    # pagination arrêtée après la page trop ancienne (pas de 3e appel posts)
    post_calls = [c for c in responses.calls if "/v2/instagram/user/posts" in c.request.url]
    assert len(post_calls) == 2
    # commentaires seulement pour le post RG
    comment = next(r for r in rows if r["kind"] == "comment")
    assert comment["parent_id"] == "instagram:post:1" and comment["author"].startswith("u_")
    assert next(r for r in rows if r["item_id"] == "instagram:post:1")["followers"] == 5000
    record = run.finish()
    assert record["credits_spent"] == 4
    raw = list((store.root / "raw" / "owned").rglob("*.jsonl"))
    assert raw and json.loads(raw[0].read_text().splitlines()[0])["path"] == "/v1/instagram/profile"


NOT_FOUND = {"success": False, "credits_charged": 0, "error": "not_found", "errorStatus": 404,
             "message": "No Google search results found. You were not charged for this request."}


@responses.activate
def test_404_aucun_resultat_termine_la_pagination():
    responses.get(BASE_URL + "/v1/google/search", status=404, json=NOT_FOUND)
    client = _client()
    assert list(client.paginate("/v1/google/search", {"query": "x"}, "page", cursor_from("cursor"), 3)) == []


@responses.activate
def test_linkedin_garde_les_posts_si_google_ne_trouve_rien(settings, store, pseudo):
    settings.comptes["organisations"]["engie"]["instagram"] = None
    responses.get(BASE_URL + "/v1/linkedin/company", json={"name": "ENGIE"})
    responses.get(BASE_URL + "/v1/linkedin/company/posts", json={"posts": [
        {"url": "https://www.linkedin.com/posts/engie_x-activity-7300000000000000001-a", "datePublished": "2026-05-20T10:00:00Z",
         "text": "Nos équipes à Roland-Garros"},
        {"url": "https://www.linkedin.com/posts/engie_y-activity-7300000000000000002-b", "datePublished": "2026-05-21T10:00:00Z",
         "text": "Résultats trimestriels"}]})
    responses.get(BASE_URL + "/v1/google/search", status=404, json=NOT_FOUND)
    responses.get(BASE_URL + "/v1/linkedin/post", json={
        "url": "https://www.linkedin.com/posts/engie_x-activity-7300000000000000001-a", "datePublished": "2026-05-20T10:00:00Z",
        "description": "Nos équipes à Roland-Garros", "likeCount": 120, "commentCount": 4,
        "author": {"url": "https://www.linkedin.com/company/engie"}, "comments": []})
    run = Run("owned", settings, store, client=ScrapeCreatorsClient("cle", CreditBudget(100), pause=0), pseudo=pseudo)
    collect_owned(run, "cible", ["linkedin"])
    record = run.finish()
    rows = {r["item_id"]: r for r in store.read_items(["owned"])}
    assert set(rows) == {"linkedin:post:7300000000000000001", "linkedin:post:7300000000000000002"}
    assert rows["linkedin:post:7300000000000000001"]["likes"] == 120
    assert record["errors"] == [] and record["bilan"]["engie/linkedin"]["dans_periode"] >= 2


@responses.activate
def test_cli_journalise_meme_en_cas_d_exception(monkeypatch, tmp_path):
    import enquete.cli as cli
    from enquete.storage import Store as _Store
    monkeypatch.setenv("PSEUDO_SALT", "sel-de-test-0123456789")
    monkeypatch.setenv("SCRAPECREATORS_API_KEY", "cle")
    monkeypatch.setattr(cli, "Store", lambda: _Store(tmp_path / "data"))
    def boom(*a, **k):
        raise ValueError("panne simulée")
    monkeypatch.setattr("enquete.collectors.advocacy.collect_advocacy", boom)
    assert cli.main(["collect", "advocacy"]) == 1
    log = (tmp_path / "data" / "logs" / "runs.jsonl").read_text(encoding="utf-8")
    assert "panne simulée" in log and '"arret": "erreur"' in log


@responses.activate
def test_facebook_passe_par_l_url_de_la_page(settings, store, pseudo):
    settings.comptes["organisations"]["engie"].update({"instagram": None, "facebook_page_id": "123"})
    responses.get(BASE_URL + "/v1/facebook/profile/posts", json={"posts": [
        {"id": "p1", "text": "Roland-Garros", "publishTime": 1780000000, "reactionCount": 5}], "cursor": None})
    run = Run("owned", settings, store, client=ScrapeCreatorsClient("cle", CreditBudget(100), pause=0), pseudo=pseudo)
    collect_owned(run, "cible", ["facebook"], with_comments=False)
    assert "url=https%3A%2F%2Fwww.facebook.com%2F123" in responses.calls[0].request.url
    assert store.read_items(["owned"])[0]["item_id"] == "facebook:post:p1"
