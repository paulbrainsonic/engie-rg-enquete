"""Préparation des lots pour l'agent codeur, import des codes et mesure de cohérence.

Flux :
1. `coding export` écrit data/coding/lot_XXX.jsonl (messages à coder) et
   data/coding/lot_XXX_controle.jsonl (10 % recodés à l'aveugle, dans un passage séparé).
2. L'agent codeur écrit lot_XXX.codes.jsonl et lot_XXX_controle.codes.jsonl
   (une ligne par message : {"id": ..., "tonalite": ..., "couleur": ..., "theme": ..., ...}).
3. `coding import` valide les codes contre la grille et compile data/analysis/codes.csv.
4. `coding accord` calcule l'accord et le kappa de Cohen par dimension.
"""
from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

from enquete.config import Settings
from enquete.storage import Store

DIMENSIONS = ["pertinence", "tonalite", "couleur", "theme", "role_engagement", "locuteur"]


def _sample(item_id: str, share: float) -> bool:
    h = int(hashlib.sha256(item_id.encode()).hexdigest()[:8], 16)
    return (h % 10_000) / 10_000 < share


def export_batches(store: Store, settings: Settings, cible: str, size: int = 200,
                   collectors: list[str] | None = None) -> list[Path]:
    """cible = commentaires_dispositif (volet I) ou ecoute (volet II)."""
    rows = compile_rows(store)
    by_id = {r["item_id"]: r for r in rows}
    if cible == "commentaires_dispositif":
        selected = [r for r in rows if r["kind"] == "comment" and r["collector"] in ("owned", "advocacy")]
    elif cible == "ecoute":
        # On ne code que les messages qui parlent d'ENGIE, ou qui commentent un post qui en parle :
        # les recherches remontent aussi des contenus sans rapport (homonymes, vidéos génériques).
        def mentions(r: dict) -> bool:
            return "engie" in ((r.get("title") or "") + " " + (r.get("text") or "")).lower()
        selected = [r for r in rows if r["collector"] == "listening" and (r.get("text") or r.get("title"))
                    and (mentions(r) or mentions(by_id.get(r.get("parent_id") or "", {})))]
    else:
        raise ValueError("cible inconnue : commentaires_dispositif | ecoute")
    if collectors:
        selected = [r for r in selected if r["collector"] in collectors]
    already = {json.loads(l)["id"] for p in (store.root / "coding").glob("lot_*.jsonl")
               if not p.name.endswith(".codes.jsonl") for l in p.open(encoding="utf-8") if l.strip()}
    selected = [r for r in selected if r["item_id"] not in already and (r.get("text") or "").strip()]
    share = float(settings.grille.get("controle", {}).get("part_double_codage", 0.1))
    existing = sorted((store.root / "coding").glob("lot_[0-9][0-9][0-9].jsonl"))
    start = len(existing) + 1
    paths = []
    for n, offset in enumerate(range(0, len(selected), size), start=start):
        chunk = selected[offset:offset + size]
        path = store.root / "coding" / f"lot_{n:03d}.jsonl"
        control = store.root / "coding" / f"lot_{n:03d}_controle.jsonl"
        with path.open("w", encoding="utf-8") as fh, control.open("w", encoding="utf-8") as fc:
            for r in chunk:
                parent = by_id.get(r.get("parent_id") or "")
                line = {"id": r["item_id"], "cible": cible, "plateforme": r["platform"], "type": r["kind"],
                        "date": r.get("published_at"), "texte": (r.get("title") or "") + "\n" + (r.get("text") or ""),
                        "contexte": ((parent or {}).get("text") or "")[:400] if parent else None,
                        "organisation": r.get("org")}
                fh.write(json.dumps(line, ensure_ascii=False) + "\n")
                if _sample(r["item_id"], share):
                    fc.write(json.dumps(line, ensure_ascii=False) + "\n")
        paths.append(path)
    print(f"{len(selected)} messages répartis en {len(paths)} lot(s) dans data/coding/")
    return paths


def _valid_codes(settings: Settings) -> dict[str, set[str]]:
    dims = settings.grille.get("dimensions", {})
    return {d: set((dims.get(d) or {}).get("codes", {}).keys()) for d in DIMENSIONS}


def import_codes(store: Store, settings: Settings) -> Path:
    valid = _valid_codes(settings)
    out = store.root / "analysis" / "codes.csv"
    errors = []
    rows = []
    for path in sorted((store.root / "coding").glob("lot_[0-9][0-9][0-9].codes.jsonl")):
        for n, line in enumerate(path.open(encoding="utf-8"), start=1):
            if not line.strip():
                continue
            rec = json.loads(line)
            for dim in DIMENSIONS:
                value = rec.get(dim)
                if value not in (None, "", "na") and value not in valid[dim]:
                    errors.append(f"{path.name}:{n} {dim}={value!r} hors grille")
            rows.append(rec)
    with out.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["id", *DIMENSIONS, "note"], extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    if errors:
        (store.root / "analysis" / "codes_erreurs.txt").write_text("\n".join(errors), encoding="utf-8")
        print(f"{len(errors)} code(s) hors grille : voir data/analysis/codes_erreurs.txt")
    print(f"{len(rows)} messages codés → {out}")
    return out


def cohen_kappa(a: list[str], b: list[str]) -> float | None:
    n = len(a)
    if n == 0:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb.get(k, 0) for k in ca) / (n * n)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def agreement(store: Store, settings: Settings) -> list[dict]:
    minimum = float(settings.grille.get("controle", {}).get("accord_minimum", 0.8))
    results = []
    for main in sorted((store.root / "coding").glob("lot_[0-9][0-9][0-9].codes.jsonl")):
        ctrl = main.with_name(main.name.replace(".codes.jsonl", "_controle.codes.jsonl"))
        if not ctrl.exists():
            continue
        m = {json.loads(l)["id"]: json.loads(l) for l in main.open(encoding="utf-8") if l.strip()}
        c = {json.loads(l)["id"]: json.loads(l) for l in ctrl.open(encoding="utf-8") if l.strip()}
        common = [i for i in c if i in m]
        for dim in DIMENSIONS:
            pairs = [(m[i].get(dim), c[i].get(dim)) for i in common if m[i].get(dim) and c[i].get(dim)]
            if not pairs:
                continue
            a, b = zip(*pairs)
            po = sum(x == y for x, y in pairs) / len(pairs)
            results.append({"lot": main.name.split(".")[0], "dimension": dim, "n": len(pairs),
                            "accord": round(po, 3), "kappa": round(cohen_kappa(list(a), list(b)) or 0, 3),
                            "a_recoder": po < minimum})
    out = store.root / "analysis" / "accord_codage.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["lot", "dimension", "n", "accord", "kappa", "a_recoder"])
        writer.writeheader()
        writer.writerows(results)
    print(f"Accord de codage → {out}")
    return results


def compile_rows(store: Store) -> list[dict]:
    """Toutes les sources dédoublonnées : la dernière version d'un item l'emporte."""
    latest: dict[str, dict] = {}
    for row in store.read_items():
        latest[row["item_id"]] = row
    return list(latest.values())
