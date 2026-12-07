---
description: Lancer les collectes de l'enquête dans le bon ordre, avec estimation et contrôle des crédits ScrapeCreators
argument-hint: "[etape] — vide pour tout le plan, ou : comptes | engie | ads | advocacy | partenaires | concurrents | ecoute | presse"
---

Tu pilotes les collectes de l'enquête ENGIE × Roland-Garros. Lis `CLAUDE.md`. Étape demandée : $ARGUMENTS

Avant chaque étape qui consomme des crédits : affiche l'estimation, vérifie l'historique avec
`python -m enquete budget`, puis lance. Après chaque étape : résume éléments collectés, crédits
dépensés et erreurs (dernière ligne de `data/logs/runs.jsonl`). Si une erreur revient sur tout un
endpoint, arrête l'étape et explique.

| # | Étape | Commande | Crédits estimés |
|---|---|---|---|
| 0 | comptes | `python -m enquete discover --groupe tous` puis **validation humaine** de `config/comptes.yaml` (`verifie: true`) | ≈ 7 par organisation (≈ 180) |
| 1 | engie | `python -m enquete collect owned --groupe cible` | 100 à 300 |
| 2 | ads | `python -m enquete collect ads --groupe cible` puis `--groupe partenaire` et `--groupe concurrent` | 150 à 400 (urgent : avant mai 2027) |
| 3 | advocacy | `python -m enquete collect advocacy` | 100 à 200 |
| 4 | partenaires | `python -m enquete collect owned --groupe partenaire --plateformes instagram,tiktok,linkedin --top-commentaires 10` | 300 à 600 |
| 5 | concurrents | `python -m enquete collect owned --groupe concurrent` | 100 à 250 |
| 6 | ecoute | `python -m enquete collect listening --cercle 2` puis `--cercle 3` | 400 à 900 |
| 7 | presse | `python -m enquete collect press`, `collect articles`, `collect pages`, `collect wayback` | 0 |
| 8 | tables | `python -m enquete metrics` | 0 |

Étape 0 obligatoire avant toute autre : ne passe jamais toi-même `verifie: true`. Présente les
propositions de `config/comptes_decouverts.yaml` sous forme de tableau (organisation, plateforme,
compte proposé, certifié, abonnés) et demande la validation.

Si aucune étape n'est précisée, propose le plan complet avec le total estimé et attends l'accord.
