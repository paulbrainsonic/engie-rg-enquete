"""Client ScrapeCreators : appels, reprises sur erreur, pagination et garde-fou de crédits.

Documentation des endpoints : https://docs.scrapecreators.com
Définitions de référence utilisées ici : dépôt GitHub ScrapeCreators/scrapecreators-cli (api-config/).
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Callable, Iterator

import requests

BASE_URL = "https://api.scrapecreators.com"


class ScrapeCreatorsError(RuntimeError):
    def __init__(self, status: int, path: str, message: str):
        super().__init__(f"ScrapeCreators {status} sur {path} : {message}")
        self.status = status
        self.path = path


class BudgetExceeded(RuntimeError):
    pass


@dataclass
class CreditBudget:
    max_credits: int
    spent: int = 0
    remaining_reported: int | None = None
    calls: int = 0
    by_path: dict[str, int] = field(default_factory=dict)

    def check(self, estimate: int = 1) -> None:
        if self.spent + estimate > self.max_credits:
            raise BudgetExceeded(
                f"Budget de {self.max_credits} crédits atteint ({self.spent} dépensés). "
                "Augmenter budget.credits_max_par_run dans config/enquete.yaml si c'est voulu."
            )

    def record(self, path: str, charged: int, remaining: int | None) -> None:
        self.spent += charged
        self.calls += 1
        self.by_path[path] = self.by_path.get(path, 0) + charged
        if remaining is not None:
            self.remaining_reported = remaining


class ScrapeCreatorsClient:
    def __init__(
        self,
        api_key: str,
        budget: CreditBudget,
        session: requests.Session | None = None,
        on_response: Callable[[str, dict, dict], None] | None = None,
        max_retries: int = 3,
        timeout: int = 60,
        pause: float = 0.2,
    ):
        if not api_key:
            raise ValueError("SCRAPECREATORS_API_KEY manquante.")
        self.session = session or requests.Session()
        self.session.headers.update({"x-api-key": api_key, "accept": "application/json"})
        self.budget = budget
        self.on_response = on_response
        self.max_retries = max_retries
        self.timeout = timeout
        self.pause = pause

    def get(self, path: str, estimate: int = 1, **params: Any) -> dict:
        params = {k: v for k, v in params.items() if v is not None and v != ""}
        for key, value in list(params.items()):
            if isinstance(value, bool):
                params[key] = "true" if value else "false"
        self.budget.check(estimate)
        last_error: Exception | None = None
        for attempt in range(self.max_retries + 1):
            try:
                resp = self.session.get(BASE_URL + path, params=params, timeout=self.timeout)
            except requests.RequestException as exc:  # réseau
                last_error = exc
                time.sleep(min(2 ** attempt, 20))
                continue
            if resp.status_code in (429, 500, 502, 503, 504):
                last_error = ScrapeCreatorsError(resp.status_code, path, resp.text[:300])
                time.sleep(min(2 ** (attempt + 1), 30))
                continue
            if resp.status_code >= 400:
                raise ScrapeCreatorsError(resp.status_code, path, resp.text[:300])
            data = resp.json()
            charged = data.get("credits_charged")
            charged = int(charged) if isinstance(charged, (int, float)) else 1
            remaining = data.get("credits_remaining")
            self.budget.record(path, charged, remaining if isinstance(remaining, (int, float)) else None)
            if self.on_response:
                self.on_response(path, params, data)
            if self.pause:
                time.sleep(self.pause)
            return data
        raise last_error or RuntimeError(f"Échec sur {path}")

    def paginate(
        self,
        path: str,
        params: dict,
        page_param: str,
        next_value: Callable[[dict, int], Any],
        max_pages: int,
        first_value: Any = None,
    ) -> Iterator[dict]:
        """Itère sur les pages. `next_value(response, page_index)` renvoie la valeur à passer
        dans `page_param` pour la page suivante, ou None pour s'arrêter."""
        value = first_value
        for index in range(max_pages):
            call_params = dict(params)
            if value is not None:
                call_params[page_param] = value
            try:
                data = self.get(path, **call_params)
            except ScrapeCreatorsError as exc:
                if exc.status == 404:  # « not_found » : aucun résultat (et aucun crédit facturé)
                    return
                raise
            yield data
            value = next_value(data, index)
            if value in (None, "", 0, False):
                break


# --- Règles de pagination par endpoint (d'après la doc ScrapeCreators) -----------------

def cursor_from(*keys: str, more_flag: str | None = None) -> Callable[[dict, int], Any]:
    def _next(data: dict, _index: int) -> Any:
        if more_flag is not None and not data.get(more_flag):
            return None
        for key in keys:
            if data.get(key):
                return data[key]
        return None
    return _next


def page_number(max_page: int) -> Callable[[dict, int], Any]:
    """Pour les endpoints paginés par numéro (LinkedIn company posts : 7 pages max ;
    recherches indexées par Google : 11 pages max)."""
    def _next(data: dict, index: int) -> Any:
        nxt = index + 2
        return nxt if nxt <= max_page else None
    return _next


def google_cursor(max_cursor: int = 11) -> Callable[[dict, int], Any]:
    def _next(data: dict, _index: int) -> Any:
        cur = data.get("cursor")
        if cur in (None, "", "null"):
            return None
        try:
            return cur if int(cur) <= max_cursor else None
        except (TypeError, ValueError):
            return cur
    return _next
