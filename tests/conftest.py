import pytest

from enquete.config import Settings
from enquete.privacy import Pseudonymizer
from enquete.storage import Store

SALT = "sel-de-test-0123456789"


@pytest.fixture
def settings() -> Settings:
    return Settings(
        enquete={
            "enquete": {"pays": "FR"},
            "periodes": {
                "dispositif": {"debut": "2026-04-01", "fin": "2026-06-30"},
                "annee": {"debut": "2025-12-01", "fin": "2026-11-30"},
                "ecoute_rg": {"debut": "2026-05-11", "fin": "2026-06-14"},
                "concurrents": {"debut": "2025-12-01", "fin": "2026-11-30"},
            },
            "budget": {"credits_max_par_run": 100, "pages_max_posts": 5, "pages_max_commentaires": 2,
                       "pages_max_recherche": 2, "posts_max_avec_commentaires": 10},
            "mots_roland_garros": ["roland-garros", "roland garros", "#rg2026"],
        },
        comptes={"organisations": {
            "engie": {"nom": "ENGIE", "groupe": "cible", "recherche": "ENGIE", "instagram": "engie_test",
                      "linkedin": "https://www.linkedin.com/company/engie/", "verifie": True},
            "edf": {"nom": "EDF", "groupe": "concurrent", "verifie": False},
        }},
        requetes={"ecoute": {"cercle_2_pendant_rg": {"requetes": ["ENGIE Roland-Garros"]}},
                  "presse": {"engie": ["ENGIE"]}},
        grille={
            "dimensions": {
                "tonalite": {"codes": {"positive": "", "negative": "", "neutre": "", "mixte": ""}},
                "couleur": {"codes": {"vert": "", "rouge": "", "neutre": ""}},
                "theme": {"codes": {"prix_factures": "", "sponsoring_evenements": "", "autre": ""}},
                "role_engagement": {"codes": {"participation_jeu": "", "comprehension_lien": "", "autre": ""}},
                "locuteur": {"codes": {"particulier": "", "indetermine": ""}},
            },
            "pre_etiquetage": {
                "jeu_concours": ["concours", "à gagner", "je tente"],
                "lien_energie": ["énergie", "électricité", "verte", "solaire"],
                "btob": ["entreprises", "solution"],
                "appel_action": ["en savoir plus", "contactez"],
            },
            "controle": {"part_double_codage": 0.5, "accord_minimum": 0.8},
        },
        watchlist={},
    )


@pytest.fixture
def pseudo(settings) -> Pseudonymizer:
    return Pseudonymizer(SALT, settings.public_handles())


@pytest.fixture
def store(tmp_path) -> Store:
    return Store(tmp_path / "data")
