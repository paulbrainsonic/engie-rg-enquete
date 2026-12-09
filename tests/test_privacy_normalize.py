from enquete.normalize import (Ctx, ad_meta, ig_post, li_post_detail, to_int, to_iso, tt_comment, tt_video,
                               x_post)
from enquete.privacy import Pseudonymizer


def test_pseudonyme_stable_et_comptes_publics(pseudo):
    a1, pub1 = pseudo.author("instagram", "Marie_Dupont")
    a2, _ = pseudo.author("instagram", "@marie_dupont")
    assert a1 == a2 and a1.startswith("u_") and not pub1
    assert pseudo.author("instagram", "engie_test") == ("engie_test", True)
    # un autre sel donne un autre pseudonyme
    other = Pseudonymizer("un-autre-sel-tres-long", set())
    assert other.author("instagram", "marie_dupont")[0] != a1


def test_nettoyage_texte(pseudo):
    text = "Bravo @engie_test et @jean.martin ! écrivez à jean@exemple.fr ou 06 12 34 56 78"
    clean = pseudo.scrub_text("instagram", text)
    assert "@engie_test" in clean
    assert "jean.martin" not in clean and "@u_" in clean
    assert "[email]" in clean and "[tel]" in clean


def test_conversions():
    assert to_int("1,2k") is None or to_int("1.2K") == 1200
    assert to_int("3 456") == 3456
    assert to_iso(1748736000) == "2025-06-01T00:00:00+00:00"
    assert to_iso(1748736000000) == "2025-06-01T00:00:00+00:00"
    assert to_iso("Sun Jun 01 10:00:00 +0000 2026") == "2026-06-01T10:00:00+00:00"
    assert to_iso("2026-06-01T10:00:00Z") == "2026-06-01T10:00:00+00:00"
    assert to_iso("il y a 2 semaines") is None


def test_instagram_post(pseudo):
    ctx = Ctx(collector="owned", pseudo=pseudo, org="engie", org_handle="engie_test", followers=1000)
    item = ig_post({"pk": "1", "code": "ABC", "taken_at": 1780000000, "caption": {"text": "Roland-Garros ☀️"},
                    "like_count": 10, "comment_count": 2, "user": {"username": "engie_test"}}, ctx)
    assert item.item_id == "instagram:post:1"
    assert item.url == "https://www.instagram.com/p/ABC/"
    assert item.author == "engie_test" and item.author_is_public and item.followers == 1000


def test_tiktok_video_et_commentaire(pseudo):
    ctx = Ctx(collector="listening", pseudo=pseudo, query="ENGIE")
    video = tt_video({"aweme_info": {"aweme_id": "9", "desc": "match", "create_time": 1780000000,
                                     "statistics": {"digg_count": 5, "comment_count": 1, "share_count": 0,
                                                    "play_count": 100},
                                     "author": {"unique_id": "fan_du_tennis"}}}, ctx)
    assert video.views == 100 and video.author.startswith("u_")
    comment = tt_comment({"cid": "c1", "text": "@ami1 @ami2", "create_time": 1780000000, "digg_count": 0,
                          "user": {"unique_id": "x"}}, video.item_id, ctx)
    assert comment.parent_id == video.item_id and "@u_" in comment.text


def test_linkedin_detail_pseudonymise_et_garde_commentaires(pseudo):
    ctx = Ctx(collector="advocacy", pseudo=pseudo, org="engie")
    detail = {"url": "https://www.linkedin.com/posts/jean-martin_engie-activity-7333305862695919617-zTPI",
              "datePublished": "2026-05-30T08:00:00Z", "description": "Fier de Roland-Garros avec ENGIE",
              "headline": "Ingénieur chez ENGIE", "likeCount": 42, "commentCount": 1,
              "author": {"name": "Jean Martin", "url": "https://www.linkedin.com/in/jean-martin", "followers": 2500},
              "comments": [{"id": "k1", "author": "Paul", "text": "Bravo", "linkedinUrl": "https://linkedin.com/in/paul"}]}
    post, comments = li_post_detail(detail, ctx, org_slug="engie")
    assert post.item_id == "linkedin:post:7333305862695919617"
    assert post.author.startswith("u_") and post.followers is None
    assert post.extra["author_followers_bucket"] == "1k-10k" and "headline_mentions_org" not in post.extra
    assert len(comments) == 1 and comments[0].parent_id == post.item_id


def test_x_post_depuis_compte(pseudo):
    ctx = Ctx(collector="owned", pseudo=pseudo, org="engie", org_handle="engie_test")
    item = x_post({"rest_id": "55", "legacy": {"created_at": "Sun Jun 01 10:00:00 +0000 2026", "full_text": "RG",
                                               "favorite_count": 3, "retweet_count": 1, "quote_count": 1,
                                               "reply_count": 0}}, ctx)
    assert item.url == "https://x.com/engie_test/status/55" and item.shares == 2


def test_ad_meta(pseudo):
    ctx = Ctx(collector="ads", pseudo=pseudo, org="engie")
    ad = ad_meta({"ad_archive_id": "123", "page_name": "ENGIE", "start_date": 1780000000, "end_date": 1781000000,
                  "snapshot": {"body": {"text": "Énergie verte à Roland-Garros"}, "cta_text": "En savoir plus"}}, ctx)
    assert ad.kind == "ad" and ad.extra["cta"] == "En savoir plus" and ad.text.startswith("Énergie")


def test_discover_tiktok_formes_complete_et_allegee():
    from enquete.collectors.discover import _tiktok_user
    full = {"user_info": {"unique_id": "engie", "nickname": "ENGIE", "follower_count": 1200, "custom_verify": "Verified"}}
    trimmed = {"uniqueId": "engie", "nickname": "ENGIE", "verified": True, "followerCount": 1200}
    assert _tiktok_user(full) == _tiktok_user(trimmed) == {"handle": "engie", "nom": "ENGIE", "certifie": True,
                                                           "abonnes": 1200}
