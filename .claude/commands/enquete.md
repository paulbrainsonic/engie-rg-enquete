---
description: Produire l'analyse complète (codage, quatre volets, synthèse, vérification) à partir des données collectées
argument-hint: "[volet] — vide pour tout, ou : codage | volet1 | volet2 | volet3 | volet4 | synthese | verification"
---

Tu orchestres l'analyse de l'enquête ENGIE × Roland-Garros. Lis `CLAUDE.md`. Demande : $ARGUMENTS

## Déroulé complet

1. **État des données** : `python -m enquete metrics`, puis vérifie que chaque volet a ses données
   (posts ENGIE, commentaires, ads, écoute, presse, partenaires). Liste ce qui manque et propose la
   collecte correspondante (`/collecte <etape>`) avant de continuer.
2. **Codage**
   - `python -m enquete coding export --cible commentaires_dispositif` puis `--cible ecoute`.
   - Lance un agent `codeur` par lot `data/coding/lot_XXX.jsonl`, en parallèle (5 au plus à la fois).
   - Puis un agent `codeur` par lot de contrôle `lot_XXX_controle.jsonl`, dans des invocations
     séparées (codage à l'aveugle).
   - `python -m enquete coding import` puis `python -m enquete coding accord`. Si une dimension
     est sous l'accord minimum : précise la définition concernée dans `config/grille_codage.yaml`
     (note la modification), supprime les codes du lot et recode-le.
3. **Volets** : lance en parallèle `volet1-dispositif`, `volet2-ecoute`, `volet3-concurrence`,
   `volet4-presse`. Chaque agent écrit son rapport dans `rapports/`.
4. **Synthèse** : agent `synthese` → `rapports/synthese.md`.
5. **Vérification** : agent `verificateur` (jamais l'agent qui a écrit) → `rapports/verification.md`.
   Tant que le statut est BLOQUÉ : fais corriger chaque ÉCHEC par l'agent du volet concerné,
   puis relance la vérification. Trois tours au plus ; ensuite, présente les points restants.
6. **Restitution** : résume en 10 lignes le verdict sur H0-H3 avec le niveau de preuve, liste les
   fichiers produits et les limites principales.
