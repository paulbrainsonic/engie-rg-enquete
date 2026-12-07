"""Pseudonymisation des auteurs et nettoyage des textes (RGPD).

Principe : seuls les comptes de marques et d'institutions listés dans config/comptes.yaml
restent en clair. Tout autre auteur devient un identifiant stable `u_<12 caractères>`
calculé par HMAC-SHA256 avec un sel secret (PSEUDO_SALT). Sans le sel, on ne peut pas
remonter à l'auteur ; avec le même sel, un même auteur garde le même identifiant d'une
collecte à l'autre, ce qui permet de compter des auteurs uniques.
"""
from __future__ import annotations

import hashlib
import hmac
import re

from enquete.config import normalize_handle

MENTION_RE = re.compile(r"(?<![\w.])@([A-Za-z0-9_.]{2,30})")
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE_RE = re.compile(r"(?:(?:\+|00)33[\s.-]?|0)[1-9](?:[\s.-]?\d{2}){4}")


class Pseudonymizer:
    def __init__(self, salt: str, public_handles: set[str] | None = None):
        if not salt or len(salt) < 16:
            raise ValueError("PSEUDO_SALT doit faire au moins 16 caractères.")
        self._key = salt.encode("utf-8")
        self.public = {normalize_handle(h) for h in (public_handles or set())}

    def is_public(self, handle: str | None) -> bool:
        return bool(handle) and normalize_handle(handle) in self.public

    def author(self, platform: str, handle: str | None) -> tuple[str | None, bool]:
        """Renvoie (identifiant affichable, est_public)."""
        if not handle:
            return None, False
        if self.is_public(handle):
            return normalize_handle(handle), True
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
