"""Regroupement thématique automatique (BERTopic), optionnel.

Installation : pip install -r requirements-analyse.txt (télécharge un modèle d'embeddings
multilingue, environ 500 Mo, et PyTorch). À lancer sur ton ordinateur plutôt que dans
GitHub Actions.
"""
from __future__ import annotations

import pandas as pd

from enquete.coding import compile_rows
from enquete.storage import Store

MODEL = "paraphrase-multilingual-MiniLM-L12-v2"


def build_topics(store: Store, collectors: list[str], min_topic_size: int = 15) -> None:
    from bertopic import BERTopic  # dépendance optionnelle
    from sentence_transformers import SentenceTransformer

    rows = [r for r in compile_rows(store) if r["collector"] in collectors and (r.get("text") or r.get("title"))]
    docs = [((r.get("title") or "") + " " + (r.get("text") or "")).strip()[:2000] for r in rows]
    if len(docs) < min_topic_size * 3:
        print(f"Trop peu de textes ({len(docs)}) pour un regroupement fiable.")
        return
    model = BERTopic(embedding_model=SentenceTransformer(MODEL), language="multilingual",
                     min_topic_size=min_topic_size, calculate_probabilities=False)
    topics, _ = model.fit_transform(docs)
    name = "_".join(collectors)
    out = store.root / "analysis"
    model.get_topic_info().to_csv(out / f"topics_{name}.csv", index=False)
    pd.DataFrame({"item_id": [r["item_id"] for r in rows], "topic": topics}).to_csv(
        out / f"topics_{name}_affectations.csv", index=False)
    print(f"{len(set(topics)) - (1 if -1 in topics else 0)} thèmes → data/analysis/topics_{name}.csv")
