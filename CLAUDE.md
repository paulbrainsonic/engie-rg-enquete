# Enquête ENGIE × Roland-Garros — consignes pour Claude et ses agents

## Contexte

L'agence répond à l'appel d'offres d'ENGIE (référencement de 5 agences « réseaux sociaux et
influence » pour 2 ans, renouvelables 2 ans). Le brief demande une enquête sur le partenariat
ENGIE × Roland-Garros pour préparer le dispositif social media de l'édition 2027.

**Problème** : le partenariat génère visibilité, engagement et sans doute des leads BtoB, mais le
lien entre ENGIE et Roland-Garros n'est pas compris.

**Hypothèse à tester** : bons résultats quantitatifs, résultats qualitatifs insuffisants.

| Code | Hypothèse |
|---|---|
| H0 | Le lien ENGIE ↔ RG n'est pas compris |
| H1 | La visibilité ne se transforme pas en considération |
| H2 | L'engagement vient des mécaniques (jeux, influence), pas d'une préférence de marque |
| H3 | Le bénéfice d'image n'est pas converti en opportunités BtoB |

Le plan détaillé (objectifs, méthode, règles de décision) est dans le doc « Enquête ENGIE ×
Roland-Garros — Objectifs, méthode et système ». Les règles ci-dessous en sont le résumé opérationnel.

## Les quatre volets

| Volet | Question | Agent | Rapport |
|---|---|---|---|
| I | Dispositif social 2026 : quoi, pour qui, qu'est-ce qui a marché ? | `volet1-dispositif` | `rapports/volet1_dispositif.md` |
| II | Écoute : couleur des conversations, tensions (rouge), points forts (vert) | `volet2-ecoute` | `rapports/volet2_ecoute.md` |
| III | Concurrence : partenaires RG 2026, EDF, TotalEnergies | `volet3-concurrence` | `rapports/volet3_concurrence.md` |
| IV | Presse et présidentielle 2027 | `volet4-presse` | `rapports/volet4_presse.md` |
| — | Codage des messages selon `config/grille_codage.yaml` | `codeur` | `data/coding/*.codes.jsonl` |
| — | Verdict H0-H3 et enseignements 2027 | `synthese` | `rapports/synthese.md` |
| — | Contrôle indépendant de chaque chiffre | `verificateur` | `rapports/verification.md` |

Commandes : `/collecte` (collectes, dans l'ordre, avec estimation de crédits) puis `/enquete`
(analyse complète et rapports).

## Règles d'or (tous les agents)

1. **Chaque chiffre a une source.** Après chaque chiffre, indiquer le fichier et le filtre :
   `(données : data/analysis/posts_comptes.csv, org=engie, rg=True, n=42)` ou un lien `[source](url)`.
   Pas de chiffre de mémoire, pas d'estimation non signalée.
2. **Toujours donner n.** Un pourcentage sans effectif n'est pas publiable. Sous 30 éléments, écrire
   « indicatif ».
3. **Séparer constat, interprétation et recommandation**, dans cet ordre, avec des intertitres ou
   des formulations explicites (« On observe… », « Cela suggère… », « Pour 2027… »).
4. **Aucune donnée personnelle dans les rapports.** Les auteurs non publics sont des pseudonymes
   (`u_xxx`) : ne jamais tenter de les réidentifier. Un verbatim fait au plus 25 mots et ne contient
   ni nom, ni @ de particulier, ni détail permettant d'identifier quelqu'un ; sinon le reformuler.
   Les comptes de marques et d'institutions peuvent être nommés.
5. **Neutralité politique** (volet IV) : décrire les positions des candidats avec leurs sources,
   sans les juger, avec le même effort de recherche pour chacun.
6. **Budget ScrapeCreators** : avant toute collecte, estimer les crédits (`python -m enquete budget`
   pour l'historique). Ne jamais relever `budget.credits_max_par_run` sans accord humain.
7. **Ne jamais modifier à la main** `data/processed/` ni `data/analysis/` : tout passe par la CLI.
8. **Écrire en français**, phrases courtes, chiffres avec unités et dates.

## Données

```
data/raw/          réponses brutes des API (local, non versionné, données personnelles)
data/processed/    items_<collecteur>.jsonl — normalisé et pseudonymisé
data/analysis/     tables CSV produites par `python -m enquete metrics` (à lire en priorité)
data/coding/       lots à coder (lot_XXX.jsonl) et codes (lot_XXX.codes.jsonl)
data/logs/         runs.jsonl : journal des collectes et des crédits
```

Colonnes communes (`items.csv`) : `item_id, platform, kind (post|comment|ad|article|page|search_result),
collector (owned|listening|advocacy|ads|press|articles|pages|import), org, query, url, parent_id,
author, author_is_public, published_at, title, text, likes, comments, shares, views, followers,
is_paid_partnership`.

Tables d'analyse clés : `posts_comptes.csv` (posts des comptes suivis avec `rg`, `jeu_concours`,
`lien_energie`, `btob`, `appel_action`, `surperformance`), `synthese_comptes.csv`,
`commentaires_preetiquetes.csv`, `ads_resume.csv`, `ads_detail.csv`, `ecoute_volumes.csv`,
`presse_volumes.csv`, `presse_gdelt_timelines.csv`, `codes.csv`, `accord_codage.csv`, `topics_*.csv`.

**Dates LinkedIn approximatives** : pour les posts de pages entreprise (`collector == "owned"`,
`platform == "linkedin"`), LinkedIn ne donne qu'une date relative (« il y a 6 mois ») ; la date
enregistrée est donc précise au mois près seulement. Ne pas en tirer de chronologie fine ; les posts
retrouvés un par un (détail du post) ont, eux, une date exacte.

**Pseudonymisation.** Pour un auteur non public, l'URL est réduite à l'identifiant du contenu (sans
pseudo ni nom, sans paramètres) et le titre des posts LinkedIn est retiré. Après toute modification de
ces règles, lancer `python -m enquete pseudonymiser` puis `python -m enquete metrics`.

**Version des rapports.** Les rapports livrés le 8 décembre 2026 portent sur les données du commit
`d5ac852`. Le pré-étiquetage a été corrigé ensuite (v2, mots entiers) : les tables actuelles peuvent
différer des valeurs de pré-étiquetage citées dans ces rapports.

Les étiquettes `rg`, `jeu_concours`, `lien_energie`… sont un **pré-étiquetage par mots-clés** :
elles servent à trier. Le rapport s'appuie sur les codes de l'agent codeur (`codes.csv`) quand ils
existent, et signale l'écart avec le pré-étiquetage s'il dépasse 10 points.

## CLI

```bash
python -m enquete discover --groupe tous          # propose les comptes officiels (validation humaine ensuite)
python -m enquete collect owned --groupe cible     # ENGIE : posts + commentaires des posts RG
python -m enquete collect owned --groupe partenaire --plateformes instagram,tiktok,linkedin --top-commentaires 10
python -m enquete collect owned --groupe concurrent
python -m enquete collect ads --groupe cible       # puis partenaire, concurrent
python -m enquete collect advocacy
python -m enquete collect listening --cercle 2     # puis --cercle 3
python -m enquete collect press                    # sans crédits
python -m enquete collect articles && python -m enquete collect pages && python -m enquete collect wayback
python -m enquete metrics
python -m enquete coding export --cible commentaires_dispositif   # puis --cible ecoute
python -m enquete coding import && python -m enquete coding accord
python -m enquete topics --collecteurs listening   # optionnel (requirements-analyse.txt)
python -m enquete budget
python -m enquete pseudonymiser --essai            # réapplique les règles de pseudonymisation (sans --essai : écrit)
```

Pour une vérification ponctuelle sur une plateforme, le serveur MCP `scrapecreators` (`.mcp.json`)
ou `npx @scrapecreators/cli` sont disponibles ; chaque appel coûte des crédits.

## Échéance à surveiller

Les bibliothèques publicitaires ne gardent les ads qu'environ un an après leur dernière diffusion :
**collecter les ads de RG 2026 avant mai 2027.**
