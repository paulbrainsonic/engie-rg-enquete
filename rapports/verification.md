# Vérification indépendante — Enquête ENGIE × Roland-Garros

_Contrôle du 2026-12-08, passage 3 (final) · rapports vérifiés : synthese.md, volet1_dispositif.md, volet2_ecoute.md, volet3_concurrence.md, volet4_presse.md, annexes/volet2_emetteurs.csv · aucun rapport ni fichier de `data/` modifié par le vérificateur_

_Version des données : commit `d5ac852` du dépôt (8 décembre 2026). Les chiffres de ce rapport sont ceux de cette version ; les tables recalculées depuis (pré-étiquetage par mots entiers et pseudonymisation renforcée, 9 décembre 2026) peuvent différer sur le pré-étiquetage._

## Historique

| Passage | Statut | ÉCHEC | À REVOIR | Principaux points |
|---|---|---|---|---|
| 1 | **BLOQUÉ** | 5 | 30 | Base presse ENGIE fausse (692 au lieu de 746, apostrophes) et reprise dans la synthèse ; positions de Batho et Mikolajczak omises ; « 7 pubs pour ConnectHers et le WAI » au lieu de 3 (volet III et synthèse) |
| 2 | **BLOQUÉ** | 1 | 8 | Les 5 ÉCHEC du passage 1 sont corrigés. Nouvel ÉCHEC : l'annexe `volet2_emetteurs.csv` rendait des particuliers identifiables. À REVOIR : condition de double codage, 6 points du volet IV, 1 renvoi du volet III. |
| 3 | **LIVRABLE** | 0 | 0 | L'annexe ne contient plus que des effectifs. Les 8 À REVOIR sont corrigés et recalculés. Aucune ancienne valeur ne subsiste hors de la note de correction du volet IV. |

# LIVRABLE

Plus aucun ÉCHEC ni aucun À REVOIR. Deux points d'attention ne bloquent pas la livraison : ils sont annoncés dans les rapports eux-mêmes ou se trouvent hors du livrable.
- **Verdict H0 provisoire, et c'est écrit.** La comparaison de clarté avec le top 5 repose sur un codage à lecteur unique. Les volets I et III et la synthèse le disent tous, de façon cohérente, et demandent un double codage avant tout verdict ferme (la synthèse le range dans « À compléter par l'agence avant 2027 »). À planifier, mais rien à corriger dans le livrable.
- **Hors livrable.** Les noms en clair de `data/processed/items_advocacy.jsonl` (voir « Remarques hors périmètre ») sont à corriger dans le collecteur, par la CLI.

| Rapport | ÉCHEC | À REVOIR |
|---|---|---|
| synthese.md | 0 | 0 |
| volet1_dispositif.md | 0 | 0 |
| volet2_ecoute.md | 0 | 0 |
| annexes/volet2_emetteurs.csv | 0 | 0 |
| volet3_concurrence.md | 0 | 0 |
| volet4_presse.md | 0 | 0 |
| **Total** | **0** | **0** |

## Passage 3 : contrôle des éléments modifiés

| Point du passage 2 | Élément vérifié | Résultat | Détail |
|---|---|---|---|
| ÉCHEC : annexe des émetteurs | `rapports/annexes/volet2_emetteurs.csv` : contenu | OK | 45 lignes (en-tête en plus), colonnes `emetteur`, `plateforme`, `auteur`, `regle`, `n`. 694 messages au total. Aucun identifiant, URL, pseudonyme `u_…` ni @ : contrôle automatique sur toutes les colonnes. Les qualificatifs individuels du passage 2 (« client mécontent », « visite du campus »…) sont remplacés par « lecture du message par l'analyste ». Il reste quelques cases à n=1 (par exemple invité sur Instagram, invité sur TikTok), mais sans identifiant, ce qui n'ajoute rien à ce que le volet II publie déjà : acceptable. |
| ÉCHEC : annexe des émetteurs | Totaux par émetteur comparés au volet II | OK | tiers 294 ; marque 54 + écosystème 151 + partenaire 1 = 206 ; sponsorisé 61 ; médias 90 ; salariés 36 ; invités 5 ; politiques 2. C'est exactement le tableau « Qui parle » du volet II. Vue (a) = tiers + invités = 299. J'ai recalculé les 45 cases depuis `data/coding/emetteurs_volet2.csv` joint à items.csv (plateforme, auteur public ou non) : 45 sur 45 identiques. |
| ÉCHEC : annexe des émetteurs | Phrases du volet II (Sources, Limites, annexe A) et synthèse § 5 | OK | Exactes : l'annexe livrée ne contient que des effectifs (45 lignes, 694 messages) ; le détail est dans `data/coding/emetteurs_volet2.csv`, hors livrable ; 618 des 694 messages viennent d'auteurs non publics, nombre vérifié. Remarque : `data/coding/` n'est pas exclu par `.gitignore`. Le fichier sera donc dans le dépôt privé, comme `codes.csv` et `data/processed/`, qui contiennent déjà ces identifiants. C'est conforme à la pratique du projet, à condition de ne pas diffuser ce dossier hors de l'équipe. |
| Double codage | Volet I (Limites), volet III (Limites, Point H0, Réponse courte), synthèse (H0, « À compléter avant 2027 ») | OK | **La cohérence me suffit.** Plus aucune phrase ne fait du double codage une condition de publication ou de livraison (recherche de « avant publication » et « avant livraison » : 0 occurrence). Les trois textes disent la même chose : H0 est provisoire, et un double codage est requis avant un verdict ferme. Le volet I écrit « recommandé », le volet III « nécessaire avant tout verdict ferme » : les deux sont compatibles, puisque le premier parle du calendrier et le second de la condition du verdict. |
| Volet III, Bonnes pratiques n° 4 | « (volet I pour le détail) » | OK | Corrigé. |
| Volet IV, aide de 75 € | « 24 titres de 24 médias différents relaient l'annonce, dont 22 entre le 25 et le 28 septembre » | OK | Recompté : 17 + 2 + 1 + 2 = 22 (puis 1 le 29/09, 1 le 10/10). |
| Volet IV, citation de D. Batho | « il faut investir dans la sortie des énergies fossiles et la sobriété par la rénovation des logements » | OK | Identique au texte de la fiche votons-2027 (source : delphinebatho.fr/priorites), relevé au passage 2. |
| Volet IV, motifs sans nom propre | Épisodes : `epstein`, `perquisi` ; sujets : `dati` retiré | OK | `epstein` seul : 15 titres et 14 médias ; `perquisi` seul : 15 titres et 15 médias, comme avant. Aucune occurrence de « aidan » ni de « dati » dans les rapports. Les noms propres restants dans les expressions (melenchon, bompard, lecornu, macgregor, clamadieu, giannuzzi) sont ceux d'élus ou de dirigeants, comme l'écrit le rapport. |
| Volet IV, 3 thèmes reclassés | Bourse 133 (17,8 %), Incidents 91 (12,2 %), Clients 98 (13,1 %) ; En bref n° 2 ; tonalité | OK | Recalculé avec les 11 expressions désormais publiées. Bourse 133, Autres 115, Clients 98, Renouvelables 95, Incidents 91, Nucléaire belge 72, Acquisitions 45, Réseaux 25, Sport 24, Politique 20, Gouvernance + Data 14 + 14 = 28 ; total 746. Les 8 titres reclassés sont bien 7 « toutes les recommandations des analystes » ou relèvement de recommandation (vers Bourse) et 1 « prix de la fondation ENGIE » (vers Clients) ; les 15 titres sur la perquisition restent dans Incidents grâce à `perquisi`. Tonalité inchangée : 130/76/532/8, mois les plus négatifs 15/39, 23/74, 22/99. L'En bref n° 2 reprend 17,8 % (133) et 12,2 % (91). |
| Volet IV, médias financiers | « au moins 19,0 % (142/746) » et liste des 15 médias | OK | Recompté média par média : 38 + 27 + 20 + 13 + 12 + 8 + 6 + 6 + 3 + 2 + 2 + 2 + 1 + 1 + 1 = 142, et 142/746 = 19,0 %. L'exclusion des Echos (71) est écrite. |
| Volet IV, statut de M. Tondelier | Limites et ligne n° 36 de la liste | OK | La contradiction est écrite et sourcée : votons-2027 dit « n'est plus candidate depuis le 30/11 » ; Toute l'Europe (03/12), presidentielle-france.fr (08/12) et poligraph.fr la gardent. La règle « 2 suivis sur 3 » est appliquée, avec confirmation demandée après le vote du 10 au 13/12. |
| Volet IV, bilan des positions | « 37 candidats ; une position pour 20, aucune pour 17 » (En bref n° 5, bilan, synthèse § 3) | OK | Cohérent avec la règle, qui retient M. Tondelier : 20 + 17 = 37, et les 20 noms du bilan sont bien ceux qui ont au moins une case remplie. Si son retrait était confirmé, on aurait 36 candidats, 19 positions et 17 sans : la Limite le prévoit. |
| Volet IV, `watchlist.yaml` | « Même règle que pour le tableau » ; 20 pages pour 19 candidats ; 18 candidats en commentaire | OK | 27 entrées actives = 7 suivis transversaux + 20 pages de candidats. Asselineau, Le Pen et Zemmour sont tous trois en commentaire avec le motif « campagne antérieure ». 37 − 19 = 18. La règle est symétrique. |
| Volet IV, formulation des scénarios | « M. Le Pen » au lieu de « RN » | OK | Corrigé dans les quatre scénarios concernés. « RN » reste dans l'En bref n° 4, où tous les acteurs sont désignés par leur parti (LFI, PCF, RN) : c'est homogène. |
| Anciennes valeurs | Recherche dans les 5 rapports de 126, 99, 97, « 16,9 % », « dont 20 entre », « aidan », « dati », « 21 pages », « pour 20 candidats » | OK | Seules occurrences : la note de correction du volet IV (« incidents 99 → 91, Bourse 126 → 133, clients 97 → 98 »), voulue, et des nombres sans rapport (PPE 97, 126 messages neutres, médiane de 126 interactions, langue 97). La synthèse ne cite aucun chiffre de sujet ou de tonalité presse. |
| Confidentialité, tous rapports | Identifiants, @, verbatims, noms | OK | Seul identifiant d'auteur « non public » dans items.csv : linkedin:post:7468217485327126528, la page ENGIE Entreprises et Collectivités. Elle est citable (page de marque, voir le passage 2). Aucune citation de plus de 25 mots. Aucun nom de particulier. |

## Rappel des contrôles des passages 1 et 2 toujours valides

- **Synthèse** :
  - Tous les chiffres du tableau des verdicts et des § 3 à 5 ont été recalculés ou retrouvés dans le volet cité : 411 occurrences contrôlées automatiquement, 30 à la main.
  - H0 « partiellement confirmée (fragile), faible à moyen » suit la règle, avec la sensibilité écrite avant le verdict.
  - H1 (moyen), H2 (fort) et H3 (moyen) suivent leur règle de décision.
  - Les bases 206, 214 et 236 sont réconciliées.
- **Volet I** : inventaire, mécaniques, top 10, taux, série co-brandée, créateurs, ads, commentaires, quiz, advocacy, périmètre (196 posts sur la période), impressions LinkedIn (au moins 5,7 M, part RG au plus 3,5 %), codage 11/28 (fourchette de 9 à 14) : tout est retrouvé.
- **Volet II** : vue (a) n=299 (−28,4 ; 47,2 % de rouge), vue (b) (267/694, 29 reclassés), cercles, base 214, tableaux rouge et vert, effet RG : tout est retrouvé exactement. Seul l'écart sur la période stricte vient de l'extrapolation des dates, et il est expliqué dans les Limites.
- **Volet III** : 18 scores, médiane « clarté du lien » 4, ENGIE 2,8 (6e ex aequo), taux de compréhension, surperformances, parts d'ads (30/428, 24/157), flamme EDF (n=2, 8,6×), BNP (3 pubs sur 7), Perrier 14/20, liens : tout est conforme.
- **Volet IV** : base 746, volumes, épisodes, Engie Open (22 titres, 12 médias), familles de mots, liste de 37 candidats, règle de sources appliquée de façon symétrique (échantillon de 9 candidats), 45 liens du passage 1 et 10 du passage 2 : tout est conforme.

## Remarques hors périmètre

Elles sont sans effet sur le statut.
- `data/processed/items_advocacy.jsonl` : les champs `url` et `title` de posts LinkedIn de particuliers contiennent leur nom en clair (slug du profil, « #withengie | Prénom Nom »). CLAUDE.md décrit pourtant `data/processed/` comme pseudonymisé. Aucun rapport ne reprend ces noms. Il faut corriger la pseudonymisation dans le collecteur `advocacy` (CLI), puis régénérer.
- `data/analysis/items.csv` marque comme non publique la page ENGIE Entreprises et Collectivités (linkedin:post:7468217485327126528), à cause du dédoublonnage sous `listening`. Le drapeau est à corriger par la CLI.

## Méthode

- Recalculs faits avec pandas, par des scripts écrits pour ce contrôle (`/tmp/verif/*.py`, non versionnés). Les fichiers de `data/analysis/` n'ont pas changé depuis le passage 1.
- Sujets et tonalité du volet IV : les 11 expressions désormais publiées dans le rapport, appliquées par mon propre code aux titres normalisés (apostrophes typographiques converties).
- Annexe des émetteurs : chaque case recalculée depuis `data/coding/emetteurs_volet2.csv` joint à `data/analysis/items.csv`.
