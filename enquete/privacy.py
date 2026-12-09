"""Pseudonymisation des auteurs et nettoyage des textes (RGPD).

Principe : seuls les comptes de marques et d'institutions listés dans config/comptes.yaml
restent en clair. Tout autre auteur devient un identifiant stable `u_<12 caractères>`
calculé par HMAC-SHA256 avec un sel secret (PSEUDO_SALT). Sans le sel, on ne peut pas
remonter à l'auteur ; avec le même sel, un même auteur garde le même identifiant d'une
collecte à l'autre, ce qui permet de compter des auteurs uniques.

Le pseudonyme ne suffit pas si le nom reste ailleurs dans l'élément. Pour un auteur non
public, `harden` retire donc aussi :
- le pseudo ou le nom contenu dans l'URL (TikTok « /@pseudo/ », X « /pseudo/status/ »,
  LinkedIn « /posts/prenom-nom_… », « /in/… », « /pulse/…-prenom-nom ») ;
- les paramètres d'URL (codes de partage TikTok qui identifient la personne qui partage) ;
- le titre des posts LinkedIn, qui se termine par « | Prénom Nom ».
L'identifiant du post est conservé : il suffit pour retrouver la source lors d'une vérification.
"""
from __future__ import annotations

import hashlib
import hmac
import re

from enquete.config import normalize_handle

# Un pseudo peut contenir des points et des tirets internes (« @Roland-Garros »), jamais en fin.
MENTION_RE = re.compile(r"(?<![\w.])@([A-Za-z0-9_](?:[A-Za-z0-9_.-]{0,28}[A-Za-z0-9_])?)")
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE_RE = re.compile(r"(?:(?:\+|00)33[\s.-]?|0)[1-9](?:[\s.-]?\d{2}){4}")
# Données nettoyées avant la correction des tirets : « @Roland » était pseudonymisé seul.
LEGACY_ROLAND_GARROS_RE = re.compile(r"@u_[0-9a-f]{12}-Garros\b")
HANDLE_SEGMENT_RE = re.compile(r"/@[^/?#]+")


class Pseudonymizer:
    def __init__(self, salt: str, public_handles: set[str] | None = None):
        if not salt or len(salt) < 16:
            raise ValueError("PSEUDO_SALT doit faire au moins 16 caractères.")
        self._key = salt.encode("utf-8")
        self.public = {normalize_handle(h) for h in (public_handles or set())}

    def _public_form(self, handle: str | None) -> str | None:
        """Forme publique du pseudo s'il désigne un compte de marque, sinon None.

        Une URL de profil (LinkedIn) est comparée par son dernier segment
        (« …/company/engie-entreprises-et-collectivites/ » → « engie-entreprises-et-collectivites »).
        """
        if not handle:
            return None
        candidates = [normalize_handle(handle)]
        if "/" in handle:
            candidates.append(normalize_handle(handle.split("?", 1)[0].rstrip("/").split("/")[-1]))
        for h in candidates:
            if h and h in self.public:
                return h
        return None

    def is_public(self, handle: str | None) -> bool:
        return self._public_form(handle) is not None

    def author(self, platform: str, handle: str | None) -> tuple[str | None, bool]:
        """Renvoie (identifiant affichable, est_public)."""
        if not handle:
            return None, False
        public = self._public_form(handle)
        if public:
            return public, True
        digest = hmac.new(self._key, f"{platform}:{normalize_handle(handle)}".encode(), hashlib.sha256)
        return "u_" + digest.hexdigest()[:12], False

    def scrub_text(self, platform: str, text: str | None) -> str | None:
        if not text:
            return text
        text = EMAIL_RE.sub("[email]", text)
        text = PHONE_RE.sub("[tel]", text)

        def _mention(match: re.Match) -> str:
            handle = match.group(1)
            shown, _ = self.author(platform, handle)
            return "@" + (shown or "")

        return MENTION_RE.sub(_mention, text)


def neutral_url(platform: str, url: str | None, item_id: str | None = None) -> str | None:
    """URL d'un contenu d'auteur non public, sans son pseudo ni son nom, et sans paramètres.

    Renvoie None quand l'URL ne peut pas être rendue neutre (article LinkedIn « pulse », dont
    l'adresse contient le nom de l'auteur) : l'identifiant de l'élément reste disponible.
    """
    if not url:
        return url
    base = url.split("#", 1)[0]
    query = base.split("?", 1)[1] if "?" in base else ""
    base = base.split("?", 1)[0]
    if platform == "linkedin":
        m = re.search(r"(activity|ugcPost|share)[-:](\d{15,20})", url)
        if not m:
            mid = re.match(r"linkedin:post:(\d{15,20})$", item_id or "")
            m = ("activity", mid.group(1)) if mid else None
        else:
            m = (m.group(1), m.group(2))
        if re.search(r"linkedin\.com/(posts|in|pulse|feed)/", base):
            return f"https://www.linkedin.com/feed/update/urn:li:{m[0]}:{m[1]}/" if m else None
        return base
    if platform == "tiktok":
        m = re.search(r"/(video|photo)/(\d+)", base)
        return f"https://www.tiktok.com/@/{m.group(1)}/{m.group(2)}" if m else HANDLE_SEGMENT_RE.sub("", base)
    if platform == "x":
        m = re.search(r"/status/(\d+)", base)
        return f"https://x.com/i/status/{m.group(1)}" if m else None
    if platform == "youtube":
        m = re.search(r"(?:^|&)v=([\w-]{6,})", query)
        return f"https://www.youtube.com/watch?v={m.group(1)}" if m else HANDLE_SEGMENT_RE.sub("", base)
    if platform == "reddit":
        return re.sub(r"/(?:user|u)/[^/]+", "/user/[masque]", re.sub(r"/r/u_[^/]+", "/r/u_[masque]", base))
    return HANDLE_SEGMENT_RE.sub("", base)


def _get(obj, key):
    return obj.get(key) if isinstance(obj, dict) else getattr(obj, key, None)


def _set(obj, key, value) -> None:
    if isinstance(obj, dict):
        obj[key] = value
    else:
        setattr(obj, key, value)


def harden(item) -> bool:
    """Retire d'un élément (Item ou dict) ce qui identifie un auteur non public. Renvoie True si modifié."""
    changed = False
    text = _get(item, "text")
    if text and LEGACY_ROLAND_GARROS_RE.search(text):
        _set(item, "text", LEGACY_ROLAND_GARROS_RE.sub("@roland-garros", text))
        changed = True
    extra = _get(item, "extra")
    if isinstance(extra, dict) and "headline_mentions_org" in extra:
        # champ abandonné : l'API renvoie le début du post, pas le titre de profil de l'auteur
        extra.pop("headline_mentions_org")
        changed = True
    if _get(item, "author_is_public") or _get(item, "kind") not in ("post", "comment"):
        return changed
    platform = _get(item, "platform")
    url = _get(item, "url")
    safe = neutral_url(platform, url, _get(item, "item_id"))
    if safe != url:
        _set(item, "url", safe)
        changed = True
    if platform == "linkedin" and _get(item, "title"):
        _set(item, "title", None)
        changed = True
    return changed
