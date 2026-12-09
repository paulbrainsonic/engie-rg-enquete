"""Corrections du 9 décembre 2026 : URL et titres d'auteurs non publics, mentions à tiret,
pré-étiquetage par mots entiers, fusion des doublons et export des messages à titre seul."""
import json

from enquete.classify import PreTagger, keyword_pattern
from enquete.coding import compile_rows, export_batches
from enquete.privacy import Pseudonymizer, harden, neutral_url
from enquete.storage import Item


def test_mention_a_tiret_reste_entiere():
    pseudo = Pseudonymizer("sel-de-test-0123456789", {"roland-garros"})
    clean = pseudo.scrub_text("linkedin", "Merci @Roland-Garros et @jean-pierre.martin.")
    assert "@roland-garros" in clean
    assert "jean" not in clean and "pierre" not in clean and clean.endswith(".")


def test_page_linkedin_de_marque_reconnue_par_son_url():
    pseudo = Pseudonymizer("sel-de-test-0123456789", {"engie-entreprises-et-collectivites"})
    url = "https://www.linkedin.com/company/engie-entreprises-et-collectivites/"
    assert pseudo.author("linkedin", url) == ("engie-entreprises-et-collectivites", True)
    assert pseudo.author("linkedin", "https://www.linkedin.com/in/jean-martin")[0].startswith("u_")


def test_url_neutres():
    li = "https://fr.linkedin.com/posts/jean-martin_withengie-activity-7468303024695919617-zTPI?utm=x"
    assert neutral_url("linkedin", li) == "https://www.linkedin.com/feed/update/urn:li:activity:7468303024695919617/"
    assert neutral_url("linkedin", "https://www.linkedin.com/pulse/mon-article-jean-martin") is None
    tt = "https://www.tiktok.com/@fan_du_tennis/video/7645960674656587031?_r=1&u_code=abc"
    assert neutral_url("tiktok", tt) == "https://www.tiktok.com/@/video/7645960674656587031"
    assert neutral_url("x", "https://x.com/fan_du_tennis/status/2120850752771891293") \
        == "https://x.com/i/status/2120850752771891293"
    assert neutral_url("youtube", "https://www.youtube.com/watch?v=y8vcTphSDkA&ab_channel=Fan") \
        == "https://www.youtube.com/watch?v=y8vcTphSDkA"
    assert neutral_url("reddit", "https://www.reddit.com/user/fan/comments/1abc/titre/") \
        == "https://www.reddit.com/user/[masque]/comments/1abc/titre/"


def test_harden_ne_touche_pas_les_comptes_publics():
    public = {"item_id": "linkedin:post:1", "platform": "linkedin", "kind": "post", "author_is_public": True,
              "url": "https://www.linkedin.com/posts/engie_activity-7468303024695919617", "title": "ENGIE"}
    assert not harden(public) and public["title"] == "ENGIE"
    private = Item(item_id="linkedin:post:7468303024695919617", platform="linkedin", kind="post",
                   collector="advocacy", author="u_abc", author_is_public=False,
                   url="https://www.linkedin.com/posts/jean-martin_x-activity-7468303024695919617-ab",
                   title="#withengie | Jean Martin", text="Merci @u_0123456789ab-Garros",
                   extra={"headline_mentions_org": False})
    assert harden(private)
    assert private.title is None and "jean" not in private.url
    assert private.text == "Merci @roland-garros" and "headline_mentions_org" not in private.extra


def test_pre_etiquetage_par_mots_entiers(settings):
    settings.grille["pre_etiquetage"] = {
        "lien_energie": ["vert", "renouvelable*"], "btob": ["solution*"],
        "jeu_concours": ["concours*", "giveaway*", "chance to win", "contest closes"]}
    tagger = PreTagger(settings)
    tag = lambda text: tagger.tag_post({"text": text})
    assert not tag("Découvert au tournoi")["lien_energie"]
    assert tag("Un court tout vert")["lien_energie"] and tag("100 % renouvelables")["lien_energie"]
    assert tag("Nos solutions")["btob"]
    assert tag("GIVEAWAY time!")["jeu_concours"] and tag("Your chance to win tickets")["jeu_concours"]
    assert keyword_pattern(["#concours"]).search("#concoursrg")
    # le tennis anglais parle de « contests » (matchs) : seules les formules de jeu comptent
    assert not tag("Defined by fierce contests")["jeu_concours"] and tag("Contest closes on June 23")["jeu_concours"]


def test_doublons_gardent_le_statut_public_et_toutes_les_requetes(store):
    common = dict(item_id="linkedin:post:9", platform="linkedin", kind="post", text="RG")
    store.write_items("advocacy", [Item(collector="advocacy", query="q1", author="engie",
                                        author_is_public=True, url="https://a", **common)])
    store.write_items("listening", [Item(collector="listening", query="q2", author="u_x",
                                         author_is_public=False, url=None, **common)])
    (row,) = compile_rows(store)
    assert row["author_is_public"] and row["author"] == "engie" and row["collector"] == "listening"
    assert row["collecteurs"] == "advocacy | listening" and row["requetes"] == "q1 | q2"


def test_export_des_messages_a_titre_seul(store, settings):
    store.write_items("listening", [Item(item_id="youtube:post:1", platform="youtube", kind="post",
                                         collector="listening", title="ENGIE au tournoi", text=None)])
    export_batches(store, settings, "ecoute")
    line = json.loads((store.root / "coding" / "lot_001.jsonl").read_text(encoding="utf-8").splitlines()[0])
    assert line["id"] == "youtube:post:1" and "ENGIE au tournoi" in line["texte"]
