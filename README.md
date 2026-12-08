# Enquête ENGIE × Roland-Garros — système de collecte et d'analyse

Ce dépôt collecte les données publiques nécessaires à l'enquête (réseaux sociaux, publicités,
presse), les pseudonymise, les transforme en tables d'analyse, puis les fait analyser par des
agents Claude spécialisés (un par volet du brief, un codeur, une synthèse, un vérificateur).

Méthode complète : doc « Enquête ENGIE × Roland-Garros — Objectifs, méthode et système ».
Consignes des agents : [`CLAUDE.md`](CLAUDE.md).

## Démarrage

### 1. Mettre le dépôt sur GitHub

Créer un dépôt **privé** (ex. `engie-rg-enquete`) et y pousser ce dossier.

### 2. Ajouter les secrets

Settings → Secrets and variables → Actions → New repository secret :

| Secret | Obligatoire | Où l'obtenir |
|---|---|---|
| `SCRAPECREATORS_API_KEY` | oui | app.scrapecreators.com |
| `PSEUDO_SALT` | oui | `python -c "import secrets; print(secrets.token_urlsafe(32))"` — le garder identique toute l'enquête |
| `META_ACCESS_TOKEN` | non | Meta for Developers, après vérification d'identité (couverture UE des ads) |
| `MEDIACLOUD_API_KEY` | non | search.mediacloud.org (gratuit) |

### 3. Valider les comptes à suivre

Actions → « Collecte réseaux sociaux » → Run workflow → `discover`. Le fichier
`config/comptes_decouverts.yaml` propose, pour chaque organisation, les comptes trouvés sur chaque
plateforme. Recopier les bons dans `config/comptes.yaml` et passer `verifie: true`.
**Rien n'est collecté tant qu'une organisation n'est pas vérifiée.**

### 4. Lancer les collectes, dans cet ordre

La commande `tout` du workflow enchaîne les étapes ci-dessous, puis la presse, et enregistre
les données après chaque étape. Elle s'arrête si le solde ScrapeCreators passe sous
`plancher_credits` (5 000 par défaut). On peut aussi lancer chaque étape séparément :

| Ordre | Commande (workflow) | Crédits estimés |
|---|---|---|
| 1 | `owned-cible` (ENGIE) | 100 à 300 |
| 2 | `ads-cible`, `ads-partenaire`, `ads-concurrent` — **avant mai 2027** | 150 à 400 |
| 3 | `advocacy` | 100 à 200 |
| 4 | `owned-partenaire` | 300 à 600 |
| 5 | `owned-concurrent` | 100 à 250 |
| 6 | `listening-2`, puis `listening-3` | 400 à 900 |

Total d'une passe complète : environ 1 500 à 3 000 crédits (estimation ; 1 crédit ≈ 1 requête).
Chaque collecte s'arrête d'elle-même à `budget.credits_max_par_run` (3 000 par défaut).

La veille presse tourne seule chaque matin (workflow « Veille presse »). Lancer une fois le mode
`complet` pour rattraper l'année écoulée.

### 5. Analyser

Ouvrir le dépôt avec Claude Code et lancer `/enquete` : codage des messages, quatre rapports de
volet, synthèse, puis vérification indépendante. Les rapports arrivent dans `rapports/`.

## En local (alternative à GitHub Actions)

```bash
bash outils/installer_outils.sh            # .venv + dépendances + .env à remplir
source .venv/bin/activate
python -m enquete discover --groupe tous
python -m enquete collect owned --groupe cible
python -m enquete metrics
python -m enquete budget
```

Options : `--extra` (Media Cloud, décodeur Google News, collectes de secours), `--analyse`
(BERTopic), `--4cat`, `--zeeschuimer`. Détail des outils : [`outils/README.md`](outils/README.md).

## Confidentialité

- Les auteurs qui ne sont pas des marques ou des institutions deviennent des pseudonymes `u_xxx`
  (HMAC-SHA256 avec `PSEUDO_SALT`). Les @mentions, e-mails et téléphones sont masqués dans les textes.
- Les réponses brutes (`data/raw/`) ne sont jamais versionnées ; dans GitHub Actions, elles sont
  gardées 14 jours en artefact privé pour le débogage.
- Pour LinkedIn, le titre de profil n'est pas conservé (seulement s'il mentionne ENGIE) et les
  abonnés sont réduits à une tranche.
- Supprimer `data/` et les artefacts à la fin de la mission.

## Structure

```
config/          périodes, comptes, requêtes, grille de codage, pages surveillées
enquete/         code Python (CLI : python -m enquete --help)
  collectors/    owned, ads, advocacy, listening, press, pages, discover, zeeschuimer
data/            processed/ (pseudonymisé), analysis/ (tables CSV), coding/, logs/
rapports/        rapports des agents
.claude/         agents, commandes /collecte et /enquete, skills ScrapeCreators (MIT)
.github/         workflows : collecte sociale (manuelle), veille presse (quotidienne), tests
docker/          changedetection.io
outils/          installation, 4CAT, Zeeschuimer
tests/           tests unitaires (python -m pytest)
```
