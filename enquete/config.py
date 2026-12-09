"""Chargement de la configuration (dossier config/) et des secrets (variables d'environnement)."""
from __future__ import annotations

import os
import unicodedata
from dataclasses import dataclass, field
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(os.environ.get("ENQUETE_ROOT", Path(__file__).resolve().parent.parent))
CONFIG_DIR = ROOT / "config"
DATA_DIR = ROOT / "data"


def _load_yaml(name: str) -> dict:
    path = CONFIG_DIR / name
    if not path.exists():
        return {}
    with path.open(encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def _to_date(value: Any) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return date.fromisoformat(str(value))


@dataclass(frozen=True)
class Period:
    start: date
    end: date

    def contains(self, when: datetime | date | None) -> bool:
        if when is None:
            return True  # date inconnue : on garde, le filtrage se fera à l'analyse
        if isinstance(when, datetime):
            when = when.astimezone(timezone.utc).date() if when.tzinfo else when.date()
        return self.start <= when <= self.end

    def is_before_start(self, when: datetime | date | None) -> bool:
        if when is None:
            return False
        if isinstance(when, datetime):
            when = when.astimezone(timezone.utc).date() if when.tzinfo else when.date()
        return when < self.start


@dataclass
class Settings:
    enquete: dict = field(default_factory=dict)
    comptes: dict = field(default_factory=dict)
    requetes: dict = field(default_factory=dict)
    grille: dict = field(default_factory=dict)
    watchlist: dict = field(default_factory=dict)

    @classmethod
    def load(cls) -> "Settings":
        return cls(
            enquete=_load_yaml("enquete.yaml"),
            comptes=_load_yaml("comptes.yaml"),
            requetes=_load_yaml("requetes.yaml"),
            grille=_load_yaml("grille_codage.yaml"),
            watchlist=_load_yaml("watchlist.yaml"),
        )

    # --- périodes -------------------------------------------------------
    def period(self, name: str) -> Period:
        raw = self.enquete.get("periodes", {}).get(name)
        if not raw:
            raise KeyError(f"Période inconnue dans config/enquete.yaml : {name}")
        return Period(_to_date(raw["debut"]), _to_date(raw["fin"]))

    # --- budget ---------------------------------------------------------
    def budget(self, key: str, default: Any = None) -> Any:
        return self.enquete.get("budget", {}).get(key, default)

    @property
    def country(self) -> str:
        return self.enquete.get("enquete", {}).get("pays", "FR")

    # --- organisations --------------------------------------------------
    def organisations(self, groupe: str = "tous", only_verified: bool = True) -> dict[str, dict]:
        orgs = self.comptes.get("organisations", {})
        selected = {}
        for key, org in orgs.items():
            if groupe not in ("tous", None) and org.get("groupe") != groupe and key != groupe:
                continue
            if only_verified and not org.get("verifie", False):
                continue
            selected[key] = org
        return selected

    def public_handles(self) -> set[str]:
        """Comptes de marques / institutions dont le nom reste en clair."""
        handles: set[str] = set()
        for org in self.comptes.get("organisations", {}).values():
            for field_name in ("instagram", "tiktok", "youtube", "x", "threads"):
                if org.get(field_name):
                    handles.add(normalize_handle(org[field_name]))
            for field_name in ("nom", "recherche"):
                if org.get(field_name):
                    handles.add(normalize_handle(org[field_name]))
            for field_name in ("linkedin", "facebook"):
                if org.get(field_name):
                    handles.add(normalize_handle(str(org[field_name]).rstrip("/").split("/")[-1]))
            for other in org.get("autres_comptes") or []:
                handles.add(normalize_handle(str(other).rstrip("/").split("/")[-1]))
        return {h for h in handles if h}

    # --- mots-clés ------------------------------------------------------
    def rg_keywords(self) -> list[str]:
        return [fold(k) for k in self.enquete.get("mots_roland_garros", [])]


def normalize_handle(value: str) -> str:
    return fold(str(value)).lstrip("@").strip()


def fold(text: str) -> str:
    """Minuscules sans accents, pour les comparaisons de mots-clés."""
    text = unicodedata.normalize("NFKD", text or "")
    text = "".join(c for c in text if not unicodedata.combining(c))
    return text.lower()


def env(name: str, required: bool = False) -> str | None:
    value = os.environ.get(name)
    if required and not value:
        raise RuntimeError(
            f"Variable d'environnement manquante : {name}. "
            "En local, la mettre dans .env ; dans GitHub Actions, l'ajouter en secret du dépôt."
        )
    return value
