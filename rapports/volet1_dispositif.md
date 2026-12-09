# Volet I — Dispositif social media ENGIE × Roland-Garros 2026

_Données arrêtées au 2026-12-08 · période du dispositif : 1er avril – 30 juin 2026 · tournoi : 18 mai – 7 juin 2026 · sources : voir chaque chiffre_

_Version des données : commit `d5ac852` du dépôt (8 décembre 2026). Les chiffres de ce rapport sont ceux de cette version ; les tables recalculées depuis (pré-étiquetage par mots entiers et pseudonymisation renforcée, 9 décembre 2026) peuvent différer sur le pré-étiquetage._

**Périmètre.** ENGIE recouvre deux organisations dans les données : `engie` (Instagram @engie, TikTok
@engieofficiel, YouTube, LinkedIn, page Meta) et `engie_france` (Instagram @engie_particuliers, Facebook
ENGIE France). Le fichier compte 215 posts. 196 sont de la période : 190 posts datés et 6 posts LinkedIn sans
date que l'horodatage de leur identifiant place entre le 28 mai et le 26 juin. Les 19 autres posts LinkedIn sont
postérieurs au 30 juin (estimation par l'identifiant LinkedIn). Tous les calculs portent sur les 190 posts datés
(données : data/analysis/posts_comptes.csv, org ∈ {engie, engie_france}, n=215 lignes, 190 datés).

**Corpus RG relu.** Le pré-étiquetage `rg` retient 27 posts. La relecture des 215 textes du fichier en ajoute un :
le jeu-concours TikTok du 21 mai (`tiktok:post:7642347622337891616`), où la pseudonymisation a transformé
« @Roland-Garros » en « @u_7c038a79255b-Garros », ce qui a masqué le mot-clé. Le corpus RG du rapport
compte donc **28 posts** (dits « RG relus » ci-dessous), tous relus et codés à la main (grille en annexe).
Ont aussi été relus : 32 publicités RG, 17 posts advocacy, 41 posts d'écoute citant ENGIE et Roland-Garros,
238 commentaires.

## En bref

1. **Un dispositif court, grand public et porté par les jeux.** 25 des 28 posts RG sortent pendant le tournoi. 27 sur 28 sont publiés hors LinkedIn. Les 3 posts jeu-concours ou influence (10,7 %) font 64,8 % de l'engagement RG (50 468 sur 77 913) (données : data/analysis/posts_comptes.csv, RG relus, n=28).
2. **Le rôle énergétique est souvent cité, rarement expliqué.** 11 posts RG sur 28 (39,3 %) disent ce qu'ENGIE fait pour le tournoi, dont 3 seulement (10,7 %) au-delà de « électricité 100 % renouvelable ». Selon le codage des cas limites, le taux va de 32,1 % à 50,0 % (9 à 14). Le pré-étiquetage annonçait 88,9 % (24 sur 27) (données : idem, relecture manuelle).
3. **Les commentaires ne montrent presque aucune compréhension du lien.** 3,4 % des commentaires codés sont `comprehension_lien` (7 sur 206), contre 55,8 % `participation_jeu` (115 sur 206). Les « électricité 100 % verte » du quiz sont des réponses dictées par le jeu (données : data/analysis/codes.csv × items.csv, n=206).
4. **Aucune preuve BtoB.** Un seul contenu RG sur 65 relus (1,5 %) s'adresse aux entreprises avec un appel à l'action : un post de la page LinkedIn ENGIE Entreprises et Collectivités. Aucune des 166 publicités BtoB repérées ne cite RG (données : data/analysis/ads_detail.csv, data/analysis/posts_comptes.csv, data/processed/items_advocacy.jsonl ; n=65 contenus RG, n=166 publicités BtoB).
5. **Le contenu RG le plus vu qui nomme ENGIE ne parle pas d'énergie.** La série « From Paris, with Clay by ENGIE », diffusée sur les comptes de Roland-Garros, compte 35 posts trouvés. Les posts Instagram et TikTok totalisent 178 129 interactions. Aucun ne parle d'énergie (données : data/analysis/items.csv, collector=listening, n=35).

## Ils ont fait quoi

### Inventaire (constat)

**Posts RG par compte et par phase** (données : data/analysis/posts_comptes.csv, RG relus, n=28)

| Compte | Avant (1/04–17/05) | Pendant (18/05–7/06) | Après (8/06–30/06) | Total |
|---|---|---|---|---|
| engie · Instagram | 0 | 5 | 1 | 6 |
| engie · TikTok | 0 | 11 | 0 | 11 |
| engie · LinkedIn | 0 | 1 | 0 | 1 |
| engie · YouTube | 0 | 0 | 1 | 1 |
| engie_france · Instagram | 1 | 4 | 0 | 5 |
| engie_france · Facebook | 0 | 4 | 0 | 4 |
| **Total** | **1** | **25** | **2** | **28** |

- **Par mois** : 11 posts RG en mai, 17 en juin, aucun en avril (données : idem, n=28).
- **Poids dans l'activité** : sur la période, les posts RG font 14,7 % des posts datés (28 sur 190) et
  30,0 % de l'engagement (77 913 sur 259 675). Pendant le tournoi, ils font 49,0 % des posts (25 sur 51)
  (données : data/analysis/posts_comptes.csv, org ∈ {engie, engie_france}, posts datés, n=190).
- **Formats** : 24 vidéos (reels, TikTok, reels Facebook, YouTube), 3 images et 1 post LinkedIn de format
  non renseigné (données : idem, n=28 ; vidéo = vues renseignées ou plateforme vidéo).
- **Créations** : 20 créations différentes. 4 créations d'engie_france sont publiées à l'identique sur Instagram et
  Facebook. 2 d'entre elles le sont aussi sur le TikTok du groupe (données : idem, textes normalisés, n=28).
- **Concurrence interne** : sur la même période, ENGIE anime aussi la tournée Star Academy et des festivals
  (Hellfest, Rock en Seine, Eurockéennes, Vieilles Charrues, Francofolies…), puis VivaTech. Ces posts musique
  font 11,6 % des posts datés (22 sur 190) et 28,1 % de l'engagement (73 010). 8 d'entre eux sont des jeux-concours
  (données : data/analysis/posts_comptes.csv, posts datés, n=190 ; mots-clés : star ac, festival, hellfest, rock en seine,
  eurock, charrues, francofolies, musilac, delta, concert, tournée).

### Temps forts (constat)

- **Avant (1er avril – 17 mai)** : 1 seul post RG sur 57. C'est la collaboration d'@engie_particuliers avec une
  influenceuse, un jeu-concours publié le 17 mai. Les comptes du groupe parlent alors de Star Academy, de l'offre
  « après-midi à moitié prix », de recrutement et d'énergies renouvelables pour les collectivités
  (données : data/analysis/posts_comptes.csv, phase avant, n=57).
- **Pendant (18 mai – 7 juin)** : 25 posts RG sur 51. Ils suivent une séquence en trois temps.
  1. **Jeux-concours (20–22 mai)** : billets de demi-finales sur TikTok et quiz sur Instagram.
  2. **Ambiance (27–29 mai)** : night sessions, « jouent en double », Day in the Life, POV.
  3. **Série d'engie_france (1er–6 juin)** : stand en balles recyclées, journée sur place, services aux visiteurs,
     « Vrai ou Faux ». Le message « tout est une question d'énergie » sort le 3 juin sur Instagram, TikTok et
     LinkedIn (en anglais).
- **Après (8–30 juin)** : 2 posts RG sur 82, une joueuse de tennis fauteuil qui rejoint la Team ENGIE (8 juin)
  et une vidéo YouTube en anglais (10 juin). L'activité bascule ensuite sur VivaTech et les festivals
  (données : idem, phase après, n=82).

### Mécaniques (constat)

**Mécaniques des 28 posts RG** (données : data/analysis/posts_comptes.csv, RG relus, codage manuel, n=28 ; indicatif)

| Mécanique | Posts | Part des posts | Engagement | Part de l'engagement RG |
|---|---|---|---|---|
| Jeu-concours ou influence | 3 | 10,7 % | 50 468 | 64,8 % |
| Ambassadrice sportive (Team ENGIE) | 1 | 3,6 % | 9 913 | 12,7 % |
| Coulisses, stand, services, tendances | 13 | 46,4 % | 8 799 | 11,3 % |
| Émotion tennis (night sessions) | 2 | 7,1 % | 4 456 | 5,7 % |
| Message sur le rôle énergétique | 6 | 21,4 % | 3 708 | 4,8 % |
| Pédagogie énergie (« Vrai ou Faux ») | 3 | 10,7 % | 569 | 0,7 % |
| Preuve BtoB | 0 | 0 % | 0 | 0 % |
| **Total** | **28** | | **77 913** | |

Le pré-étiquetage compte 2 jeux-concours et 1 post d'influence parmi les 27 posts `rg=True`. Il oublie le
jeu TikTok du 21 mai. Il classe aussi le quiz Instagram en `btob`, à cause de « t'offre » : c'est un faux positif
(données : data/analysis/posts_comptes.csv, rg=True, n=27).

### Messages réellement portés (constat, relecture des 28 posts)

- **L'idée d'un « fournisseur d'électricité verte » ou 100 % renouvelable** revient dans 19 posts sur 28,
  comme explication ou comme signature. Elle s'accompagne de l'ancienneté du partenariat : « depuis 2016 »,
  « plus de 10 ans ».
- **L'explication concrète est rare** (11 sur 28). 8 de ces 11 posts reformulent seulement la fourniture d'électricité
  100 % renouvelable, pour « l'ensemble de l'événement » ou « toutes les installations ». C'est aussi le cas du quiz,
  où le rôle n'apparaît que dans l'option B. 3 posts seulement ajoutent un élément concret : l'éclairage des matchs du
  soir et les bornes de recharge (Day in the Life), les bornes de recharge (« Jeu, set et électricité verte », sur
  Instagram et Facebook). Aucun chiffre (kWh, CO₂ évité) n'est donné. Aucun post n'explique comment l'électricité
  est garantie verte.
- **L'expérience sur place** domine chez engie_france : un stand fait de 4 000 balles recyclées (économie
  circulaire), puis parapluies, crème solaire et batteries offerts aux visiteurs. La séquence « Vrai ou Faux »
  interroge le public sur l'énergie et renvoie vers le programme grand public « Mon programme pour agir ».
- **Des posts sans rôle énergétique** (8 sur 28) : night sessions, tendance « son », jeu TikTok, Team ENGIE,
  « Vrai ou Faux ». Les night sessions auraient pu illustrer l'éclairage. Le texte ne fait pas ce lien.
- **Rien sur l'inclusion ni sur les solutions pour entreprises.** Les 1 000 jeunes invités avec la Fondation
  ENGIE et l'optimisation énergétique du stade n'apparaissent que dans des posts de salariés (voir Advocacy).

### Hors comptes ENGIE : influence et série co-brandée (constat)

- **Série « From Paris, with Clay by ENGIE »** sur les comptes de Roland-Garros : 35 posts trouvés entre le 25 mai et le 8 juin.
  - Instagram : 15 posts, 155 260 interactions, 1 643 102 vues.
  - TikTok : 5 posts, 22 869 interactions, 309 694 vues.
  - YouTube : 15 vidéos, 575 842 vues.
  - Aucun de ces 35 textes ne contient un mot lié à l'énergie (données : data/analysis/items.csv, collector=listening, texte contient « with clay », n=35).
- **Créateurs de contenu** : 3 posts de créateurs non publics, publiés du 2 au 4 juin, totalisent 33 304 interactions
  et 1 931 696 vues (données : data/analysis/items.csv, collector=listening, n=3 ; indicatif).
  - un vlog TikTok marqué partenariat rémunéré, sans rôle énergétique ;
  - une visite Instagram sur invitation, qui évoque vaguement un « avenir durable » ;
  - une vidéo TikTok qui se déclare « collaboration commerciale ». Elle explique le rôle d'ENGIE avec une
    métaphore de score de tennis contre le CO₂.
- **Bilan influence (indicatif, n=4)** : avec la collaboration d'@engie_particuliers, on compte 4 contenus
  d'influence. 1 explique le rôle, 1 le signe seulement, 1 reste vague et 1 n'en parle pas.

## Auprès de qui

### Constat

- **Grand public d'abord.** 27 posts RG sur 28 sont publiés hors LinkedIn. Ils font 98,8 % de l'engagement RG
  (76 972 sur 77 913) (données : data/analysis/posts_comptes.csv, RG relus, n=28).
- **Audiences des comptes** (abonnés au moment de la collecte) : Instagram @engie 63 582, TikTok 33 094,
  Instagram @engie_particuliers 37 905, LinkedIn ENGIE 1 297 096. Facebook et YouTube ne sont pas renseignés
  (données : data/analysis/posts_comptes.csv, colonne followers, n=215).
- **Langues** : les posts sont en français sur Instagram, TikTok et Facebook, en anglais sur LinkedIn et YouTube.
  La série des comptes de Roland-Garros est en anglais.
- **Publicités Meta** : la collecte ne contient ni âges, ni genres, ni lieux, ni couverture UE. Le champ
  `eu_total_reach` est vide pour les 531 publicités Meta d'ENGIE (données : data/analysis/ads_detail.csv,
  org ∈ {engie, engie_france}, platform=meta, n=531). La seule information disponible est le placement :
  23 des 24 publicités RG d'engie sont diffusées sur Instagram seulement (données : idem, org=engie, RG, n=24).
- **Publicités LinkedIn** : le ciblage collecté se limite à la langue et au lieu. Langue : français 97,
  anglais 48, inconnue 10. Lieu : France 102, régions françaises 16, international 16, France + UE 11,
  France hors grandes villes 4, inconnu 6 (données : data/analysis/ads_detail.csv, org=engie,
  platform=linkedin, n=155). Les 2 publicités RG LinkedIn sont en anglais. L'une cible la France + UE. L'autre cible
  la France en excluant les grandes métropoles (Lyon, Nantes, Lille, Île-de-France, Bordeaux…).
- **Impressions LinkedIn** : les 122 publicités lancées d'avril à juin cumulent au moins 5,7 millions d'impressions
  (fourchettes déclarées). La borne haute est inconnue : une publicité est déclarée à « plus de 1 million » sans
  plafond, et la somme des bornes hautes dépasse 9,1 millions. Les 2 publicités RG en font entre 100 000 et
  200 000, soit au plus 3,5 % du total, et environ 1,1 % si le total atteint 9,1 millions (données :
  data/analysis/ads_detail.csv, org=engie, platform=linkedin, lancées avril–juin, n=122).

### Ce que cela suggère

Le dispositif RG vise des fans de tennis et des participants aux jeux sur Instagram et TikTok. La cible
professionnelle, pourtant la plus utile pour H3, n'est touchée que par 1 post LinkedIn et 2 publicités en anglais.

## Ce qui a le mieux marché

### Top 10 des posts RG par surperformance (constat et interprétation)

Surperformance = engagement du post ÷ médiane des posts hors RG du même compte sur la période. La colonne « n
compte » donne le nombre de posts du compte sur la période et, entre parenthèses, la base hors RG
(données : data/analysis/posts_comptes.csv, colonnes surperformance et mediane_hors_rg, RG relus, n=28).
Les hypothèses de la dernière colonne sont des **interprétations** tirées du contenu.

| # | Post | Mécanique | Engagement | Surperf. | n compte | Hypothèse explicative (interprétation) |
|---|---|---|---|---|---|---|
| 1 | IG @engie_particuliers, 17/05, collaboration avec une influenceuse | jeu + influence | 24 679 (18 787 j'aime, 5 892 comm.) | ×94,0 | 31 (26) | Publié en collaboration, le post touche l'audience de l'influenceuse. Le jeu impose de suivre, d'aimer et de taguer. Une publicité Meta l'a amplifié du 18/05 au 19/06. Dans l'échantillon, 55 commentaires sur 60 sont des participations. La surperformance est gonflée : la base est la médiane du compte @engie_particuliers (262,5). |
| 2 | IG @engie, 22/05, quiz « Quel est le rôle d'ENGIE ? » | jeu | 18 448 (6 645 j'aime, 11 803 comm.) | ×41,5 | 39 (33) | Répondre en commentaire est obligatoire : les commentaires font 64 % de l'engagement. La bonne réponse est évidente (2 options sur 3 sont absurdes). 4 publicités Meta l'ont amplifié du 26 au 30/05. |
| 3 | IG @engie, 08/06, une joueuse de tennis fauteuil rejoint la Team ENGIE | ambassadrice | 9 913 (12 comm.) | ×22,3 | 39 (33) | Une histoire de fierté et d'inclusion : jeune Française, finaliste à RG 2026. Les réactions sont surtout des applaudissements. Une publicité Meta l'a amplifié (8–15/06). Aucun lien avec l'énergie. |
| 4 | TikTok @engieofficiel, 21/05, billets de demi-finales dames | jeu | 7 341 (2 757 comm., 633 018 vues) | ×11,8 | 72 (62) | La mécanique « abonne-toi, like, tague » joue seule. Aucun rôle énergétique. Le post manque au pré-étiquetage RG, il est donc compté dans la base hors RG. |
| 5 | IG @engie, 27/05, night sessions | émotion tennis | 3 961 (322 061 vues) | ×8,9 | 39 (33) | Des images spectaculaires des matchs du soir. 6 publicités Meta (29/05–17/06) ont gonflé les vues. Le lien avec l'éclairage n'est pas écrit, et un commentaire le fait à la place de la marque. |
| 6 | IG @engie, 29/05, « Day in the Life » à RG | coulisses, rôle expliqué | 3 893 (232 468 vues) | ×8,7 | 39 (33) | Un format vlog des coulisses qui explique le rôle (éclairage des matchs du soir, bornes de recharge). C'est le seul post du top 10 qui va au-delà de la formule « 100 % renouvelable ». Il a reçu 5 publicités Meta (29/05–4/06). |
| 7 | FB ENGIE France, 01/06, stand en 4 000 balles recyclées | coulisses | 243 (140 371 vues) | ×4,3 | 25 (21) | Un fait étonnant et concret, l'économie circulaire. La base Facebook est faible (médiane 56). 2 publicités Meta (9–21/06). |
| 8 | FB ENGIE France, 05/06, « simplifier la vie… comme sur le tournoi » | coulisses | 179 (42 comm.) | ×3,2 | 25 (21) | L'engagement est en partie hostile : 19 commentaires sur 26 codés sont « rouges » (moqueries, dont des insultes homophobes visant la personne filmée). 3 publicités Meta (9–21/06) ont pu l'exposer hors de la communauté. |
| 9 | TikTok @engieofficiel, 04/06, « venus pour le tennis, restés pour le son » | tendance | 1 384 (256 730 vues) | ×2,2 | 72 (62) | Un format natif TikTok (son de la balle). Le rôle n'apparaît pas (« un partenariat qui sonne bien »). |
| 10 | TikTok @engieofficiel, 02/06, « mysterious era » | tendance | 1 278 (292 015 vues) | ×2,1 | 72 (62) | Une tendance du moment, avec une mention vague de la « transition énergétique du tournoi ». |

**Mise en perspective (constat).** Sur l'ensemble des posts ENGIE de la période dont la surperformance est
calculable, 7 des 10 premiers sont des jeux-concours ou des posts d'influence. Seuls 3 viennent de RG :
la collaboration influenceuse (2e), le quiz (4e) et la Team ENGIE (5e). Le 1er est un jeu-concours Hellfest avec
une influenceuse (×159,3) (données : data/analysis/posts_comptes.csv, org ∈ {engie, engie_france},
surperformance finie, n=187). Avec la base TikTok recalculée sans le jeu du 21 mai, la médiane passe de
623 à 590. Les surperformances TikTok du tableau sont donc sous-estimées d'environ 5 % (données : idem,
engie TikTok hors RG relus, n=61).

### Taux d'engagement par mécanique (constat)

**Médianes par mécanique** (données : data/analysis/posts_comptes.csv, RG relus, colonnes
taux_engagement_abonnes et taux_engagement_vues ; tous indicatifs, n < 30)

| Mécanique | Par abonné (médiane, n) | Par vue (médiane, n) |
|---|---|---|
| Jeu-concours ou influence | 25,6 % (2) | 1,16 % (1) |
| Ambassadrice sportive | 15,6 % (1) | — |
| Émotion tennis | 3,9 % (2) | 0,92 % (2) |
| Coulisses, stand, services | 1,19 % (10) | 0,44 % (13) |
| Message sur le rôle | 0,86 % (5) | 0,23 % (5) |
| Pédagogie énergie | 0,81 % (2) | 0,14 % (3) |

**Médianes RG contre hors RG, par compte** (données : idem, RG relus contre autres posts du compte ; indicatif,
n RG de 4 à 11)

| Compte | Engagement RG / hors RG | Par vue RG / hors RG |
|---|---|---|
| engie · Instagram | 3 927 / 445 (n=6 / 33) | 0,70 % / 0,27 % (n=4 / 20) |
| engie · TikTok | 712 / 590 (n=11 / 61) | 0,54 % / 0,48 % (n=11 / 61) |
| engie_france · Instagram | 80 / 262,5 (n=5 / 26) | 0,29 % / 0,39 % (n=4 / 17) |
| engie_france · Facebook | 105,5 / 56 (n=4 / 21) | 0,16 % / 0,31 % (n=4 / 16) |

**Ce que cela suggère.** Les posts centrés sur l'énergie (message sur le rôle, pédagogie) engagent le moins par vue. Le
classement s'inverse quand on s'éloigne de l'énergie : jeux, athlète, émotion. Les vues des posts Instagram
et Facebook sont en partie payées (11 posts RG ont des publicités Meta au même texte), ce qui fait baisser le
taux par vue des posts amplifiés. Sur TikTok, où aucune publicité n'est collectée, un post RG fait à peine mieux
qu'un post ordinaire (0,54 % contre 0,48 % par vue, n=11 et 61 ; indicatif).

## Qualité de l'engagement

### Constat

Les commentaires collectés sous les posts RG sont codés selon `config/grille_codage.yaml`. L'accord de codage
sur l'échantillon recodé à l'aveugle est de 92 % pour `role_engagement`, 98 % pour la tonalité et 99 % pour la
couleur. Il n'est que de 79 % pour le thème et 83 % pour le locuteur, qui restent donc indicatifs
(données : data/analysis/accord_codage.csv, 5 lots, n=102 doubles codages).

**Rôle des commentaires sous les posts RG d'ENGIE** (données : data/analysis/codes.csv joint à
data/analysis/items.csv, collector=owned, org ∈ {engie, engie_france}, n=206 codés sur 208)

| role_engagement | Tous (n=206) | Hors posts jeu/influence (n=86) |
|---|---|---|
| participation_jeu | 115 (55,8 %) | 0 |
| autre (émojis, spam, hors sujet) | 49 (23,8 %) | 44 (51,2 %) |
| reaction_marque | 20 (9,7 %) | 20 (23,3 %) |
| reaction_tennis | 12 (5,8 %) | 12 (14,0 %) |
| **comprehension_lien** | **7 (3,4 %)** | **7 (8,1 %)** |
| question_offre | 3 (1,5 %) | 3 (3,5 %) |

- **L'échantillon sous-représente les jeux.** Chaque post a au plus 60 commentaires collectés, alors que les
  3 posts jeu/influence totalisent 20 452 des 20 606 commentaires affichés sous les posts RG, soit 99,3 %
  (données : data/analysis/posts_comptes.csv, RG relus, colonne comments, n=28). Le jeu TikTok du 21 mai
  (2 757 commentaires) n'a aucun commentaire collecté. En pondérant par les volumes réels, la part
  `participation_jeu` dépasse 95 % et la part `comprehension_lien` tombe à un ordre de 0,1 % (estimation).
- **Où se trouve la compréhension** : 4 des 7 commentaires `comprehension_lien` sont sous le post LinkedIn,
  qui a 9 commentaires (indicatif). Les autres sont sous les posts stand en balles recyclées, night sessions
  et « simplifier la vie ». Les commentaires LinkedIn discutent le volet pédagogique (« the partnership goes
  beyond energy supply »), mais aussi l'intermittence : « Et quand il y a pas de vent, les matchs s'arrêtent ?
  La bonne blague. » Sous les night sessions, un internaute corrige le visuel : « L'image n'est pas bonne
  c'est grâce à des batteries issu des panneaux photovoltaiques vu que c'est la nuit ».
- **Tonalité** : 177 commentaires neutres (85,9 %), 16 positifs (7,8 %) et 13 négatifs (6,3 %). 26 sont
  « rouges » (12,6 %) et 7 « verts » (3,4 %) (données : codes.csv × items.csv, n=206). Parmi les rouges,
  19 viennent d'un seul reel Facebook. D'autres estiment que les clients paient le parrainage (« des gens qui
  gagnent des millions avec leur raquette ») ou se plaignent des factures (« des factures qui grimpent alors
  qu'on consomme moins »). Deux commentaires en portugais relaient une revendication fiscale locale (Portugal).
  Un code de parrainage client est répété 5 fois en spam sous 4 posts.
- **Écart avec le pré-étiquetage.** `participation_jeu_probable` repère 18 commentaires sur 208 (8,7 %),
  contre 115 sur 206 (55,8 %) au codage, soit 47 points d'écart. Les mots-clés ne voient ni les tags seuls ni
  les « Réponse B ». `mentionne_energie` repère 14 commentaires (6,7 %), contre 7 `comprehension_lien` (3,4 %).
  L'écart n'est que de 3 points, mais seuls 3 commentaires sont dans les deux listes
  (données : data/analysis/commentaires_preetiquetes.csv joint à codes.csv, n=206).

### Le cas du quiz : compréhension ou réponse dictée ?

On observe 60 commentaires collectés sous le quiz Instagram (11 803 affichés). 51 répondent B (85,0 %), dont
7 qui recopient le rôle en toutes lettres, par exemple « Le rôle d'Engie à Roland-Garros est de fournir une
électricité 100% verte à tout l'évènement ». 1 répond C. 8 sont des tags ou des émojis seuls. Les codeurs ont
classé les 60 en `participation_jeu` et signalé un doute pour les 7 réponses rédigées
(données : codes.csv × items.csv, parent_id=instagram:post:3902542824532930174, n=60).

Ce que cela suggère : il s'agit d'une **reconnaissance sous contrainte**, pas d'une compréhension. La question
contient la réponse. Les deux autres options sont absurdes. Répondre conditionne la participation. Les
réponses se copient les unes les autres (« B » suivi d'un tag). Le quiz a sans doute exposé des milliers de
participants à la phrase « électricité 100 % verte ». Il ne montre pas que le lien est compris ni retenu.

**Sensibilité du taux de compréhension** (même source, n=206) :
- 3,4 % tel que codé (7 commentaires) ;
- 6,8 % si l'on compte les 7 réponses rédigées (14) ;
- 28,2 % si l'on compte toutes les réponses B (58), ce qui reviendrait à compter le jeu lui-même.

### Ce que cela suggère

L'engagement RG est d'abord une participation à des jeux. Hors jeux, on applaudit, on réagit au tennis ou on
critique la marque. Les rares commentaires qui font le lien sont sur LinkedIn, ou corrigent la marque. Le reel
Facebook du 5 juin montre aussi une faille de modération : des insultes homophobes restent visibles sous un
contenu de marque amplifié par la publicité.

## Ads

### Constat

**Publicités collectées** (données : data/analysis/ads_resume.csv et ads_detail.csv, org ∈ {engie, engie_france})

| Organisation · plateforme | Publicités | Citent RG (relecture) | Actives pendant le tournoi | dont RG |
|---|---|---|---|---|
| engie · Meta | 211 | 24 (11,4 %) | 72 | 23 (31,9 %) |
| engie_france · Meta (sans doute tronqué) | 320 | 6 (1,9 %) | 138 | 1 (0,7 %) |
| engie · LinkedIn | 155 | 2 (1,3 %) | 47 | 2 (4,3 %) |
| engie · Google | 903 | non mesurable (pas de texte) | — | — |

- **Les publicités RG Meta (30) servent à amplifier les posts.** Elles reprennent le texte de 9 créations
  (données : data/analysis/ads_detail.csv, platform=meta, RG, n=30) :
  - « jouent en double » : 7 publicités ;
  - night sessions : 6 ;
  - Day in the Life : 5 ;
  - quiz : 4 ;
  - « simplifier la vie » : 3 ;
  - stand en balles recyclées : 2 ;
  - question d'énergie, Team ENGIE et collaboration influenceuse : 1 chacune.

  On compte 24 vidéos et 6 images. Le bouton renvoie vers le profil Instagram (23), ou il n'y a pas de lien (7).
  **Aucune ne renvoie vers un site ou une offre**, alors que les publicités hors RG pointent vers pro.engie.fr
  (86 publicités engie, offres ENGIE Pro) ou particuliers.engie.fr (287 publicités engie_france : offres d'énergie, promo été, parrainage)
  (données : idem, champ link_url, n=531).
- **Les 2 publicités RG LinkedIn** reprennent le post « At Roland-Garros, it's all about energy » : 100 %
  d'électricité renouvelable, empreinte carbone, actions éducatives. Elles sont lancées le 3 juin, avec un bouton
  « Learn more », pour 50 000 à 100 000 impressions chacune. Ce sont des messages de marque, pas des offres
  (données : data/analysis/ads_detail.csv, platform=linkedin, RG, n=2 ; indicatif).
- **La publicité BtoB ignore RG.** LinkedIn porte des guides de contrat, les webinaires « Expresso », la
  flexibilité, l'hybridation gaz/électricité, l'électricité décarbonée 24/7 et des salons (SantExpo, AMIF,
  VivaTech). 80 publicités LinkedIn sont pré-étiquetées `btob` et 86 publicités Meta renvoient vers ENGIE Pro.
  **Aucune de ces 166 publicités ne cite Roland-Garros** (données : data/analysis/ads_detail.csv, LinkedIn
  btob=True n=80 + Meta link_url pro.engie.fr n=86). Les publicités 24/7 affirment même, en anglais, que
  revendiquer « 100 % renewable energy » n'est plus un argument différenciant.
- **Google** : 903 identifiants (370 vidéos, 298 textes, 235 images), dont 538 vus pour la première fois
  entre avril et juin 2026. Aucun texte n'est collecté, donc la part RG n'est pas mesurable
  (données : data/analysis/ads_detail.csv, platform=google, n=903).

### Ce que cela suggère

Les publicités RG ont un objectif de portée sur Instagram, pas de conversion. Le partenariat ne sert pas
d'argument dans la publicité BtoB d'ENGIE, la plus nombreuse sur LinkedIn.

## Advocacy

### Constat

- **17 posts LinkedIn collectés** : 14 de personnes et 3 de pages d'organisation (données :
  data/processed/items_advocacy.jsonl, kind=post, champ type_auteur, n=17). Note : `items.csv` n'en range que 7
  sous `collector=advocacy`, car les 10 autres y sont dédoublonnés sous `listening`.
- **5 posts portent sur RG** : 4 de personnes et 1 de la page ENGIE Entreprises et Collectivités (indicatif,
  n=5). Les 12 autres concernent surtout la cession d'ENGIE Impact à Arcadia (6 posts, requête « ENGIE Impact
  Together »), les résultats trimestriels, des sujets sectoriels et un post de BNP Paribas sans rapport.
- **Thèmes des posts RG** (paraphrasés : les auteurs ne sont pas publics) :
  - 2 cadres d'ENGIE expliquent le partenariat en détail. Ils citent l'électricité 100 % renouvelable depuis
    2016 pour tout le stade, night sessions comprises, les bornes de recharge solaires, l'optimisation
    énergétique et plus de 1 000 jeunes invités avec la Fondation ENGIE. **C'est l'explication du lien la plus
    complète de tout le corpus.**
  - 1 alternant raconte une journée en loge ENGIE avec des collègues.
  - 1 invitée remercie ENGIE pour une journée au tournoi.
- **Engagement** : médiane de 126 interactions pour les posts de personnes (n=14). Elle est de 181,5 pour les
  4 posts RG de personnes (indicatif) (données : items_advocacy.jsonl, likes + comments, type_auteur=personne).
- **Titre mentionnant ENGIE** : `headline_mentions_org` vaut faux pour les 17 posts, y compris pour la page
  « ENGIE Entreprises et Collectivités ». **Le champ n'est donc pas fiable** et la part demandée n'est pas
  mesurable (données : idem, n=17).
- **Le seul contenu RG BtoB avec appel à l'action** est le post de la page ENGIE Entreprises et Collectivités
  (4 juin). Il présente le partenariat comme l'illustration de sa mission (« transformer les ambitions RSE de nos
  clients en solutions énergétiques ») et renvoie vers une page dédiée. Il a obtenu 56 j'aime et 0 commentaire
  (données : idem, item_id linkedin:post:7468217485327126528).
- **Commentaires** : 8 commentaires sont collectés sous les posts RG d'advocacy. Le codage donne
  5 `reaction_marque`, toutes positives, 2 `autre` et 1 `reaction_tennis`, mais aucune `comprehension_lien`
  (2 cas signalés en doute). Un commentaire résume l'effet recherché : « Quand une marque arrive à montrer ses
  engagements sur le terrain plutôt qu'à les raconter, le message prend » (données : codes.csv ×
  items_advocacy.jsonl, n=8 ; indicatif).

### Ce que cela suggère

Les salariés expliquent le partenariat mieux que la marque. Leurs posts restent peu nombreux et peu commentés.
La collecte advocacy, mal ciblée (12 posts sur 17 sans lien avec RG, dont 6 sur la cession d'ENGIE
Impact), sous-estime sans doute ce gisement.

## Indicateurs H0-H3

| Hypothèse | Indicateur | Valeur | n | Source |
|---|---|---|---|---|
| H0 | Posts RG qui **expliquent** le rôle énergétique d'ENGIE au tournoi | **39,3 %** (11) ; fourchette 32,1 %–50,0 % (9 à 14) selon les cas limites | 28 | data/analysis/posts_comptes.csv, RG relus, relecture manuelle (indicatif, n < 30) |
| H0 | dont posts qui vont au-delà de « électricité 100 % renouvelable » (éclairage, bornes) | 10,7 % (3) ; 21,4 % (6) si l'on compte les batteries offertes | 28 | idem |
| H0 | Posts RG qui **citent au moins** le rôle (explication ou signature) | 67,9 % (19) | 28 | idem |
| H0 | Pour mémoire : pré-étiquetage `lien_energie` | 88,9 % (24) | 27 | data/analysis/posts_comptes.csv, rg=True. Écart de 50 points avec le taux d'explication (39 à 57 selon la fourchette), de 21 points avec « citent au moins » |
| H0 | Commentaires codés `comprehension_lien` | **3,4 %** (7) | 206 | data/analysis/codes.csv × data/analysis/items.csv, collector=owned, posts RG ENGIE |
| H0 | Idem, hors posts jeu/influence | 8,1 % (7) | 86 | idem |
| H0 | Idem, en comptant les réponses rédigées au quiz | 6,8 % (14) | 206 | idem, recodage de sensibilité |
| H1 (proxy) | Commentaires `question_offre` | 1,5 % (3) | 206 | codes.csv × items.csv |
| H1 (proxy) | Commentaires de tonalité positive envers la marque | 7,8 % (16) | 206 | idem |
| H2 | Part des posts RG qui sont des jeux ou de l'influence | **10,7 %** (3) | 28 | data/analysis/posts_comptes.csv, RG relus (indicatif) |
| H2 | Part de l'engagement RG venant de ces posts | **64,8 %** (50 468 sur 77 913) | 28 | idem |
| H2 | Idem, avec les 3 posts de créateurs (hors comptes ENGIE) | 75,3 % de l'engagement pour 19,4 % des posts | 31 | data/analysis/posts_comptes.csv + data/analysis/items.csv, collector=listening |
| H2 | Part des commentaires RG sous des posts jeu/influence | 99,3 % (20 452 sur 20 606) | 28 | data/analysis/posts_comptes.csv, colonne comments |
| H3 | Contenus RG relus qui s'adressent aux entreprises avec une preuve RG et un appel à l'action | **1,5 %** (1) | 65 (28 posts, 32 publicités, 5 posts advocacy) | data/analysis/posts_comptes.csv, data/analysis/ads_detail.csv, data/processed/items_advocacy.jsonl |
| H3 | Publicités BtoB qui citent RG | **0 %** (0) | 166 (80 LinkedIn btob, 86 Meta ENGIE Pro) | data/analysis/ads_detail.csv, LinkedIn btob=True + Meta link_url pro.engie.fr |

## Ce que cela suggère

- **H0 — le lien n'est pas expliqué, donc il ne peut pas être compris.** Le dispositif répète une formule
  (« fournisseur d'électricité verte », « 100 % renouvelable ») sans la rendre concrète : seuls 3 posts RG sur 28
  ajoutent un élément tangible (éclairage, bornes), et aucun ne donne de chiffre, de mécanisme ou de bénéfice pour
  le spectateur. Le contenu le plus vu qui nomme ENGIE, la série des comptes de Roland-Garros, n'en dit rien.
- **H2 — l'engagement est acheté par la mécanique.** Deux tiers de l'engagement RG et la quasi-totalité des
  commentaires viennent de 3 posts jeu ou influence. La même règle vaut pour les festivals et Star Academy.
  L'athlète Team ENGIE est le seul succès hors jeu, et il ne parle pas d'énergie.
- **H3 — le bénéfice d'image n'est pas outillé pour le BtoB.** L'argument RG est absent des 166 publicités BtoB.
  Un seul post, d'une page secondaire, l'utilise avec un appel à l'action. Les preuves qui intéresseraient un
  décideur (optimisation énergétique du stade, recharge solaire, électricité renouvelable « 24/7 ») existent
  dans les posts de salariés, pas dans la communication de la marque.
- **Le « 100 % renouvelable » est exposé.** Deux commentaires sur l'intermittence (vent, nuit) et les publicités
  BtoB d'ENGIE elles-mêmes, qui relativisent ce type de revendication, montrent que la formule appelle des
  questions auxquelles le dispositif ne répond pas.

## Pour 2027

1. **Écrire le lien noir sur blanc dans chaque post RG.** Remplacer la signature par une preuve concrète :
   un chiffre, un lieu du stade, un geste visible (éclairage des night sessions, recharge solaire). Tester un
   format « coulisses » qui explique, comme le Day in the Life, sur TikTok et sans amplification, pour mesurer
   son effet propre.
2. **Garder les jeux, mais en faire des tests de mémoire.** Remplacer le QCM à réponse évidente par une question
   ouverte posée après un contenu explicatif. Mesurer la compréhension sur les réponses rédigées, pas sur la
   lettre choisie.
3. **Négocier une mention énergétique dans les contenus co-brandés** avec Roland-Garros : un épisode « énergie »
   de la série, ou une phrase dans chaque légende.
4. **Ouvrir un volet BtoB.** Publicités LinkedIn en français vers les décideurs, avec RG comme étude de cas
   (optimisation, électricité renouvelable « 24/7 »), un appel à l'action et une page dédiée. S'appuyer sur la
   page ENGIE Entreprises et Collectivités et sur les cadres qui publient déjà avec le mot-dièse #withENGIE.
5. **Prolonger avant et après le tournoi** (1 post RG sur 57 avant, 2 sur 82 après), par exemple en racontant
   l'installation et le bilan énergétique.
6. **Modérer les contenus amplifiés**, surtout sur Facebook.

## Limites

- **Échantillons** : 28 posts RG et la plupart des sous-groupes sont sous 30 éléments : tout chiffre par
  mécanique ou par compte est indicatif. Les commentaires sont plafonnés à 60 par post, ce qui
  sous-représente fortement les jeux. Le jeu TikTok du 21 mai n'a pas de commentaires collectés.
- **Couverture** :
  - Facebook ENGIE France est couvert à partir du 12 mai seulement, Instagram @engie_particuliers à partir du
    7 mai. La phase « avant » n'est complète que pour les comptes du groupe.
  - LinkedIn ENGIE est quasi absent : 3 posts datés au mois près, et 1 seul post avec engagement (le post RG).
    D'après l'horodatage contenu dans les identifiants LinkedIn (estimation), le fil collecté commence le
    28 mai.
  - Les stories Instagram ne sont pas récupérables et la portée organique n'est pas disponible.
  - La collecte d'écoute est plafonnée : 35 posts de la série et 3 posts de créateurs sont des minimums.
- **Organique et payant mêlés** : 11 posts RG ont des publicités Meta au même texte. Leurs vues et leur
  engagement ne peuvent pas être séparés. Les publicités TikTok ne sont pas collectées.
- **Ciblage** : pas d'âge, de genre, de lieu ni de couverture UE pour Meta (`eu_total_reach` vide, 531 sur
  531). Le collecteur Meta d'engie_france est probablement tronqué à 320 publicités. Les publicités Google
  n'ont pas de texte. Les bibliothèques publicitaires effacent les publicités environ un an après leur
  dernière diffusion : le détail des 30 publicités RG Meta est à collecter **avant mai 2027**.
- **Surperformance** : pour les publications en collaboration (followers absents), la base est la médiane du
  compte ENGIE, ce qui gonfle fortement le ratio. Sur LinkedIn, la médiane hors RG vaut 0 faute de données
  (surperformance infinie, exclue).
- **Pré-étiquetage** : écarts supérieurs à 10 points sur `lien_energie` (posts) et `participation_jeu_probable`
  (commentaires). La pseudonymisation des mentions de comptes (« @Roland-Garros » devenu « @u_…-Garros »)
  fait échouer la détection RG. `lien_energie` se déclenche sur des sous-chaînes, par exemple « vert » dans
  « découvert ». `btob` se déclenche sur « t'offre ». Le champ advocacy `headline_mentions_org` est inutilisable.
- **Codage manuel des posts** : la grille d'explication (expliqué / signature / vague / aucun) et les
  mécaniques sont codées par un seul analyste, sans double codage. Après contrôle indépendant, les 2 posts
  « Jeu, set et électricité verte » ont été recodés de « signature seule » en « expliqué ». Les 3 posts
  « Simplifier la vie » restent un cas limite, d'où la fourchette de 9 à 14 sur 28. Le volet III applique un
  autre critère (« montré au travail »), plus large. Un double codage à l'aveugle est recommandé après livraison ; d'ici là, l'indicateur H0 est provisoire. La grille
  ligne à ligne figure en annexe.

## Annexe — grille de relecture des 28 posts RG

« Expliqué » = le corps du texte dit ce qu'ENGIE fait concrètement pour le tournoi sur le plan énergétique :
fourniture d'électricité, éclairage, bornes de recharge. La colonne « Détail » distingue la simple reformulation
de la fourniture d'électricité 100 % renouvelable (« fourniture ») d'un élément concret en plus (« concret »).
« Signature seule » = seule la formule « partenaire officiel et fournisseur d'électricité verte » apparaît.
**Cas limite** : dans « Simplifier la vie », une batterie pour recharger son téléphone est citée parmi des objets de
confort (parapluie, crème solaire). Elle n'est pas présentée comme un service énergétique : codé « signature
seule », compté dans la borne haute (14 sur 28).
« Vague » = évocation générale de la transition énergétique. « Aucun » = pas de rôle énergétique
(données : data/analysis/posts_comptes.csv, RG relus, n=28).

| Date | Org | Plateforme | item_id | Post | Mécanique | Rôle énergétique | Détail | `lien_energie` (pré-étiquetage) | Engagement |
|---|---|---|---|---|---|---|---|---|---|
| 17/05 | engie_france | instagram | post influence n° 1 (identifiant retiré) | Collaboration influenceuse, places de quarts | jeu / influence | signature seule | — | oui | 24 679 |
| 20/05 | engie | tiktok | `tiktok:post:7641877376686755104` | « Rien ne nous arrête » | coulisses, stand, services | signature seule | — | oui | 75 |
| 21/05 | engie | tiktok | `tiktok:post:7642347622337891616` | Jeu billets demi-finales dames (ajouté par relecture) | jeu / influence | aucun | — | non | 7 341 |
| 22/05 | engie | instagram | `instagram:post:3902542824532930174` | Quiz « Quel est le rôle d'ENGIE ? » | jeu / influence | expliqué | fourniture (option B du quiz) | oui | 18 448 |
| 27/05 | engie | instagram | `instagram:post:3906389499873385222` | Night sessions | émotion tennis | aucun | — | non | 3 961 |
| 27/05 | engie | tiktok | `tiktok:post:7644604453840112918` | Night sessions | émotion tennis | aucun | — | non | 495 |
| 28/05 | engie | instagram | `instagram:post:3907120227319555124` | « Jouent en double » | message sur le rôle | expliqué | fourniture | oui | 547 |
| 28/05 | engie | tiktok | `tiktok:post:7644990440202079521` | « Les beaux jours sont de retour » | message sur le rôle | expliqué | fourniture | oui | 1 084 |
| 29/05 | engie | tiktok | `tiktok:post:7645231768643079456` | POV journée à RG (vidéo du compte Roland-Garros) | coulisses, stand, services | expliqué | fourniture | oui | 712 |
| 29/05 | engie | tiktok | `tiktok:post:7645274342636408097` | « Même sous 30 degrés » | coulisses, stand, services | signature seule | — | oui | 92 |
| 29/05 | engie | instagram | `instagram:post:3907767214534980859` | Day in the Life | coulisses, stand, services | expliqué | concret (éclairage, bornes) | oui | 3 893 |
| 01/06 | engie_france | instagram | `instagram:post:3909982888740145271` | Stand en balles recyclées | coulisses, stand, services | signature seule | — | oui | 80 |
| 01/06 | engie_france | facebook | `facebook:post:1425911386240390` | Stand en balles recyclées | coulisses, stand, services | signature seule | — | oui | 243 |
| 02/06 | engie | tiktok | `tiktok:post:7646724755990564128` | « Mysterious era » | coulisses, stand, services | vague | — | oui | 1 278 |
| 03/06 | engie | tiktok | `tiktok:post:7647149491174296854` | « Tout est une question d'énergie » | message sur le rôle | expliqué | fourniture | oui | 878 |
| 03/06 | engie | instagram | `instagram:post:3911362746935277142` | « Tout est une question d'énergie » | message sur le rôle | expliqué | fourniture | oui | 255 |
| 03/06 | engie | linkedin | `linkedin:post:7467955653370683393` | « It's all about energy » (anglais) | message sur le rôle | expliqué | fourniture | oui | 941 |
| 03/06 | engie_france | instagram | `instagram:post:3911436634196238429` | « Jeu, set et électricité verte » | coulisses, stand, services | expliqué (recodé) | concret (bornes) | oui | 39 |
| 03/06 | engie_france | facebook | `facebook:post:1427935356037993` | « Jeu, set et électricité verte » | coulisses, stand, services | expliqué (recodé) | concret (bornes) | oui | 16 |
| 04/06 | engie | tiktok | `tiktok:post:7647526337330089248` | « Restés pour le son » | coulisses, stand, services | aucun | — | non | 1 384 |
| 05/06 | engie_france | instagram | `instagram:post:3912880263779489015` | « Simplifier la vie » | coulisses, stand, services | signature seule | cas limite (batterie) | oui | 175 |
| 05/06 | engie_france | facebook | `facebook:post:1429846152513580` | « Simplifier la vie » | coulisses, stand, services | signature seule | cas limite (batterie) | oui | 179 |
| 05/06 | engie | tiktok | `tiktok:post:7647928074536766753` | « Simplifier la vie » | coulisses, stand, services | signature seule | cas limite (batterie) | oui | 633 |
| 06/06 | engie_france | instagram | `instagram:post:3913454505143116029` | « Vrai ou Faux » | pédagogie énergie | aucun | — | oui | 26 |
| 06/06 | engie_france | facebook | `facebook:post:1430577969107065` | « Vrai ou Faux » | pédagogie énergie | aucun | — | oui | 32 |
| 06/06 | engie | tiktok | `tiktok:post:7648221874534583585` | « Vrai ou Faux » | pédagogie énergie | aucun | — | oui | 511 |
| 08/06 | engie | instagram | `instagram:post:3914826663540059585` | Team ENGIE, joueuse de tennis fauteuil | ambassadrice sportive | aucun | — | oui | 9 913 |
| 10/06 | engie | youtube | `youtube:post:RYbHUmRHTKo` | « Key partner » (anglais) | message sur le rôle | expliqué | fourniture | oui | 3 |
