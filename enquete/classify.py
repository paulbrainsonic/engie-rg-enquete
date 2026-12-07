"""Pré-étiquetage automatique par mots-clés (avant le codage fin par l'agent codeur).

Ces étiquettes servent à trier et à compter vite ; elles ne remplacent pas le codage :
le rapport cite les codes de l'agent, et le pré-étiquetage sert de contrôle croisé.
"""
from __future__ import annotations

import re

from enquete.config import Settings, fold

MENTION_ONLY_RE = re.compile(r"^(\s*@\S+\s*)+$")


def _s(value) -> str:
    """Texte sûr : les cellules vides de pandas (NaN) deviennent une chaîne vide."""
    return value if isinstance(value, str) else ""


class PreTagger:
    def __init__(self, settings: Settings):
        conf = settings.grille.get("pre_etiquetage", {})
        self.lists = {name: [fold(w) for w in words] for name, words in conf.items()}
        self.rg = settings.rg_keywords()

    def _has(self, name: str, blob: str) -> bool:
        return any(w in blob for w in self.lists.get(name, []))

    def tag_post(self, row: dict) -> dict:
        blob = fold(" ".join(filter(None, [_s(row.get("title")), _s(row.get("text"))])))
        return {
            "rg": any(k in blob for k in self.rg),
            "jeu_concours": self._has("jeu_concours", blob),
            "lien_energie": self._has("lien_energie", blob),
            "btob": self._has("btob", blob),
            "appel_action": self._has("appel_action", blob),
            "influence": str(row.get("is_paid_partnership")).lower() in ("true", "1") or (row.get("kind") == "post" and not row.get("author_is_public")),
        }

    def tag_comment(self, row: dict) -> dict:
        text = _s(row.get("text"))
        blob = fold(text)
        mentions = text.count("@")
        participation = bool(MENTION_ONLY_RE.match(text)) or self._has("jeu_concours", blob) or mentions >= 2
        return {
            "participation_jeu_probable": participation,
            "mentionne_energie": self._has("lien_energie", blob),
            "mentionne_marque": "engie" in blob,
            "longueur": len(text),
        }
