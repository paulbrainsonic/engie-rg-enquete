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
