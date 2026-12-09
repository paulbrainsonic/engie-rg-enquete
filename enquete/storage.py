"""Schéma commun des données et écriture sur disque.

- data/raw/       réponses brutes des API (jamais versionnées : données personnelles)
- data/processed/ enregistrements normalisés et pseudonymisés (versionnés)
- data/logs/      journal des collectes et des crédits consommés
"""
from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

from enquete.config import DATA_DIR


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


@dataclass
class Item:
    item_id: str                      # "<plateforme>:<type>:<id natif>"
    platform: str                     # instagram, tiktok, linkedin, facebook, youtube, x, threads, reddit, press, web…
    kind: str                         # post | comment | ad | article | search_result | page
    collector: str                    # owned | listening | advocacy | influence | ads | press | pages | import
    org: str | None = None            # clé d'organisation (config/comptes.yaml) quand l'item vient d'un compte suivi
    query: str | None = None          # requête qui a fait remonter l'item
    url: str | None = None
    parent_id: str | None = None      # item_id du post parent pour un commentaire
    author: str | None = None         # compte public en clair, sinon pseudonyme u_xxx
    author_is_public: bool = False
    published_at: str | None = None   # ISO 8601 UTC
    title: str | None = None
    text: str | None = None
    likes: int | None = None
    comments: int | None = None
    shares: int | None = None
    views: int | None = None
    followers: int | None = None      # abonnés de l'auteur au moment de la collecte (comptes publics)
    is_paid_partnership: bool | None = None
    extra: dict[str, Any] = field(default_factory=dict)
    collected_at: str = field(default_factory=now_iso)

    def to_dict(self) -> dict:
        return asdict(self)


_SLUG_RE = re.compile(r"[^a-z0-9]+")


def slug(text: str) -> str:
    return _SLUG_RE.sub("-", (text or "").lower()).strip("-")[:60] or "x"


class Store:
    def __init__(self, root: Path | None = None):
        self.root = Path(root) if root else DATA_DIR
        for sub in ("raw", "processed", "logs", "analysis", "coding"):
            (self.root / sub).mkdir(parents=True, exist_ok=True)

    # --- brut -----------------------------------------------------------
    def raw_path(self, collector: str, name: str) -> Path:
        day = datetime.now(timezone.utc).strftime("%Y%m%d")
        path = self.root / "raw" / collector / day / f"{slug(name)}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        return path

    def append_raw(self, path: Path, record: dict) -> None:
        with path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")

    # --- normalisé ------------------------------------------------------
    def processed_path(self, collector: str) -> Path:
        return self.root / "processed" / f"items_{collector}.jsonl"

    def write_items(self, collector: str, items: Iterable[Item]) -> int:
        path = self.processed_path(collector)
        count = 0
        with path.open("a", encoding="utf-8") as fh:
            for item in items:
                line = json.dumps(item.to_dict(), ensure_ascii=False)
                fh.write(line.encode("utf-8", "replace").decode("utf-8") + "\n")
                count += 1
        return count

    def read_items(self, collectors: Iterable[str] | None = None) -> list[dict]:
        rows: list[dict] = []
        pattern = "items_*.jsonl"
        for path in sorted((self.root / "processed").glob(pattern)):
            name = path.stem.removeprefix("items_")
            if collectors and name not in collectors:
                continue
            with path.open(encoding="utf-8") as fh:
                rows.extend(json.loads(line) for line in fh if line.strip())
        return rows

    def reharden(self, dry_run: bool = False) -> dict[str, int]:
        """Réapplique `privacy.harden` aux fichiers normalisés déjà écrits.

        Seules les lignes modifiées sont réécrites ; les autres restent identiques à l'octet près,
        pour que la fusion git des collectes concurrentes reste simple.
        """
        from enquete.privacy import harden

        changed: dict[str, int] = {}
        for path in sorted((self.root / "processed").glob("items_*.jsonl")):
            out, count = [], 0
            with path.open(encoding="utf-8") as fh:
                for line in fh:
                    if not line.strip():
                        out.append(line)
                        continue
                    record = json.loads(line)
                    if harden(record):
                        count += 1
                        out.append(json.dumps(record, ensure_ascii=False) + "\n")
                    else:
                        out.append(line)
            changed[path.name] = count
            if count and not dry_run:
                tmp = path.with_name(path.name + ".tmp")
                tmp.write_text("".join(out), encoding="utf-8")
                tmp.replace(path)
        return changed

    # --- journal --------------------------------------------------------
    def log_run(self, record: dict) -> None:
        with (self.root / "logs" / "runs.jsonl").open("a", encoding="utf-8") as fh:
            fh.write(json.dumps({"at": now_iso(), **record}, ensure_ascii=False) + "\n")
