# Volet III — Concurrence : partenaires de Roland-Garros 2026, EDF et TotalEnergies

_Données arrêtées au 2026-12-08 · recherche web au 2026-12-08 · sources : voir chaque tableau et la section « Sources »_

_Version des données : commit `d5ac852` du dépôt (8 décembre 2026). Les chiffres de ce rapport sont ceux de cette version ; les tables recalculées depuis (pré-étiquetage par mots entiers et pseudonymisation renforcée, 9 décembre 2026) peuvent différer sur le pré-étiquetage._

**Conventions de lecture.** Tous les fichiers cités sont dans `data/analysis/`. « Auteur » vient de
`items.csv` (jointure sur `item_id`) : **marque** = compte de la marque ; **co-post RG** = auteur @rolandgarros
(post publié à deux) ; **créateur** = auteur pseudonymisé `u_xxx`. **Surperformance** = engagement du post ÷
médiane des posts hors RG du même compte et de la même plateforme (1 = un post ordinaire). LinkedIn est exclu de
ce calcul : les posts hors RG des pages entreprise n'ont pas de métriques (médiane = 0 pour les 18 couples
org × LinkedIn) (données : posts_comptes.csv, platform=linkedin, rg=False). « Indicatif » = moins de 30 éléments.
ENGIE = comptes `engie` + `engie_france` (sauf mention contraire).

---

## En bref

1. **Top 5 des partenaires RG 2026** (score d'impact sur 5, poids égaux) : BNP Paribas 4,25 · Renault 4,0 ·
   ALL Accor 3,6 · Lacoste 3,25 · Infosys 3,2. Perrier suit (2,8). ENGIE, noté sur la même grille, obtient 2,8
   et se classerait 6e ex aequo avec Perrier, sur 21 (tableau des scores ; notes justifiées plus bas).
2. **H0 (clarté du lien).** Médiane du top 5 sur « clarté du lien » : **4/5** ; ENGIE : **3/5** (2/5 pour le seul
   compte groupe). ENGIE montre un service au travail (éclairage, recharge, services aux visiteurs) dans 7 posts
   RG sur 26 (27 %, indicatif) ; Perrier montre son produit dans 15 sur 20 (75 %, indicatif) (codage analyste,
   annexe). **Cette médiane est fragile** : recoder un seul post Lacoste la ramène à 3, le niveau d'ENGIE. Les
   commentaires qui explicitent le lien sont rares partout : 3,4 % chez ENGIE (7/206), 0,4 % en médiane du top 5
   (codes.csv × items.csv, role_engagement).
3. **H3 (BtoB).** BNP Paribas et Infosys font de RG une salle de démonstration pour les entreprises
   (Leadership Summit IA d'Infosys ; rendez-vous ConnectHers, WAI et soirée impact de BNP Paribas, objets de 3 pubs
   LinkedIn sur 7 pubs RG). ENGIE : 1 post LinkedIn RG sur les 9 publiés de fin mai à fin juin (28 collectés) et
   2 pubs LinkedIn RG sur 122 (avril–juin), sans offre ni appel à l'action BtoB.
4. **EDF et TotalEnergies** choisissent des événements où leur énergie se voit : la flamme « 100 % électrique
   conçue par EDF » (2 TikTok à 17,1× et 0,2×, médiane 8,6×, n=2, indicatif) ; les stations TotalEnergies transformées en fan zones du
   Tour de France. EDF met sa fonction dans le titre du contrat (« fournisseur officiel d'électricité bas carbone »
   d'Alpes 2030).
5. **Pratiques les plus transposables** : montrer l'énergie au travail, service par service (Orange, EDF) ;
   organiser un rendez-vous BtoB récurrent au tournoi (Infosys, BNP Paribas) ; faire porter la preuve par des
   co-posts @rolandgarros et des créateurs (Perrier, ALL Accor).

---

## Partenaires RG 2026

### Liste officielle et écarts avec `config/comptes.yaml`

**On observe.** La page partenaires de rolandgarros.com (copie du 2026-11-28) classe les partenaires en quatre
niveaux ([rolandgarros.com/partners](https://www.rolandgarros.com/en-us/partners)). La liste concorde avec celle
publiée par Sportcal le 28 janvier 2026 pour les niveaux principal, premium et fournisseur
([Sportcal](https://www.sportcal.com/news/roland-garros-adds-schweppes-to-supplier-portfolio/)) et avec les
communiqués 2026 de Haier, ALL Accor, Infosys et Perrier (cités plus bas).

| Niveau | Partenaires 2026 (site officiel) | Dans `comptes.yaml` ? |
|---|---|---|
| Principal | BNP Paribas | oui |
| Premium | Emirates, Lacoste, Renault, Rolex | oui |
| Officiel | Accor (ALL Accor), **ENGIE**, Haier, Infosys, Mastercard (logo « Priceless »), Perrier, Wilson | oui |
| Fournisseur | Hesperide, ISDIN, JCDecaux, Lavazza, Magnum, Moët Hennessy, Orange, Potel et Chabot, Schweppes, Stella Artois | oui sauf Hesperide et Potel et Chabot |

**Écarts à signaler.**
- **Adecco** figure dans `comptes.yaml` (fournisseur) mais **pas** dans la liste officielle 2026 ni dans la liste
  Sportcal de janvier 2026. Rolandgarros.com documentait encore en mai 2025 « 25 ans de partenariat » et le
  recrutement d'environ 1 300 intérimaires sur 92 métiers
  ([rolandgarros.com, 19/05/2025](https://www.rolandgarros.com/fr-fr/photo-gallery/adecco-roland-garros-exposition-25-ans-partenariat-interimaires-celebration?photo=-1)).
  Statut 2026 non confirmé : Adecco est noté ci-dessous avec cette réserve.
- **Hesperide** (mobilier) et **Potel et Chabot** (traiteur) sont fournisseurs officiels mais absents de
  `comptes.yaml` : non collectés, non notés.
- **Moët Hennessy** : la liste officielle cite le groupe LVMH ; `comptes.yaml` suit les comptes Moët & Chandon.
- **Schweppes** est nouveau en 2026 (contrat de trois éditions, jusqu'en 2028)
  ([Sportcal, 28/01/2026](https://www.sportcal.com/news/roland-garros-adds-schweppes-to-supplier-portfolio/)).

### Couverture des données par partenaire

**On observe.** La pagination (8 pages par compte) n'a pas atteint la période du tournoi pour plusieurs comptes.
Neuf partenaires n'ont aucun post RG dans l'échantillon.

| Partenaire | Posts RG collectés (marque / co-post RG / créateurs) | Fenêtre utile |
|---|---|---|
| Perrier | 30 (18 / 2 / 10) | Instagram 08/05–15/06 |
| ALL Accor | 8 (3 / 1 / 4) | Instagram 18/05–30/06 |
| Infosys, Lacoste, Renault, Wilson | 4 chacun | Lacoste : LinkedIn seulement (Instagram : 1 post, le 30/06) |
| Rolex | 3 | Instagram + LinkedIn |
| BNP Paribas, Lavazza | 2 chacun | BNP : ses contenus tennis passent par We Are Tennis (non collecté) |
| Haier, ISDIN | 1 chacun | LinkedIn seulement |
| Adecco, Emirates, JCDecaux, Magnum, Mastercard, Moët & Chandon, Orange, Schweppes, Stella Artois | 0 | Magnum, Mastercard, Stella Artois : fenêtre postérieure au tournoi |

(données : posts_comptes.csv, groupe partenaire, rg=True, n=63 posts RG ; auteur via items.csv)

### Grille de notation (5 critères, notes de 1 à 5, poids égaux)

| Critère | Mesure | Barème |
|---|---|---|
| **C1 Surperformance** | Médiane de la surperformance des posts RG **publiés par la marque seule**, hors LinkedIn | ≥ 5× → 5 · 2–5× → 4 · 1,25–2× → 3 · 0,8–1,25× → 2 · < 0,8× → 1 · aucun post → n.d. |
| **C2 Reprises** | 1 + un point par signal : (i) co-post @rolandgarros ou contenu de marque sur rolandgarros.com ; (ii) ≥ 3 posts de créateurs dans le fil ou programme créateurs documenté ; (iii) ≥ 3 titres de presse indépendante sur le partenariat (corpus presse) ; (iv) article spécialisé (marketing, distribution, secteur) | 1 à 5 |
| **C3 Clarté du lien** | 1 + A + B. **A** : produit ou service visible en fonctionnement au tournoi (2) ; rôle réel mais invisible, produit seulement exposé ou servi en hospitalité, ou rôle visible sans lien avec le métier (1) ; aucun (0). **B** : part des posts RG (marque + co-post) qui montrent le produit au travail (codage analyste) : ≥ 50 % (2), 25–49 % (1), < 25 % ou aucun post (0) | 1 à 5 |
| **C4 Activation participative** | Mécaniques ouvertes au public | 5 : plusieurs mécaniques dont une de masse, volume documenté · 4 : une mécanique à grande échelle (jeu, chasse, tournoi, compétition en ligne) · 3 : concours à quelques places ou expérience sur site ouverte · 2 : invitations seules (créateurs, VIP) · 1 : rien |
| **C5 Exploitation BtoB** | RG utilisé comme preuve auprès des entreprises | 5 : programme clients/prospects + démonstration + amplification LinkedIn · 4 : preuve de l'offre adressée aux entreprises (pub LinkedIn, unité BtoB) · 3 : contenu qui décrit ce que la marque fait au tournoi, sans offre ni appel à l'action BtoB, ou levier distribution · 2 : présence LinkedIn d'image, hospitalité · 1 : rien |

Le score est la moyenne des critères notés. Test de sensibilité : n.d. remplacé par 3. Le top 5 ne change pas
(Lacoste et Infosys sont alors à égalité, 3,2). ENGIE (2,8) est alors 6e ex aequo avec Perrier, Emirates, Haier,
ISDIN et Schweppes.

Le taux de commentaires codés `comprehension_lien` est **rapporté à côté de C3, sans entrer dans la note** :
il est presque nul pour toutes les marques dont n ≥ 30 (0 à 3,4 %), y compris celles dont le lien est évident
(Rolex 0/124, Renault 0/219). Un public qui comprend n'a pas besoin de l'écrire ; ce taux ne discrimine donc pas
(voir « Point de comparaison H0 »).

### Tableau des scores

| Rang | Partenaire | Niveau | C1 | C2 | C3 | C4 | C5 | **Score** | Critères notés |
|---|---|---|---|---|---|---|---|---|---|
| 1 | BNP Paribas | principal | n.d. | 5 | 2 | 5 | 5 | **4,25** | 4 |
| 2 | Renault | premium | 5 | 5 | 3 | 5 | 2 | **4,00** | 5 |
| 3 | ALL Accor | officiel | 4 | 4 | 4 | 4 | 2 | **3,60** | 5 |
| 4 | Lacoste | premium | n.d. | 4 | 4 | 3 | 2 | **3,25** | 4 |
| 5 | Infosys | officiel | 1 | 2 | 5 | 3 | 5 | **3,20** | 5 |
| 6 | Perrier | officiel | 1 | 4 | 5 | 2 | 2 | 2,80 | 5 |
| 7 | Emirates | premium | n.d. | 3 | 2 | 4 | 2 | 2,75 | 4 |
| 7 | Haier | officiel | n.d. | 2 | 2 | 4 | 3 | 2,75 | 4 |
| 7 | ISDIN | fournisseur | n.d. | 2 | 4 | 3 | 2 | 2,75 | 4 |
| 7 | Schweppes | fournisseur | n.d. | 4 | 2 | 2 | 3 | 2,75 | 4 |
| 11 | Rolex | premium | 4 | 2 | 3 | 1 | 2 | 2,40 | 5 |
| 12 | Orange | fournisseur | n.d. | 2 | 2 | 1 | 4 | 2,25 | 4 |
| 13 | Wilson | officiel | 1 | 1 | 3 | 4 | 1 | 2,00 | 5 |
| 14 | Mastercard | officiel | n.d. | 1 | 2 | 3 | 1 | 1,75 | 4 |
| 15 | Lavazza | fournisseur | n.d. | 1 | 2 | 1 | 2 | 1,50 | 4 |
| 16 | Adecco (statut 2026 non confirmé), JCDecaux, Magnum, Moët & Chandon, Stella Artois | fournisseur | n.d. | 1 | 2 | 1 | 1 | 1,25 | 4 |
| — | **ENGIE (référence ; 6e ex aequo)** | officiel | 2 | 3 | 3 | 3 | 3 | **2,80** | 5 |

### Justification des notes (une ligne par note)

**BNP Paribas**
- C1 n.d. : aucun post RG publié par la marque seule ; les 2 posts RG du fil sont un co-post @rolandgarros (13,1×) et un post de créateur (44,1×) (posts_comptes.csv, org=bnp_paribas, rg=True, n=2, indicatif).
- C2 = 5 : co-post RG ; série « Ball Kids Academy » avec un duo de créateurs, « plusieurs millions » de vues ([Les Gens d'Internet, 08/06/2026](https://gensdinternet.fr/2026/06/08/roland-garros-2026-les-collaborations-entre-les-marques-et-les-createurs/amp/)) ; 4 titres de presse indépendante dont L'Équipe et Sport Buzz Business (items.csv, collector=press, titre contient « BNP » et « Roland|Garros », n=5 dont 1 rolandgarros.com).
- C3 = 2 : rôle visible mais sans lien avec le métier bancaire (ramasseurs de balles) ; le seul post codable énonce ce rôle sans montrer un service (codage analyste, n=1, indicatif).
- C4 = 5 : « plus de 1000 places à gagner par tirage au sort » en pubs Meta (ads_detail.csv, org=bnp_paribas, platform=meta, rg=True, n=4) ; environ 40 000 billets à −50 % pour les moins de 25 ans ([communiqué BNP Paribas, 24/05/2026](https://cdn-group.bnpparibas.com/uploads/file/CP_BNP%20Paribas_Roland_Garros_2026.pdf)).
- C5 = 5 : 3 pubs LinkedIn sur les rendez-vous BtoB du tournoi, sur 7 pubs RG (189 au total) : ConnectHers (entrepreneures invitées le jeudi de la 2e semaine), le WAI (start-up accompagnées) et une soirée « écosystème à impact » au stade. Les 4 autres pubs RG portent sur le renouvellement « 53 ans » et sur 3 contenus tennis (ads_detail.csv, org=bnp_paribas, platform=linkedin, rg=True, n=3/7 ; 189 pubs LinkedIn lancées d'avril à juin).

**Renault**
- C1 = 5 : 207× en médiane (238× et 176×, 32,6 M et 22,9 M vues) (posts_comptes.csv, org=renault, platform=tiktok, rg=True, auteur=marque, n=2, indicatif). Amplification payante possible, non vérifiable : pas de collecte TikTok Ads pour Renault.
- C2 = 5 : contenus « eSeries by Renault » et « Junior Series by Renault » sur rolandgarros.com ; créateurs conduits aux matchs en série spéciale RG ([Les Gens d'Internet](https://gensdinternet.fr/2026/06/08/roland-garros-2026-les-collaborations-entre-les-marques-et-les-createurs/amp/)) ; 6 titres de presse auto indépendante sur la Renault 4 / Renault 5 Roland-Garros (items.csv, collector=press, titre contient « Renault » et « Roland|Garros », n=10 dont 3 rolandgarros.com et 1 Renault Group).
- C3 = 3 : A = 2, flotte officielle électrifiée à plus de 87 % et logo sur les filets des 5 principaux courts ([renault.fr](https://www.renault.fr/communications/partenariat-roland-garros.html)) ; B = 0, les 2 posts codables montrent la voiture exposée sur le stand, pas en service (codage analyste, n=2 codables sur 4, indicatif).
- C4 = 5 : jeu-concours « RG26 » en pubs Meta (ads_detail.csv, org=renault, platform=meta, rg=True, jeu_concours=True, n=1) ; eSeries, plus de 500 000 participants en 2025 ([La Réclame](https://lareclame.fr/publicis-conseil-renault-roland-garros-315695), donnée 2025).
- C5 = 2 : contenus LinkedIn RG grand public (série spéciale à 280 € par mois, ambassadeurs) ; aucune offre aux entreprises (posts_comptes.csv, org=renault, platform=linkedin, rg=True, n=2 ; ads_detail.csv, platform=linkedin, rg=True, n=2).

**ALL Accor**
- C1 = 4 : 3,08× (posts_comptes.csv, org=all_accor, rg=True, auteur=marque, n=3, indicatif).
- C2 = 4 : co-post RG à 7,88× ; 4 posts de créateurs (1,75× en médiane) (posts_comptes.csv, org=all_accor, rg=True, n=1 et n=4) ; article SportsMarketing « Le pari d'Accor » (items.csv, collector=press, n=1) ; presse en ligne ([Luxus Plus, 12/05/2026](https://luxus-plus.com/roland-garros-2026-comment-accor-transforme-le-tournoi-en-experience-immersive/)).
- C3 = 4 : A = 1, le service est l'hospitalité (lounge au stade, hôtels habillés aux couleurs de RG) ; B = 2, 2 posts sur 4 montrent le service rendu (soirée Tribune Concorde) (codage analyste, n=4, indicatif).
- C4 = 4 : concours (loge sur le Chatrier + lounge), 2 932 commentaires, 29,3× (posts_comptes.csv, item instagram:post:3905425417712508837) ; 20,9 % des commentaires codés sont des participations (codes.csv, org=all_accor, role_engagement=participation_jeu, 58/277).
- C5 = 2 : hospitalité seulement ; aucun post LinkedIn RG (posts_comptes.csv, org=all_accor, platform=linkedin, rg=True, n=0/20).

**Lacoste**
- C1 n.d. : posts RG sur LinkedIn seulement (0,21 % d'engagement/abonnés en médiane, sans ligne de base) (posts_comptes.csv, org=lacoste, platform=linkedin, rg=True, n=4, indicatif).
- C2 = 4 : créateurs habillés pour assister aux matchs ([Les Gens d'Internet](https://gensdinternet.fr/2026/06/08/roland-garros-2026-les-collaborations-entre-les-marques-et-les-createurs/amp/)) ; 8 titres indépendants, dont Les Échos, INfluencia et SportsMarketing sur le défilé au stade (items.csv, collector=press, titre contient « Lacoste », n=8).
- C3 = 4 : A = 2, le produit est porté sur le court (veste créée pour Novak Djokovic) ; B = 1, 1 post sur 4 le montre au tournoi (codage analyste, n=4, indicatif).
- C4 = 3 : Club Lacoste sur un toit du 16e, du 21 au 24 mai, ouvert au public ([FashionUnited, 20/05/2026](https://fashionunited.com/news/fashion/lacoste-elevating-collaboration-with-roland-garros-for-2026/2026052072461)).
- C5 = 2 : LinkedIn d'image (campagne, savoir-faire) ; aucune offre BtoB (posts_comptes.csv, org=lacoste, platform=linkedin, rg=True, n=4).

**Infosys**
- C1 = 1 : 0,60× (posts_comptes.csv, org=infosys, rg=True, auteur=marque, n=4, indicatif).
- C2 = 2 : page « Infosys Slam Leaderboard » sur [rolandgarros.com](https://www.rolandgarros.com/en-us/slam-leaderboard-infosys) ; aucun titre dans le corpus presse (items.csv, collector=press, n=0).
- C3 = 5 : A = 2, ses outils d'IA fonctionnent dans l'appli et le site du tournoi (commentaire IA en français, StatsBot, robot en fan zone) ([communiqué Infosys, 28/05/2026](https://www.aap.com.au/aapreleases/cision20260528ae70022/)) ; B = 2, 2 posts sur 4 (codage analyste, n=4, indicatif).
- C4 = 3 : robot « Rally » en fan zone (selfies, pronostics) (même source).
- C5 = 5 : « Infosys Leadership Summit at Roland-Garros 2026 », deux jours sur l'IA en entreprise (posts_comptes.csv, items instagram:post:3915043136770076006 et 3920008806477738427) ; partenariat prolongé jusqu'en 2031 (communiqué).

**Perrier**
- C1 = 1 : 0,68× (posts_comptes.csv, org=perrier, rg=True, auteur=marque, n=18, indicatif). Les co-posts RG font 17,0× (n=2) et les créateurs 4,44× (n=10).
- C2 = 4 : 2 co-posts RG ; 10 posts de créateurs ; 2 titres spécialisés, J'ai un pote dans la com et SportsMarketing (« pourquoi la marque est indélogeable ») (items.csv, collector=press, n=2).
- C3 = 5 : A = 2, « bulles officielles » servies au bord du court, chaise d'arbitre Perrier ([Ogilvy](https://www.ogilvy.com/fr/work/perrier-x-roland-garros)) ; B = 2, 15 posts sur 20 (codage analyste, n=20, indicatif).
- C4 = 2 : invitations (créateurs, invités de la terrasse) ; aucune mécanique ouverte trouvée.
- C5 = 2 : espaces d'hospitalité pour « VIP et partenaires » (Ogilvy) ; 0 pub LinkedIn RG (ads_detail.csv, org=perrier, platform=linkedin, rg=True, n=0/15).

**Emirates**
- C1 n.d. : 0 post RG (posts_comptes.csv, org=emirates, rg=True, n=0/43).
- C2 = 3 : rubrique « Best moments of the day by Emirates » sur rolandgarros.com (3 titres) ; Aerobuzz sur l'A380 aux couleurs du Grand Chelem (items.csv, collector=press, n=4).
- C3 = 2 : A = 1, lounges et jeu dans l'appli, aucun rôle opérationnel ([Emirates, 22/05/2026](https://www.emirates.com/media-centre/roland-garros-2026-emirates-is-back-on-the-iconic-clay-courts-bringing-world-class-experiences-to-tennis-fans/)) ; B = 0.
- C4 = 4 : jeu de vol dans l'appli RG, les meilleurs scores gagnent des places pour 2027 (même source).
- C5 = 2 : hospitalité (Emirates Lounge, Salon Philippe-Chatrier) (même source).

**Haier**
- C1 n.d. : un seul post RG, sur LinkedIn (posts_comptes.csv, org=haier, rg=True, n=1).
- C2 = 2 : 2 articles spécialisés, SportsMarketing et Sport Buzz Business (items.csv, collector=press, n=2).
- C3 = 2 : A = 1, électroménager exposé au village et dans un camping-car place de la Concorde ([Haier, 04/06/2026](https://www.haier.com/global/press-events/news/20260604_291619.shtml)) ; B = 0 (n=1).
- C4 = 4 : « Haier Clay Court Open » pour les 12–15 ans, Fans Club, pop-up à la Concorde ([communiqué Haier, 04/06/2026](https://www.aap.com.au/aapreleases/cision20260604ae76125/)).
- C5 = 3 : le post LinkedIn décrit la présence au tournoi, sans offre (posts_comptes.csv, item linkedin:post:7468317547541676032).

**ISDIN**
- C1 n.d. : un post RG, sur LinkedIn (n=1).
- C2 = 2 : « première activation internationale d'influenceurs », plus de dix marchés (source : la marque, post LinkedIn linkedin:post:7470407164113690624).
- C3 = 4 : A = 1, crème solaire distribuée et dépistages cutanés pour les joueurs ; B = 2, le post montre ces services (codage analyste, n=1, indicatif).
- C4 = 3 : stand de photoprotection et « Sun Trolleys » dans les allées (même post).
- C5 = 2 : LinkedIn de mission (cancer de la peau), sans offre.

**Schweppes**
- C1 n.d. : 1 seul post TikTok collecté, hors RG (posts_comptes.csv, org=schweppes, n=1).
- C2 = 4 : campagne avec une créatrice ([Les Gens d'Internet](https://gensdinternet.fr/2026/06/08/roland-garros-2026-les-collaborations-entre-les-marques-et-les-createurs/amp/)) ; 3 titres SportsMarketing et LSA, dont « 40 millions de boissons à la clé » (items.csv, collector=press, n=3).
- C3 = 2 : A = 1, canettes co-brandées servies sur site (Sportcal) ; B = 0.
- C4 = 2 : contenu d'influence seulement ; mécanique en grande surface non vérifiée (page LSA non accessible).
- C5 = 3 : levier distribution (dispositif « massif » en grande surface, d'après le titre LSA, indicatif).

**Rolex**
- C1 = 4 : 2,09× (posts_comptes.csv, org=rolex, rg=True, auteur=marque, hors LinkedIn, n=2, indicatif).
- C2 = 2 : un seul titre sur le partenariat (prolongation avec la FFT, Sport Buzz Business) ; 3 autres titres concernent le Rolex Paris Masters (items.csv, collector=press, n=4).
- C3 = 3 : A = 2, chronométreur officiel depuis 2019, horloges sur le court ([Rolex, 19/05/2026](https://newsroom.rolex.com/world-of-rolex/rolex-and-sports/rolex-and-tennis/roland-garros/roland-garros-2026/preview-press-release)) ; B = 0, aucun des 3 posts ne parle du chronométrage (codage analyste, n=3).
- C4 = 1 : rien d'observé.
- C5 = 2 : 1 post LinkedIn d'image (n=1).

**Orange**
- C1 n.d. : 0 post RG (posts_comptes.csv, org=orange, n=0/25, LinkedIn sans date).
- C2 = 2 : note d'analyste Omdia sur le déploiement 5G d'Orange à RG 2026 ([Omdia](https://omdia.tech.informa.com/om146600/oranges-rolandgarros-2026-5g-deployment-a-blueprint-for-event-connectivity-monetization), résumé seul) ; les 5 titres « Orange » du corpus viennent du portail Sports d'Orange (faux positifs).
- C3 = 2 : A = 1, réseau réel mais invisible ; B = 0 en organique. Ses 2 pubs LinkedIn RG montrent pourtant le réseau au travail (voir Bonnes pratiques).
- C4 = 1 : rien d'observé.
- C5 = 4 : pubs LinkedIn « un réseau qui fait vivre l'événement » et présentation par un responsable grands comptes d'Orange Events (ads_detail.csv, org=orange, platform=linkedin, rg=True, n=2/136).

**Wilson**
- C1 = 1 : 0,69× (posts_comptes.csv, org=wilson, rg=True, auteur=marque, n=4, indicatif).
- C2 = 1 : aucun co-post, créateur ou titre (n=0).
- C3 = 3 : A = 2, balle officielle de tous les matchs depuis 2020 ([rolandgarros.com, 12/11/2019](https://www.rolandgarros.com/en-us/article/wilson-sporting-goods-official-partner-of-roland-garros)) ; B = 0, aucun des 4 posts ne montre la balle en jeu (codage analyste, n=4).
- C4 = 4 : chasse aux balles dans Paris avec des places à gagner (posts_comptes.csv, item tiktok:post:7646026656682888462).
- C5 = 1 : rien d'observé.

**Mastercard**
- C1 n.d. : 0 post RG ; TikTok collecté après le tournoi (posts_comptes.csv, org=mastercard, n=0/33).
- C2 = 1 : aucun signal.
- C3 = 2 : A = 1, partenaire paiement depuis 2013 ([Priceless](https://www.priceless.com/sports/product/228170/the-backstage-of-roland-garros)) ; B = 0.
- C4 = 3 : expériences et accès prioritaires pour les porteurs de carte (même source).
- C5 = 1 : 0 pub LinkedIn RG (ads_detail.csv, org=mastercard, platform=linkedin, rg=True, n=0/67 sur avril–juin).

**Lavazza**
- C1 n.d. : RG sur LinkedIn seulement (n=2).
- C2 = 1 : aucun signal.
- C3 = 2 : A = 1, café officiel servi sur site ; B = 0 (codage analyste, n=2).
- C4 = 1 : rien d'observé.
- C5 = 2 : LinkedIn d'image avec Jannik Sinner (n=2).

**Adecco, JCDecaux, Magnum, Moët & Chandon, Stella Artois** (même profil)
- C1 n.d. : 0 post RG (posts_comptes.csv, org ∈ {adecco, jcdecaux, magnum, moet_hennessy, stella_artois}, rg=True, n=0/132).
- C2 = 1 : aucun co-post, créateur ou titre (items.csv, collector=press, n=0).
- C3 = 2 : A = 1 sur la seule base du statut de fournisseur (recrutement, mobilier, glaces, champagne, bière) ; B = 0.
- C4 = 1 : rien d'observé.
- C5 = 1 : 0 pub RG (ads_detail.csv, rg=True, n=0 pour ces 5 annonceurs). Adecco : voir « Point de comparaison H3 ».

**ENGIE (référence, non classée)**
- C1 = 2 : 1,01× (posts_comptes.csv, org ∈ {engie, engie_france}, rg=True, auteur=marque, hors LinkedIn, n=24, indicatif). Compte groupe seul : 1,32× (n=16) ; Instagram groupe : 8,82× (n=6).
- C2 = 3 : (i) 1 co-post TikTok @rolandgarros (1,14×) et la série « From Paris, with Clay by ENGIE » sur les comptes de RG, 35 posts du 25/05 au 08/06, sans aucun mot lié à l'énergie (rapports/volet1_dispositif.md ; items.csv, collector=listening, texte contient « with clay ») ; (ii) programme créateurs documenté : 3 posts de créateurs, dont une « collaboration commerciale » et un partenariat rémunéré, plus la collaboration-concours d'@engie_particuliers (94,0×) (volet I ; items.csv, collector=listening, n=3 ; posts_comptes.csv, n=1 ; indicatif) ; (iii) aucun titre de presse sur le partenariat (rapports/volet4_presse.md : 2 titres sur 13 244, sans lien avec RG) ; (iv) aucun article spécialisé, et ENGIE est absent du recensement des collaborations créateurs ([Les Gens d'Internet](https://gensdinternet.fr/2026/06/08/roland-garros-2026-les-collaborations-entre-les-marques-et-les-createurs/amp/)).
- C3 = 3 : A = 1, électricité 100 % renouvelable depuis 2016, recharge des téléphones, maintenance, ruches ([engie.com, modifiée le 21/05/2026](https://www.engie.com/en/partner-french-open)), réelles mais invisibles par nature ; B = 1, 7 posts sur 26 montrent un service au travail (éclairage, recharge des téléphones), dont 3 « simplifier la vie » qui relèvent plutôt du service aux visiteurs (parapluie, crème solaire, batterie) (codage analyste, n=26, indicatif). Sans ces 3 posts : 4/26 (15 %), B = 0, note 2. Compte groupe seul : B = 0 (3/18), note 2.
- C4 = 3 : deux concours à quelques places (2 billets ; 2 × 2 billets) et un quiz « Vrai ou faux » (posts_comptes.csv, org ∈ {engie, engie_france}, rg=True, jeu_concours=True, n=2).
- C5 = 3 : 1 post LinkedIn RG qui décrit les actions, poussé en 2 pubs (50 000 à 100 000 impressions chacune), sans offre ni appel à l'action BtoB (ads_detail.csv, org=engie, platform=linkedin, rg=True, début entre le 01/04 et le 30/06/2026, n=2/122).

### Ce que cela suggère

- **On observe** que les trois premiers ont au moins trois critères à 4 ou 5 ; Lacoste et Infosys en ont deux.
  Aucun n'est excellent partout : BNP Paribas a un lien produit faible (2) ; Infosys sous-performe en social (1).
- **Cela suggère** que le score d'impact dépend moins de la visibilité d'un produit que de la combinaison
  **reprises + participation + usage BtoB**. Les trois premiers ont 4 ou 5 en reprises et en participation.
- **ENGIE** serait 6e ex aequo avec Perrier (2,8). Sa visibilité payante est réelle : 7,0 % des pubs Meta
  d'avril à juin des comptes engie et engie_france parlent de RG (30/428), 15,3 % pour le seul compte groupe engie
  (24/157), contre 13,2 % chez Renault (9/68) et 4,9 % chez BNP Paribas (4/82) (ads_detail.csv, platform=meta,
  début entre le 01/04 et le 30/06/2026, rg=True). Le manque porte sur les **reprises presse et spécialisées**
  (aucune ; les reprises par RG et les créateurs existent mais ne portent pas le rôle énergétique) et sur la
  **preuve montrée** (C3 = 3).

### Point de comparaison H0 (clarté du lien)

| Marque | C3 clarté (1–5) | Posts RG montrant le produit au travail | Commentaires `comprehension_lien` |
|---|---|---|---|
| BNP Paribas | 2 | 0/1 | 0,0 % (0/35) |
| Renault | 3 | 0/2 codables | 0,0 % (0/219) |
| ALL Accor | 4 | 2/4 | 0,4 % (1/277) |
| Lacoste | 4 | 1/4 | 2,8 % (1/36) |
| Infosys | 5 | 2/4 | 50 % (1/2, indicatif) |
| **Médiane top 5** | **4** | — | **0,4 %** |
| **ENGIE** | **3** (2 pour le compte groupe seul) | 7/26 (27 %), dont 3 « simplifier la vie » | **3,4 % (7/206)** |

(données : codage analyste en annexe ; codes.csv × items.csv, collector=owned, role_engagement=comprehension_lien ;
commentaires collectés sur 1 à 18 posts selon la marque, couverture inégale)

**Fragilité de la comparaison (à lire avant toute conclusion).** Les parts reposent sur 1 à 26 posts par marque et
sur un codage à lecteur unique.
- Lacoste est exactement au seuil (1/4 = 25 %). Si la veste créée pour Djokovic est codée « affirme » (créée pour le
  tournoi, non montrée en service), Lacoste passe à 3 et **la médiane du top 5 passe de 4 à 3**, le niveau d'ENGIE.
- ENGIE est aussi près du seuil (26,9 %). Sans les 3 posts « simplifier la vie », ENGIE passe à 2.
- Le codage est asymétrique sur un point : « Spotted: Perrier at Roland Garros » est codé « action », alors que
  « ENGIE alimente le tournoi en électricité 100 % renouvelable » est codé « affirme ».
- L'écart entre ENGIE et la médiane du top 5 va donc de 0 à 2 points selon le codage retenu. Un double codage par
  l'agent `codeur` est nécessaire avant d'en tirer un verdict ferme sur H0.

**On observe.**
- Sur la mesure observable (le produit se voit-il au travail ?), ENGIE est **un point sous la médiane du top 5**.
- Sur la mesure déclarative (le commentaire explicite-t-il le lien ?), ENGIE est au-dessus (3,4 % contre 0,4 %).
  Mais 4 de ses 7 commentaires viennent de LinkedIn (4/9). Sur Instagram, TikTok et Facebook, le taux tombe à
  1,5 % (3/197) (codes.csv × items.csv, org ∈ {engie, engie_france}, platform ≠ linkedin).
- Les posts RG d'ENGIE qui engagent le plus n'expliquent pas le lien : médiane 1,52× pour les posts sans lien
  produit (concours, ambassadrice, night sessions ; n=8), 1,11× pour ceux qui énoncent le rôle (n=10), 1,02× pour
  ceux qui le montrent (n=7) (posts_comptes.csv × codage analyste, hors LinkedIn, indicatif).
- Les preuves listées par ENGIE n'apparaissent dans aucun post RG : ruches depuis 2015 et « green teams » (page
  partenariat, [engie.com](https://www.engie.com/en/partner-french-open)), Dark Mode (page dédiée,
  [engie.com/en/node/568](https://www.engie.com/en/node/568)) ; les bornes de recharge apparaissent dans 3 (posts_comptes.csv, org ∈ {engie, engie_france},
  rg=True, texte contient « ruche|abeille|green team|équipes vertes|dark mode » : 0/27 ; « borne » : 3/27).

**Cela suggère** une confirmation partielle et fragile de H0 : l'écart avec les meilleurs vient moins de ce qu'ENGIE dit
(18 posts RG sur 26 citent son rôle de fournisseur) que de ce qu'ENGIE montre. Le taux de commentaires ne
permet pas, seul, de trancher. Il faudra l'enquête qualitative (volet II, synthèse) pour mesurer la compréhension.

**Écart avec le pré-étiquetage (> 10 points).** `synthese_comptes.csv` indique que 83 % des posts RG Instagram
et 80 % des posts RG TikTok d'ENGIE « expliquent le lien » (part_posts_rg_expliquant_lien, n=6 et n=10, indicatif).
Ce pré-étiquetage compte les mots « énergie », « verte », « 100 % ». La lecture des posts donne 27 % de posts qui
montrent un service au travail et 69 % qui le montrent ou l'énoncent (18/26, indicatif). Le rapport retient la lecture.

### Point de comparaison H3 (BtoB) : ce que les partenaires BtoB font de RG comme preuve

| Partenaire | Ce que RG prouve | Comment | Source |
|---|---|---|---|
| **Infosys** | Son IA fonctionne en direct, à l'échelle d'un Grand Chelem | Produits en service pour les fans et les médias (commentaire IA en français, StatsBot, portail de journalisme assisté par IA) ; « Leadership Summit » de deux jours au stade, sur l'IA « des pilotes à l'impact business » ; contrat prolongé jusqu'en 2031 | produits et prolongation : [communiqué 28/05/2026](https://www.aap.com.au/aapreleases/cision20260528ae70022/) ; sommet : posts_comptes.csv, items instagram:post:3915043136770076006 et 3920008806477738427 |
| **BNP Paribas** | La banque accompagne les entrepreneurs | Rendez-vous récurrents au tournoi : ConnectHers (entrepreneures, jeudi de la 2e semaine), WAI (start-up), soirée « écosystème à impact » ; 3 pubs LinkedIn sur ces rendez-vous, sur 7 pubs RG (189 au total) | ads_detail.csv, org=bnp_paribas, platform=linkedin, rg=True, n=3/7 ; 189 pubs LinkedIn d'avril à juin |
| **Orange** | Son réseau tient la charge d'un événement mondial | Pub LinkedIn qui liste les services rendus à chaque public (5G spectateurs, images des photographes, 5G privée des diffuseurs, contrôle des accès) ; un responsable grands comptes d'Orange Events présente le dispositif | ads_detail.csv, org=orange, platform=linkedin, rg=True, n=2/136 |
| **Adecco** | Sa capacité à recruter vite et sur des métiers variés | En 2025 : 1 300 intérimaires, 92 métiers, exposition « 25 ans, 25 visages, 25 métiers ». **En 2026 : aucune trace** | [rolandgarros.com, 19/05/2025](https://www.rolandgarros.com/fr-fr/photo-gallery/adecco-roland-garros-exposition-25-ans-partenariat-interimaires-celebration?photo=-1) ; posts_comptes.csv, org=adecco, rg=True, n=0/44 ; ads_detail.csv, org=adecco, rg=True, n=0/39 |
| **ENGIE** | Fourniture 100 % renouvelable, sensibilisation | 1 post LinkedIn RG sur les 9 posts de la période (28 collectés, dont 19 postérieurs au 30/06 d'après l'horodatage des identifiants), poussé en 2 pubs ; lien vers la présentation du partenariat ; page partenariat sans appel à l'action BtoB | posts_comptes.csv, org=engie, platform=linkedin, n=28 ; ads_detail.csv, n=2/122 ; [engie.com](https://www.engie.com/en/partner-french-open) |

**Cela suggère** que les partenaires qui convertissent le mieux RG en BtoB ne se contentent pas de dire qu'ils
fournissent : ils **font entrer des clients ou des prospects dans un rendez-vous au tournoi** (Infosys, BNP
Paribas) ou **décrivent le service rendu, public par public** (Orange). ENGIE a la preuve (la fourniture
d'électricité, les solutions photovoltaïques, la maintenance) mais ne l'adresse pas aux entreprises.
C'est cohérent avec H3.

---

## Fiches top 5

### 1. BNP Paribas — « 53 ans de tennis, et tout le monde peut entrer » (4,25)

- **Idée centrale.** La durée comme preuve : partenaire depuis 1973, renouvellement d'au moins cinq ans à partir
  de 2027 annoncé pendant le tournoi. Un rôle visible sur le court (les ramasseurs de balles) et une porte ouverte
  aux jeunes (Team Jeunes Talents, billets à −50 %) ([communiqué, 24/05/2026](https://cdn-group.bnpparibas.com/uploads/file/CP_BNP%20Paribas_Roland_Garros_2026.pdf)).
- **Formats.** Co-post Instagram avec @rolandgarros sur les ramasseurs de balles (13,1×, 18,5 M vues) (posts_comptes.csv,
  item instagram:post:3904688603826860687) ; série « Ball Kids Academy » saison 2 sur We Are Tennis ; 7 pubs LinkedIn
  RG (3 sur les rendez-vous BtoB, 1 sur le renouvellement, 3 contenus tennis) ; pubs Meta d'acquisition (« Offre exclusive Roland-Garros »).
- **Calendrier.** Pubs Meta dès le 3 avril ; renouvellement le 24 mai ; pubs LinkedIn du 26 mai au 8 juin
  (ads_detail.csv, org=bnp_paribas, rg=True, n=11).
- **Influence.** Duo de créateurs dans la série des ramasseurs, « plusieurs millions » de vues
  ([Les Gens d'Internet](https://gensdinternet.fr/2026/06/08/roland-garros-2026-les-collaborations-entre-les-marques-et-les-createurs/amp/)) ;
  1 post de créateur dans le fil (44,1×, n=1).
- **Ads.** Part RG : Meta 4,9 % (4/82), LinkedIn 3,7 % (7/189, dont 3 sur les rendez-vous BtoB), TikTok 0 % (0/78)
  (ads_detail.csv, début entre le 01/04 et le 30/06/2026).
- **Pourquoi ça marche (interprétation).** La longévité fabrique des reprises presse sans effort (4 titres
  indépendants autour du renouvellement). La participation de masse sert aussi l'acquisition de clients (places
  à gagner liées à une offre). Les rendez-vous d'entrepreneurs transforment l'hospitalité en relation d'affaires.
- **Transposable à ENGIE.** Un rendez-vous BtoB fixe, chaque année au même moment du tournoi, avec des clients et
  prospects (collectivités, industriels), poussé sur LinkedIn. Raconter la durée avec un chiffre : partenaire depuis
  2014, électricité renouvelable depuis 2016 (le volume cumulé fourni reste à documenter, absent de nos données).

### 2. Renault — « La voiture qui porte le nom du tournoi » (4,0)

- **Idée centrale.** Le produit devient un objet du tournoi : Renault 5 Roland-Garros, show-car Renault 4
  Roland-Garros présenté au stade et commercialisé à l'automne 2026 ; flotte officielle électrifiée à plus de 87 % ;
  logo sur les filets des cinq principaux courts ([renault.fr](https://www.renault.fr/communications/partenariat-roland-garros.html)).
- **Formats.** Stand au stade, deux vidéos TikTok à 32,6 M et 22,9 M vues ; pubs Meta (jeu-concours, stand,
  série spéciale) ; compétitions eSeries et Junior Series.
- **Calendrier.** Jeu-concours en pubs Meta dès le 14 avril, show-car annoncé le 16 avril, stand du 18 mai au
  7 juin, pics TikTok les 6 et 8 juin ; la R4 Roland-Garros revient au Mondial de l'Auto en octobre (items.csv,
  collector=press, titres Renault, n=10).
- **Influence.** Créateurs et une personnalité de la télévision conduits aux matchs en série spéciale, dont une
  vidéo signalée comme collaboration commerciale ([Les Gens d'Internet](https://gensdinternet.fr/2026/06/08/roland-garros-2026-les-collaborations-entre-les-marques-et-les-createurs/amp/)).
- **Ads.** Part RG : Meta 13,2 % (9/68), LinkedIn 5,1 % (2/39) (ads_detail.csv, 01/04–30/06/2026). TikTok Ads non
  collecté pour Renault.
- **Pourquoi ça marche.** Chaque voiture vendue ou essayée prolonge le partenariat (6 titres de presse auto).
  Le jeu-concours et les eSeries ouvrent la participation. **Limite** : les contenus montrent la voiture exposée,
  rarement en service (C3 = 3).
- **Transposable à ENGIE.** Un objet ou une offre qui porte le nom du tournoi (piste à tester : offre d'électricité
  verte ou pack solaire « Roland-Garros », sous réserve juridique). Une co-activation avec Renault est possible :
  Renault installe une recharge à l'hippodrome de Longchamp pour sa flotte (renault.fr) ; qui fournit cette
  électricité reste à vérifier.

### 3. ALL Accor — « Number One Treatment » (3,6)

- **Idée centrale.** Le tournoi prolongé dans l'expérience hôtelière : premier palace habillé aux couleurs de RG
  (Le Royal Monceau – Raffles), hôtels Pullman et MGallery dans le monde, lounge ALL Accor au stade, suite privée
  ([communiqué, 11/05/2026](https://lite.aol.com/sports/other/story/0022/20260511/1001181085.htm)).
- **Formats.** Concours (loge sur le Chatrier + lounge) à 29,3× et 2 932 commentaires ; vidéo de la soirée
  Tribune Concorde (lits face à l'écran géant) : 1,36 M vues, 3,08× ; co-post RG à 7,88× (posts_comptes.csv,
  org=all_accor, rg=True, n=8, indicatif).
- **Calendrier.** Annonce le 11 mai ; « saison ouverte » le 23 mai ; concours le 26 mai ; soirée Concorde début
  juin ; posts de créateurs du 26 mai au 8 juin.
- **Influence.** 4 posts de créateurs dans le fil, 1,75× en médiane (n=4, indicatif). Exemple : une nuit au palace,
  puis un match contre un joueur professionnel.
- **Ads.** Part RG : Meta 2,0 % (2/100), TikTok 0 % (0/92).
- **Pourquoi ça marche.** Le service (l'hospitalité) est l'expérience offerte : le lien n'a pas besoin d'être
  expliqué. Co-activations entre partenaires : « Lacoste takeover » au bar du Raffles (post de créateur), lounge
  conçu par le studio de Potel et Chabot (communiqué).
- **Transposable à ENGIE.** Une expérience signature où l'énergie **est** l'expérience. La vidéo « night sessions »
  d'ENGIE (8,9× sur Instagram, n=1) en donne le point de départ : une session de nuit « éclairée par ENGIE »,
  à vivre (Tribune Concorde, fan zone), pas seulement à regarder.

### 4. Lacoste — « Le style né du tennis, porté sur le court » (3,25)

- **Idée centrale.** Le produit habille le tournoi : collections co-brandées (dont des pièces teintes avec la terre
  battue de RG), veste créée pour Novak Djokovic, Club Lacoste éphémère, défilés au stade en mars et en octobre
  ([FashionUnited, 20/05/2026](https://fashionunited.com/news/fashion/lacoste-elevating-collaboration-with-roland-garros-for-2026/2026052072461) ;
  items.csv, collector=press, n=8).
- **Formats.** Posts LinkedIn (campagne « Life is a Beautiful Sport » qui finit sur le court Philippe-Chatrier,
  veste de Djokovic) : 0,21 % d'engagement/abonnés en médiane (posts_comptes.csv, org=lacoste, platform=linkedin,
  rg=True, n=4, indicatif) ; club sur un toit du 16e ; créateurs habillés.
- **Calendrier.** Campagne le 27 avril, Club du 21 au 24 mai, veste le 25 mai ; défilés les 8 mars et 4 octobre.
- **Influence.** Créateurs lifestyle et gaming habillés pour assister aux matchs ([Les Gens d'Internet](https://gensdinternet.fr/2026/06/08/roland-garros-2026-les-collaborations-entre-les-marques-et-les-createurs/amp/)).
- **Ads.** 0 pub mentionnant RG dans le texte (Meta 0/82, TikTok 0/85, Google 0/29) ; les visuels ne sont pas lus.
- **Pourquoi ça marche.** Le produit se voit sur le court et se vend en boutique. Le stade sert toute l'année
  (défilés), ce qui étale les reprises presse.
- **Transposable à ENGIE.** Utiliser le stade hors tournoi (énergie du stade toute l'année) et faire d'un objet
  « fait avec RG » une signature : le stand de 4 000 balles recyclées existe déjà (posts_comptes.csv,
  org=engie_france, rg=True, n=2) mais n'est pas relayé par le compte groupe.
- **Réserve.** Notation sur LinkedIn et la presse seulement (Instagram et TikTok collectés après le tournoi).

### 5. Infosys — « Roland-Garros, vitrine de l'IA en entreprise » (3,2)

- **Idée centrale.** Les produits d'Infosys font l'expérience numérique du tournoi, et le tournoi sert de salle de
  démonstration pour les dirigeants clients ([communiqué, 28/05/2026](https://www.aap.com.au/aapreleases/cision20260528ae70022/)).
- **Formats.** Posts Instagram « AI Commentary is live on the Infosys Match Center », robot « Rally » ; « Infosys
  Leadership Summit » de deux jours ; page de marque sur rolandgarros.com.
- **Calendrier.** Annonce et prolongation jusqu'en 2031 le 28 mai ; produits en service pendant le tournoi ;
  sommet relayé les 8 et 15 juin ; le robot continue au Queen's à Londres en juin (posts_comptes.csv, org=infosys).
- **Influence.** Aucun créateur ; un personnage maison (le robot) en tient lieu.
- **Ads.** 0 pub RG (Meta 0/98 ; LinkedIn 0/180, collecté seulement à partir du 10 juin).
- **Pourquoi ça marche.** Le produit **est** le service rendu au tournoi (C3 = 5) et la preuve est réservée aux
  clients (C5 = 5). La faible performance sociale (0,60×, n=4) est le prix d'un contenu écrit pour des décideurs.
- **Transposable à ENGIE.** Un « tableau de bord énergie » du tournoi, en direct (production solaire, part
  renouvelable, recharge), visible des fans et repris dans un sommet clients sur la décarbonation des sites.
  ENGIE a déjà une fonction numérique sur l'appli RG : le « Dark Mode », qui réduirait de 63 % la consommation de
  batterie selon ENGIE ([engie.com](https://www.engie.com/en/node/568)). Aucun post RG 2026 n'en parle (0/27).

**Hors top 5, à retenir : Perrier (2,8).** La marque montre son produit au travail dans 75 % de ses posts (15/20)
et signe 14 posts sur 20 « bulles officielles / official bubbles » (espaces insécables comprises) (posts_comptes.csv, org=perrier, rg=True,
auteur ∈ {marque, co-post RG}, n=20, indicatif). Ses propres posts sous-performent (0,68×, n=18) ; ses co-posts RG
(17,0×, n=2) et ses créateurs (4,44×, n=10) portent la portée.

---

## EDF et TotalEnergies

### Inventaire des partenariats événementiels (1er décembre 2025 – 30 novembre 2026)

**On observe.** Aucun des deux n'a de post RG (posts_comptes.csv, org ∈ {edf, totalenergies}, rg=True, n=0/530).

| Marque | Partenariat / événement | Dates | Source |
|---|---|---|---|
| EDF | Fédération française handisport, renouvellement jusqu'en 2030 | 02/03/2026 | [EDF](https://www.edf.fr/groupe-edf/espaces-dedies/journalistes/tous-les-communiques-de-presse/edf-et-la-federation-francaise-handisport-renouvellent-leur-partenariat-historique-jusqu-en-2030) |
| EDF | Retour de la vasque de Paris 2024 aux Tuileries, « flamme 100 % électrique » co-créée par EDF | 21/06–14/09/2026 | [EDF, 16/06/2026](https://www.edf.fr/groupe-edf/espaces-dedies/journalistes/tous-les-communiques-de-presse/la-vasque-des-jeux-olympiquestm-et-paralympiquestm-de-paris-2024tm-fait-son-grand-retour-au-jardin-des-tuileries-cet-ete) |
| EDF | Alpes 2030 : premier partenaire fondateur et fournisseur officiel d'électricité bas carbone | annonce 02/07/2026 | [EDF, 02/07/2026](https://www.edf.fr/groupe-edf/espaces-dedies/journalistes/tous-les-communiques-de-presse/edf-devient-fournisseur-officiel-d-electricite-bas-carbone-et-partenaire-fondateur-des-jeux-olympiques-et-paralympiques-d-hiver-alpes-2030) |
| EDF | Équipe de France féminine de football (partenariat FFF en cours), campagne « 80 ans » | septembre 2026 | posts_comptes.csv, org=edf, n=4 ; [EDF × FFF](https://www.edf.fr/groupe-edf/espaces-dedies/journalistes/tous-les-communiques-de-presse/edf-renouvelle-son-partenariat-avec-la-federation-francaise-de-football) (accord de 2018) |
| EDF | Programme « Savoir nager », expositions de la Fondation, parcours « Pulse » | avril–novembre 2026 | posts_comptes.csv, org=edf |
| EDF | Alliance avec Disneyland Paris prolongée jusqu'en 2030 | titre de presse | items.csv, collector=press, n=1 (page non ouverte) |
| TotalEnergies | CAN 2025 au Maroc, sponsor-titre (« Coupe d'Afrique des Nations CAF TotalEnergies »), contrat 2025–2028 | 21/12/2025–18/01/2026 | [CAF, 28/01/2025](https://www.cafonline.com/fr/a-propos-de-la-caf/news/totalenergies-et-la-caf-prolongent-et-approfondissent-leur-partenariat-pour-quatre-annees-supplementaires/) |
| TotalEnergies | Tour de France et Tour de France Femmes, partenaire officiel catégorie Énergie 2026–2028 | juillet–août 2026 | [TotalEnergies, 26/06/2025](https://corporate.totalenergies.no/news-overview/totalenergies-becomes-official-partner-tour-de-france-and-specifies-its-cycling) |
| TotalEnergies | Endurance : carburant officiel du championnat du monde (WEC), dont les 24 Heures du Mans ; Team Peugeot TotalEnergies ; ELF | saison 2026 | [TotalEnergies Competition](https://competition.totalenergies.com/en/auto/endurance/wec/excellium-racing-100-new-100-certified-sustainable-fuel) |
| TotalEnergies | VivaTech : centre de surveillance du méthane MethaneLive, start-up « TotalEnergies On » | 18/06/2026 | [Business Wire](https://www.businesswire.com/news/home/20260618645639/en) |
| TotalEnergies | Tournoi national des quartiers et des campagnes (rugby, Marcoussis) | été 2026 | posts_comptes.csv, org=totalenergies, n=2 |
| TotalEnergies | Fin du sponsoring-titre de l'équipe cycliste masculine (Xefi) ; sponsor-titre de l'équipe féminine TotalEnergies-FDJ United dès 2027, cinq ans | 16/11/2026 | [Escape Collective](https://escapecollective.com/totalenergies-becomes-title-sponsor-of-vollerings-fdj-united-suez-squad/) |
| TotalEnergies | Ligue canadienne de hockey (TotalEnergies Canada), salons Rio Oil & Gas et African Energy Week | déc. 2025 ; sept.–oct. 2026 | posts_comptes.csv, org=totalenergies |

### Grille des principaux partenariats

Surperformance : médiane des posts liés à l'événement (filtre par mots-clés dans le texte, récapitulatifs
mensuels exclus) (posts_comptes.csv ; tous les n < 30, indicatif).

| Partenariat | Rôle revendiqué | Preuve montrée | Canaux | Cible | Résultat observable |
|---|---|---|---|---|---|
| **EDF · Vasque Paris 2024** | Co-créateur d'une « flamme 100 % électrique, sans combustible » | La flamme elle-même, chaque soir : le produit fonctionne sous les yeux du public | TikTok, Instagram (créateur), LinkedIn, pub Meta (meta:ad:26659127443766421) | Grand public, Parisiens, touristes | TikTok 17,07× et 0,21× (médiane 8,6×, n=2) ; quiz Instagram d'un créateur 4,98× (n=1) ; 2,5 M visiteurs en 2025 selon EDF |
| **EDF · Alpes 2030** | « Premier partenaire fondateur et fournisseur officiel d'électricité bas carbone » | Une promesse (électricité, mobilité électrique en station, performance des sites) ; filiales nommées : IZIVIA, EDF business services, Hydrostadium | Instagram (marque + 2 co-posts Alpes 2030), TikTok, LinkedIn, pub Meta (meta:ad:1494460615494510) | Territoires, collectivités, habitants | Instagram marque 3,94× (n=1) ; co-posts 1,19× et 1,02× (n=2) ; TikTok 0,45× (n=1) |
| **EDF · Équipe de France féminine** | Partenaire ; « avancer comme une équipe » | Une analogie (préparation, sécurité sur chantier), pas de produit | Instagram, TikTok, LinkedIn, pub LinkedIn (linkedin:ad:1626212596) | Grand public, salariés | 0,52× Instagram, 0,47× TikTok (n=1 chacun) |
| **TotalEnergies · Tour de France** | Partenaire officiel catégorie Énergie | Le réseau de stations devenu fan zones et villages d'animation, quiz en station, villages « Génération Vélo » pour les 6–12 ans | Instagram (9), TikTok (9), LinkedIn, 4 pubs LinkedIn | Familles, automobilistes, clients des stations | Instagram 1,58× (n=9) ; TikTok 0,89× à 0,94× selon le filtre de mots-clés (n=9) ; quiz en station 10,28× (Instagram, n=1) |
| **TotalEnergies · Endurance** | Carburant officiel du WEC ; carburant à base 100 % bio-circulaire, −65 % de gaz à effet de serre revendiqués | Le carburant dans les voitures de course ; immersion d'un créateur dans le Team Peugeot TotalEnergies à Monza | Instagram, TikTok, YouTube, 3 vidéos de créateur | Passionnés d'automobile | Marque : Instagram 1,17× (n=4), TikTok 0,49× (n=3) ; créateurs : Instagram 7,14× et 7,78× (n=2), TikTok 1,62× à 2,42× (n=3) |
| **TotalEnergies · CAN 2025** | Sponsor-titre de 12 compétitions de la CAF | Le nom ; aucun dispositif fan documenté par la CAF | Non couvert par nos collectes sociales (Instagram et TikTok à partir de fin juin 2026) | Afrique | Campagne d'ONG la veille du coup d'envoi ; Greenpeace Afrique parle d'« une gifle pour les Africains » ([RFI / AllAfrica, 20/12/2025](https://fr.allafrica.com/stories/202512210003.html)) |

(données : posts_comptes.csv, org ∈ {edf, totalenergies} ; ads_detail.csv, org ∈ {edf, totalenergies}, début entre
le 01/12/2025 et le 30/11/2026)

### Ce que cela suggère

- **On observe** que le meilleur post événementiel d'EDF est celui où son produit fonctionne à vue (la flamme :
  17,07× ; le second TikTok sur la flamme fait 0,21× ; médiane 8,6×, n=2, indicatif). Les contenus qui reposent sur une analogie (football féminin) restent sous la médiane
  (0,5×, n=2).
- **On observe** que TotalEnergies active d'abord **son propre réseau** (stations) : le partenaire se vit en faisant
  le plein. Ses meilleures performances sur l'endurance viennent des créateurs, pas du compte de marque.
- **Cela suggère** deux modèles transposables : faire voir l'énergie à l'œuvre (EDF) ; faire de ses propres
  installations le lieu de l'événement (TotalEnergies). Et un risque : un partenariat jugé incohérent avec
  l'activité attire une contre-campagne (CAN 2025).

---

## Comparatif ENGIE / EDF / TotalEnergies

| Dimension | ENGIE · Roland-Garros 2026 | EDF (vasque, Alpes 2030, football féminin) | TotalEnergies (Tour de France, endurance, CAN) |
|---|---|---|---|
| Rôle revendiqué | « Partenaire officiel et fournisseur d'électricité verte » : titre exact dans 9 posts RG sur 26 ; rôle de fournisseur cité dans 18/26 | Fonction dans le titre du contrat : « fournisseur officiel d'électricité bas carbone » ; « flamme conçue par EDF » | « Partenaire officiel catégorie Énergie » ; « carburant officiel » du WEC ; sponsor-titre de la CAN |
| Preuve montrée | Un service au travail dans 7 posts sur 26 (éclairage, recharge, services aux visiteurs), 0 post sur les ruches, les « green teams » ou le Dark Mode | Le produit fonctionne à vue (flamme) ; Alpes 2030 reste une promesse | Ses stations en fan zones ; le carburant en course |
| Performance relative | Posts RG de la marque 1,01× (n=24) ; Instagram groupe 8,82× (n=6) | Flamme : médiane 8,6× (17,07× et 0,21×, n=2) ; Alpes 2030 3,94× (n=1) ; football féminin 0,5× (n=2) | Tour de France 1,58× Instagram / 0,89–0,94× TikTok selon le filtre (n=9 chacun) ; créateurs endurance jusqu'à 7,78× |
| Poids du payant | 7,0 % des pubs Meta d'avril–juin citent RG (30/428, engie + engie_france) ; 15,3 % pour le seul compte groupe engie (24/157) | 2 pubs Meta événementielles sur 90 en 12 mois (2,2 %) | 4 pubs LinkedIn Tour de France sur 172 (2,3 %, fenêtre à partir du 04/06) ; 0 pub Meta événementielle trouvée |
| Cible principale | Grand public (Instagram, TikTok, Facebook) ; 1 post LinkedIn | Territoires et collectivités (Alpes 2030), grand public (vasque) | Familles et automobilistes (stations), passionnés d'automobile |
| Usage BtoB | Preuve décrite sur LinkedIn, sans offre ni appel à l'action | Filiales BtoB nommées (Alpes 2030) ; webinaires « l'équipe de France de l'électrification » pour les acteurs du bâtiment (linkedin:ad:1507776893) | VivaTech (MethaneLive, start-up) ; lubrifiants aux 24 Heures Camions avec des équipes partenaires (linkedin:ad:1568241834) |
| Reprises et risques | 0 titre de presse sur le partenariat (volet IV) ; 1 co-post RG ; série RG « From Paris, with Clay by ENGIE » (35 posts, sans mot lié à l'énergie) et 3 posts de créateurs (volet I) | Annonce Alpes 2030 relayée par 2 co-posts du comité ; aucune controverse liée à ces partenariats dans nos sources | Contre-campagne d'ONG (CAN) ; recentrage sur le cyclisme féminin |

(données : posts_comptes.csv, ads_detail.csv, codage analyste ; sources web dans les tableaux précédents)

**Cela suggère.**
- Les trois énergéticiens ont le **même rôle** (fournir l'énergie d'un événement). EDF et TotalEnergies montrent
  davantage leur énergie au travail ; ENGIE l'énonce.
- ENGIE est celui des trois qui pousse le plus son partenariat en publicité : 7,0 % de ses pubs Meta d'avril à juin
  (15,3 % pour le compte groupe), contre 2,2 % pour EDF et 2,3 % pour TotalEnergies (fenêtres et plateformes
  différentes, voir le tableau). Ses reprises (série RG, créateurs) ne portent pas le rôle énergétique et ne
  passent pas en presse.
- Aucun des trois n'a encore fait d'un partenariat sportif un programme BtoB comparable à ceux d'Infosys ou de
  BNP Paribas.

**Pour 2027.**
- Signer chaque prise de parole avec un rôle fonctionnel constant et une preuve. Modèles : « bulles officielles »
  (Perrier, 14/20), « fournisseur officiel d'électricité bas carbone » (EDF).
- Créer un moment où l'électricité ENGIE se voit fonctionner (l'allumage des night sessions, la recharge en
  direct), sur le modèle de la flamme d'EDF.
- Mettre en scène les installations d'ENGIE au tournoi (bornes, solaire, ruches) comme TotalEnergies met en
  scène ses stations.

---

## Bonnes pratiques

### 1. Montrer l'énergie invisible au travail, service par service et public par public

- **Exemple.** Pub LinkedIn d'Orange : « couverture 5G renforcée pour les spectateurs », images transmises « quasi
  instantanément » aux photographes, « réseau 5G privé dédié aux médias », « supervision en temps réel des accès »
  (ads_detail.csv, linkedin:ad:1424713066). La flamme « 100 % électrique » d'EDF : 17,07× et 0,21× sur TikTok (médiane 8,6×, n=2, indicatif).
- **Chez ENGIE.** Le meilleur post qui montre le service est le « Day in the Life » Instagram : éclairage des
  matchs du soir, bornes de recharge, 8,75× (posts_comptes.csv, item instagram:post:3907767214534980859).
- **Test 2027.** Une série « ce que fait l'électricité ENGIE à RG » : un service par épisode, une cible par épisode
  (spectateurs, joueurs, médias, organisateurs).

### 2. Faire du tournoi une salle de démonstration BtoB avec un rendez-vous récurrent

- **Exemple.** Infosys Leadership Summit au stade, IA « des pilotes à l'impact business » (posts_comptes.csv,
  items instagram:post:3915043136770076006 et 3920008806477738427, n=2). BNP Paribas : ConnectHers chaque jeudi de
  la 2e semaine, WAI, soirée impact : 3 pubs LinkedIn sur ces rendez-vous, sur 7 pubs RG (189 au total)
  (ads_detail.csv, org=bnp_paribas, platform=linkedin, rg=True, n=3/7).
- **Chez ENGIE.** Aucun rendez-vous BtoB documenté ; 2 pubs LinkedIn RG sur 122, sans offre.
- **Test 2027.** Un rendez-vous « décarbonation des grands sites » au tournoi pour collectivités et industriels,
  avec appel à l'action et suivi des contacts.

### 3. Faire porter la preuve par le compte officiel du tournoi et par des créateurs

- **Exemple.** Perrier : co-posts RG à 17,0× et créateurs à 4,44×, contre 0,68× pour ses propres posts
  (posts_comptes.csv, org=perrier, rg=True, n=2, 10 et 18). ALL Accor : co-post RG à 7,88× (n=1). BNP Paribas :
  co-post RG à 13,1× (n=1).
- **Chez ENGIE.** 1 co-post RG (1,14×) et un concours en collaboration avec une influenceuse (94,0×)
  (posts_comptes.csv, n=1 et n=1). Hors comptes ENGIE, la série RG « From Paris, with Clay by ENGIE » (35 posts)
  ne contient aucun mot lié à l'énergie, et 1 contenu d'influence sur 4 explique le rôle d'ENGIE
  (rapports/volet1_dispositif.md, indicatif).
- **Test 2027.** Un calendrier de co-posts avec @rolandgarros et un programme créateurs centré sur la preuve
  (pas sur le concours).

### 4. Ouvrir une participation de masse, au-delà du tirage au sort de deux places

- **Exemple.** BNP Paribas : plus de 1 000 places à gagner et 40 000 billets jeunes à −50 % ; Renault : eSeries
  (plus de 500 000 participants en 2025) ; Emirates : jeu dans l'appli RG ; Wilson : chasse aux balles dans Paris
  (sources : justifications C4).
- **Chez ENGIE.** Les concours génèrent 55,8 % des commentaires codés (115/206) et 49,8 % de l'engagement RG
  Instagram du compte groupe (synthese_comptes.csv, org=engie, platform=instagram, part_engagement_rg_venant_jeux),
  pour 2 à 4 places et sans lien avec l'énergie (volet I pour le détail).
- **Test 2027.** Une mécanique où participer oblige à toucher la preuve : quiz « Vrai ou faux énergie » doté et à
  grande échelle, défi Dark Mode dans l'appli RG.

### 5. Donner au produit le nom du tournoi

- **Exemple.** Renault 5 et Renault 4 Roland-Garros : 6 titres de presse auto indépendants (items.csv,
  collector=press, n=6) ; canette Perrier en édition limitée (co-post RG, 10,1×) ; pièces Lacoste teintes avec la
  terre battue.
- **Chez ENGIE.** Pas d'objet ni d'offre co-brandés ; le stand en 4 000 balles recyclées est l'amorce la plus
  proche (posts_comptes.csv, org=engie_france, rg=True, n=2).
- **Test 2027.** Étudier une offre ou un objet « Roland-Garros » (offre verte, kit solaire, borne) ; vérifier les
  droits accordés par le contrat.

### 6. Prolonger le tournoi dans la ville et coopérer avec les autres partenaires

- **Exemple.** ALL Accor : palace habillé aux couleurs de RG, soirée Tribune Concorde, lounge conçu par le studio
  de Potel et Chabot, « Lacoste takeover » au bar du Raffles ([communiqué](https://lite.aol.com/sports/other/story/0022/20260511/1001181085.htm) ;
  posts_comptes.csv, org=all_accor). Haier : camping-car à la Concorde.
- **Chez ENGIE.** Présence concentrée sur le stade (stand, bornes).
- **Test 2027.** Une co-activation avec un partenaire dont le produit consomme de l'électricité (Renault et sa
  flotte électrique, Haier et son électroménager).

### 7. Raconter la durée par un récit et des chiffres

- **Exemple.** BNP Paribas, « 53 ans d'histoire » et renouvellement annoncé pendant le tournoi (4 titres
  indépendants) ; Perrier, « 48 ans » (SportsMarketing : « pourquoi la marque est indélogeable »).
- **Chez ENGIE.** « Depuis plus de 10 ans » ou « depuis 2016 » apparaissent dans les posts, sans chiffre cumulé ni
  rendez-vous anniversaire.
- **Test 2027.** Un bilan chiffré de la fourniture renouvelable depuis 2016 (à documenter par ENGIE), publié pendant
  le tournoi et proposé à la presse.

---

## Sources

### Données (toutes dans `data/analysis/`)

- `posts_comptes.csv` : 1 382 posts, dont 63 posts RG de partenaires, 27 d'ENGIE (engie + engie_france), 530
  posts d'EDF et TotalEnergies.
- `synthese_comptes.csv` : agrégats par compte et plateforme.
- `ads_detail.csv` (6 412 pubs) et `ads_resume.csv`.
- `codes.csv` joint à `items.csv` : 1 235 commentaires codés sous les posts des comptes suivis (collector=owned).
- `accord_codage.csv` : accord `role_engagement` de 92 % (moyenne pondérée des 5 lots, n=102 doubles codages).
- `items.csv`, collector=press : 13 248 titres après dédoublonnage titre exact + média ; collector=pages : 2 pages, sans
  contenu utile (index des communiqués ENGIE et EDF).
- `rapports/volet4_presse.md` : contexte presse (sponsoring des énergéticiens, ENGIE absent de la presse RG).
- Codage analyste « produit en action » : annexe ci-dessous.

### Pages web ouvertes

| Page | Date de la page | Utilisée pour |
|---|---|---|
| [rolandgarros.com — partenaires](https://www.rolandgarros.com/en-us/partners) | copie du 28/11/2026 | Liste officielle |
| [rolandgarros.com — licenciés officiels](https://www.rolandgarros.com/en-us/page/official-licensees) | 2026 | Lien vers la page partenaires, mention « Dark Mode by ENGIE » |
| [rolandgarros.com — Adecco, 25 ans](https://www.rolandgarros.com/fr-fr/photo-gallery/adecco-roland-garros-exposition-25-ans-partenariat-interimaires-celebration?photo=-1) | 19/05/2025 | Adecco |
| [rolandgarros.com — Infosys Slam Leaderboard](https://www.rolandgarros.com/en-us/slam-leaderboard-infosys) | 2026 | Infosys C2 |
| [rolandgarros.com — Wilson balle officielle](https://www.rolandgarros.com/en-us/article/wilson-sporting-goods-official-partner-of-roland-garros) | 12/11/2019 | Wilson |
| [Sportcal — Schweppes](https://www.sportcal.com/news/roland-garros-adds-schweppes-to-supplier-portfolio/) | 28/01/2026 | Liste 2026, Schweppes |
| [Sportcal — Renault jusqu'en 2031](https://www.sportcal.com/news/renault-agrees-early-roland-garros-extension-through-2031/) | 11/06/2025 | Renault |
| [BNP Paribas — communiqué RG 2026](https://cdn-group.bnpparibas.com/uploads/file/CP_BNP%20Paribas_Roland_Garros_2026.pdf) | 24/05/2026 | BNP Paribas |
| [Infosys — communiqué (AAP)](https://www.aap.com.au/aapreleases/cision20260528ae70022/) | 28/05/2026 | Infosys |
| [Haier — communiqué](https://www.haier.com/global/press-events/news/20260604_291619.shtml) | 04/06/2026 | Haier |
| [Haier — Clay Court Open (AAP)](https://www.aap.com.au/aapreleases/cision20260604ae76125/) | 04/06/2026 | Haier C4 |
| [ALL Accor — communiqué (AOL)](https://lite.aol.com/sports/other/story/0022/20260511/1001181085.htm) | 11/05/2026 | ALL Accor |
| [Luxus Plus — Accor](https://luxus-plus.com/roland-garros-2026-comment-accor-transforme-le-tournoi-en-experience-immersive/) | 12/05/2026 | ALL Accor |
| [Les Gens d'Internet — marques et créateurs à RG 2026](https://gensdinternet.fr/2026/06/08/roland-garros-2026-les-collaborations-entre-les-marques-et-les-createurs/amp/) | 08/06/2026 | Influence (BNP Paribas, Perrier, Schweppes, Lacoste, Renault) |
| [Ogilvy — Perrier × Roland-Garros](https://www.ogilvy.com/fr/work/perrier-x-roland-garros) | 2026 | Perrier |
| [renault.fr — partenariat](https://www.renault.fr/communications/partenariat-roland-garros.html) | en ligne au 08/12/2026 | Renault |
| [La Réclame — Renault](https://lareclame.fr/publicis-conseil-renault-roland-garros-315695) | non datée (édition 2025) | Renault, chiffres 2025 |
| [Renault Group — édition 2024](https://media.renault.com/?p=493590) | 25/04/2024 | Contexte flotte (non repris dans les notes) |
| [FashionUnited — Lacoste](https://fashionunited.com/news/fashion/lacoste-elevating-collaboration-with-roland-garros-for-2026/2026052072461) | 20/05/2026 | Lacoste |
| [Rolex — communiqué RG 2026](https://newsroom.rolex.com/world-of-rolex/rolex-and-sports/rolex-and-tennis/roland-garros/roland-garros-2026/preview-press-release) | 19/05/2026 | Rolex |
| [Emirates — RG 2026](https://www.emirates.com/media-centre/roland-garros-2026-emirates-is-back-on-the-iconic-clay-courts-bringing-world-class-experiences-to-tennis-fans/) | 22/05/2026 | Emirates |
| [Priceless — Roland-Garros](https://www.priceless.com/sports/product/228170/the-backstage-of-roland-garros) | 2026 | Mastercard |
| [Omdia — Orange à RG 2026](https://omdia.tech.informa.com/om146600/oranges-rolandgarros-2026-5g-deployment-a-blueprint-for-event-connectivity-monetization) | résumé seul | Orange C2 |
| [Orange Espagne — communiqué TV](https://www.orange.es/static/pdf/20260511_Orange_Roland_Garros_2026.pdf) | 11/05/2026 | Non utilisée (diffusion TV en Espagne, hors partenariat) |
| [Amer Sports — Wilson](https://www.amersports.com/newsroom/wilson-celebrates-roland-garros-partnership-extension-with-innovative-product-and-community-experiences/) | 02/05/2024 | Wilson |
| [engie.com — partenariat Roland-Garros](https://www.engie.com/en/partner-french-open) | modifiée le 21/05/2026 | ENGIE |
| [engie.com — Dark Mode](https://www.engie.com/en/node/568) | non datée | ENGIE |
| [EDF — Alpes 2030](https://www.edf.fr/groupe-edf/espaces-dedies/journalistes/tous-les-communiques-de-presse/edf-devient-fournisseur-officiel-d-electricite-bas-carbone-et-partenaire-fondateur-des-jeux-olympiques-et-paralympiques-d-hiver-alpes-2030) | 02/07/2026 | EDF |
| [EDF — vasque](https://www.edf.fr/groupe-edf/espaces-dedies/journalistes/tous-les-communiques-de-presse/la-vasque-des-jeux-olympiquestm-et-paralympiquestm-de-paris-2024tm-fait-son-grand-retour-au-jardin-des-tuileries-cet-ete) | 16/06/2026 | EDF |
| [EDF — handisport](https://www.edf.fr/groupe-edf/espaces-dedies/journalistes/tous-les-communiques-de-presse/edf-et-la-federation-francaise-handisport-renouvellent-leur-partenariat-historique-jusqu-en-2030) | 02/03/2026 | EDF |
| [EDF — FFF](https://www.edf.fr/groupe-edf/espaces-dedies/journalistes/tous-les-communiques-de-presse/edf-renouvelle-son-partenariat-avec-la-federation-francaise-de-football) | 20/04/2018 | EDF (contexte) |
| [TotalEnergies — Tour de France](https://corporate.totalenergies.no/news-overview/totalenergies-becomes-official-partner-tour-de-france-and-specifies-its-cycling) | 26/06/2025 | TotalEnergies |
| [TotalEnergies France — actualités](https://services.totalenergies.fr/actualites/tour-de-france-2026) | 16/11/2026 | Aucune information sur le Tour ; mention de l'équipe féminine |
| [TotalEnergies Competition — carburant WEC](https://competition.totalenergies.com/en/auto/endurance/wec/excellium-racing-100-new-100-certified-sustainable-fuel) | saison 2026 | TotalEnergies |
| [Business Wire — VivaTech / MethaneLive](https://www.businesswire.com/news/home/20260618645639/en) | 18/06/2026 | TotalEnergies |
| [Escape Collective — TotalEnergies-FDJ United](https://escapecollective.com/totalenergies-becomes-title-sponsor-of-vollerings-fdj-united-suez-squad/) | 16/11/2026 | TotalEnergies |
| [CAF — prolongation TotalEnergies](https://www.cafonline.com/fr/a-propos-de-la-caf/news/totalenergies-et-la-caf-prolongent-et-approfondissent-leur-partenariat-pour-quatre-annees-supplementaires/) | 28/01/2025 | TotalEnergies |
| [RFI / AllAfrica — ONG et CAN 2025](https://fr.allafrica.com/stories/202512210003.html) | 20/12/2025 | TotalEnergies, risque |

### Pages non accessibles (non utilisées)

sports-khabri.com (liste des sponsors 2026, autorisation non obtenue) ; infosys.com/roland-garros.html
(autorisation non obtenue) ; all.accor.com (erreur du site) ; totalenergies.com/fr/node/28866 (erreur du site) ;
lsa-conso.fr, articles Schweppes et Haier (accès refusé aux robots) ; wilson.com, blog collection 2026 (erreur du site).

---

## Limites

- **Couverture sociale inégale.** La pagination n'atteint pas le tournoi pour Lacoste (Instagram, TikTok), Renault
  (Instagram), Magnum, Mastercard, Stella Artois, ISDIN et Lavazza (Instagram). BNP Paribas publie ses contenus
  tennis sur We Are Tennis, non collecté. TotalEnergies n'est collecté qu'à partir de fin juin 2026 sur Instagram
  et TikTok : la CAN et les 24 Heures du Mans manquent côté social. Les notes C1 et C3 de ces marques sont donc
  prudentes (n.d. ou B = 0).
- **LinkedIn.** Pas de ligne de base hors RG, donc pas de surperformance ; dates à un mois près pour les pages
  entreprise.
- **Petits effectifs.** Toutes les surperformances de partenaires reposent sur moins de 30 posts (indicatif).
  Renault (n=2) peut refléter une amplification payante TikTok non observable.
- **Commentaires.** Collectés pour les 10 posts RG les plus engageants par partenaire : de 2 commentaires (Infosys)
  à 310 (Perrier). Aucun commentaire pour EDF et TotalEnergies (pas de post RG). Le code `comprehension_lien` est
  rare partout ; il ne mesure pas la compréhension silencieuse.
- **Codage « produit en action ».** Lecture unique de l'analyste, sur le texte seul (les visuels ne sont pas lus) ;
  2 vidéos TikTok de Renault non codables. Les notes C3 sont sensibles à un seul post près (Lacoste, ENGIE) : la
  médiane du top 5 vaut 3 ou 4, la note d'ENGIE 2 ou 3, selon le codage. Liste en annexe ; un double codage par
  l'agent `codeur` est nécessaire avant tout verdict ferme ; d'ici là, la comparaison H0 est provisoire.
- **Écarts avec le pré-étiquetage.**
  (a) `lien_energie` : 80–83 % des posts RG ENGIE « expliquent le lien » selon synthese_comptes.csv (indicatif),
  contre 27 % qui montrent un service au travail à la lecture.
  (b) `rg` dans les pubs : les 3 pubs Rolex étiquetées RG parlent du Masters de Monte-Carlo (mot-clé « terre
  battue ») (ads_detail.csv, org=rolex, rg=True, n=3).
  (c) `btob` dans les pubs RG : les 9 pubs étiquetées BtoB sont des concours ou offres grand public (BNP 4, ENGIE 4,
  Renault 1) ; les vraies pubs BtoB (BNP ConnectHers et WAI, Orange) ne sont pas étiquetées (ads_detail.csv,
  rg=True, btob=True, n=9).
  (d) `jeu_concours` : mots-clés français seulement ; le concours en anglais d'ALL Accor n'est pas détecté.
- **Bibliothèques publicitaires.** Plafonnées par la pagination (Meta 100, LinkedIn 192, Google 320 pubs) ; fenêtres
  différentes selon les marques (LinkedIn Infosys à partir du 10/06, BNP Paribas à partir du 21/05, TotalEnergies
  à partir du 04/06). La mention RG est cherchée dans le texte, pas dans les visuels. Les parts sont comparables,
  pas les volumes. Pas de collecte TikTok Ads pour Renault, Rolex, Perrier ni Infosys.
- **Presse.** Corpus Google News (titres seuls, plafonné vers 100 articles par requête et par mois) : les comptes de
  titres sont des minima.
- **Sources web.** Plusieurs sources sont des communiqués de marque (déclaratifs). Deux faits structurels viennent de
  2025 (eSeries Renault, Adecco) et sont signalés. La liste officielle provient d'une copie de page du 28/11/2026,
  recoupée avec Sportcal (janvier 2026) et les communiqués 2026.
- **Barèmes.** Seuils fixés par l'analyste ; poids égaux ; sensibilité testée (n.d. = 3) sans changement du top 5.
  Avec C2 = 3 (retenu), le score d'ENGIE vaut 2,8 ou 2,6 selon C3 (3 ou 2) ; avec C2 = 2, 2,6 ou 2,4. La note C2 = 3 s'appuie sur les
  créateurs et la série RG documentés au volet I, critère appliqué de la même façon qu'à Renault, Lacoste et
  Schweppes.

---

## Annexe — codage analyste « produit ou service montré au travail »

Règle : **action** = le produit ou service est montré ou décrit en train de servir au tournoi ; **affirme** = le rôle
est énoncé sans être montré ; **aucun** = pas de lien produit. Posts RG publiés par la marque ou en co-post avec
@rolandgarros (posts_comptes.csv × items.csv, n=74, dont 72 codables).

| Marque | action | affirme | aucun | Posts codés « action » (item_id) |
|---|---|---|---|---|
| ENGIE (groupe + France) | 7 (dont 3 « simplifier la vie » : tiktok:post:7647928074536766753, facebook:post:1429846152513580, instagram:post:3912880263779489015) | 11 | 8 | instagram:post:3907767214534980859 ; tiktok:post:7645231768643079456 ; tiktok:post:7647928074536766753 ; facebook:post:1427935356037993 ; facebook:post:1429846152513580 ; instagram:post:3911436634196238429 ; instagram:post:3912880263779489015 |
| Perrier | 15 | 2 | 3 | instagram:post: 3896667941456992195, 3897455837159929336, 3899806629166590805, 3901881810118787681, 3904076704339754925, 3905694124030885424, 3909055438065394506, 3909967431009871589, 3910770095710560755, 3911353255978945354, 3912004185393063377, 3912663111958472220, 3913640202441315689, 3914077956586920380, 3917774873286490980 |
| ALL Accor | 2 | 1 | 1 | instagram:post:3911323017183942443 ; instagram:post:3912219753994856587 |
| Infosys | 2 | 0 | 2 | instagram:post:3914428798162799063 ; instagram:post:3914400461084207630 |
| Lacoste | 1 | 1 | 2 | linkedin:post:7464676656113442816 |
| ISDIN | 1 | 0 | 0 | linkedin:post:7470407164113690624 |
| Renault | 0 | 1 | 1 | — (2 TikTok non codables : légende trop courte) |
| BNP Paribas, Haier, Lavazza | 0 | 1 / 1 / 1 | 0 / 0 / 1 | — |
| Rolex | 0 | 0 | 3 | — |
| Wilson | 0 | 0 | 4 | — |

---

## Réponse courte

- **Top 5 des partenaires RG 2026** : BNP Paribas (4,25/5), Renault (4,0), ALL Accor (3,6), Lacoste (3,25),
  Infosys (3,2). Perrier est 6e (2,8). ENGIE, sur la même grille : 2,8, 6e ex aequo avec Perrier.
- **Clarté du lien (H0)** : médiane du top 5 = **4/5** ; ENGIE = **3/5** (2/5 pour le seul compte groupe). ENGIE
  montre un service au travail (éclairage, recharge, services aux visiteurs) dans 27 % de ses posts RG (7/26),
  Perrier son produit dans 75 % (15/20), indicatif. **Comparaison fragile** : recoder un seul post Lacoste ramène
  la médiane à 3, le niveau d'ENGIE ; un double codage est nécessaire. Les commentaires qui explicitent le lien
  sont rares partout (ENGIE 3,4 %, 7/206 ; médiane du top 5 0,4 %).
- **Trois bonnes pratiques les plus transposables** :
  1. montrer l'énergie invisible au travail, service par service et public par public (pub LinkedIn d'Orange,
     flamme d'EDF) ;
  2. faire du tournoi une salle de démonstration BtoB avec un rendez-vous récurrent poussé sur LinkedIn
     (Infosys Leadership Summit ; ConnectHers, WAI et soirée impact de BNP Paribas, 3 pubs LinkedIn sur 7 pubs RG) ;
  3. faire porter la preuve par des co-posts @rolandgarros et des créateurs (Perrier : 17,0× et 4,44× contre
     0,68× pour ses propres posts).
