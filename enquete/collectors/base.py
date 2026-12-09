"""Socle commun des collecteurs : client, pseudonymisation, écriture, journal."""
from __future__ import annotations

import traceback
from datetime import date, datetime, timedelta, timezone
from typing import Iterable

from enquete.config import Period, Settings, env, fold
from enquete.normalize import Ctx, parse_iso
from enquete.privacy import Pseudonymizer, harden
from enquete.scrapecreators import BudgetExceeded, CreditBudget, ScrapeCreatorsClient, ScrapeCreatorsError
from enquete.storage import Item, Store


class Run:
    """Une exécution de collecte : un client, un fichier brut, un fichier normalisé, un journal."""

    def __init__(self, name: str, settings: Settings | None = None, store: Store | None = None,
                 client: ScrapeCreatorsClient | None = None, pseudo: Pseudonymizer | None = None,
                 needs_scrapecreators: bool = True):
        self.name = name
        self.settings = settings or Settings.load()
        self.store = store or Store()
        self.pseudo = pseudo or Pseudonymizer(env("PSEUDO_SALT", required=True), self.settings.public_handles())
        self.raw_file = self.store.raw_path(name, name)
        self.errors: list[dict] = []
        self.stats: dict[str, dict] = {}
        self.saved = 0
        self._seen: set[str] = set()
        self.started = datetime.now(timezone.utc)
        if client is not None:
            self.client = client
            if getattr(client, "on_response", None) is None:
                client.on_response = self._on_response
        elif needs_scrapecreators:
            budget = CreditBudget(int(self.settings.budget("credits_max_par_run", 3000)))
            self.client = ScrapeCreatorsClient(env("SCRAPECREATORS_API_KEY", required=True), budget,
                                               on_response=self._on_response)
        else:
            self.client = None

    # --- brut -----------------------------------------------------------
    def _on_response(self, path: str, params: dict, data: dict) -> None:
        self.store.append_raw(self.raw_file, {"path": path, "params": params, "data": data})

    # --- contexte -------------------------------------------------------
    def ctx(self, org: str | None = None, query: str | None = None,
            org_handle: str | None = None, followers: int | None = None) -> Ctx:
        return Ctx(collector=self.name, pseudo=self.pseudo, org=org, query=query,
                   org_handle=org_handle, followers=followers)

    # --- écriture -------------------------------------------------------
    def save(self, items: Iterable[Item]) -> list[Item]:
        fresh = [i for i in items if i.item_id not in self._seen]
        self._seen.update(i.item_id for i in fresh)
        for item in fresh:
            harden(item)
        self.saved += self.store.write_items(self.name, fresh)
        return fresh

    def error(self, where: str, exc: Exception) -> None:
        self.errors.append({"where": where, "error": str(exc)[:500], "type": type(exc).__name__})
        print(f"  ! {where} : {exc}")
        if not isinstance(exc, (ScrapeCreatorsError, BudgetExceeded)):
            traceback.print_exc()

    def guarded(self, where: str, fn, *args, **kwargs):
        """Exécute une étape ; une erreur est journalisée sans arrêter la collecte,
        sauf le dépassement de budget qui arrête tout."""
        try:
            return fn(*args, **kwargs)
        except BudgetExceeded:
            raise
        except Exception as exc:  # noqa: BLE001
            self.error(where, exc)
            return None

    def finish(self, **details) -> dict:
        budget = getattr(self.client, "budget", None)
        record = {
            "collector": self.name,
            "started": self.started.replace(microsecond=0).isoformat(),
            "saved": self.saved,
            "credits_spent": getattr(budget, "spent", 0),
            "credits_remaining_reported": getattr(budget, "remaining_reported", None),
            "credits_by_endpoint": getattr(budget, "by_path", {}),
            "errors": self.errors,
            "bilan": self.stats,
            **details,
        }
        self.store.log_run(record)
        print(f"{self.name} : {self.saved} éléments enregistrés, {record['credits_spent']} crédits, "
              f"{len(self.errors)} erreur(s).")
        return record


# --- outils partagés ----------------------------------------------------------------

def mentions_any(item: Item, keywords: list[str]) -> bool:
    blob = fold(" ".join(filter(None, [item.title, item.text, item.url])))
    return any(k in blob for k in keywords)


def page_is_older_than(items: list[Item], period: Period) -> bool:
    """Vrai si tous les éléments datés de la page sont antérieurs au début de la période."""
    dates = [parse_iso(i.published_at) for i in items if i.published_at]
    return bool(dates) and all(period.is_before_start(d) for d in dates)


def in_period(item: Item, period: Period) -> bool:
    return period.contains(parse_iso(item.published_at))


def engagement(item: Item) -> int:
    return (item.likes or 0) + (item.comments or 0) + (item.shares or 0)


def date_posted_option(period: Period, options: list[tuple[int, str]], today: date | None = None) -> str:
    """Choisit le plus petit filtre de date d'une plateforme qui couvre le début de la période."""
    today = today or date.today()
    days = (today - period.start).days
    for max_days, label in options:
        if days <= max_days:
            return label
    return options[-1][1]


def ads_window(period: Period, max_days_back: int = 364, today: date | None = None) -> tuple[date, date]:
    """Fenêtre compatible avec les bibliothèques publicitaires (pas plus d'un an en arrière,
    pas aujourd'hui)."""
    today = today or date.today()
    start = max(period.start, today - timedelta(days=max_days_back))
    end = min(period.end, today - timedelta(days=1))
    return start, end
