# Volet II — Écoute : couleur des conversations, tensions et points forts

_Données arrêtées au 2026-12-08 · cercle 1 : commentaires sous les posts Roland-Garros d'ENGIE et de ses salariés (mai–juin 2026) · cercle 2 : requêtes « pendant RG » (11 mai – 14 juin 2026) · cercle 3 : requêtes « année » (1er décembre 2025 – 30 novembre 2026) · grille de codage v2.1_

_Version des données : commit `d5ac852` du dépôt (8 décembre 2026). Les chiffres de ce rapport sont ceux de cette version ; les tables recalculées depuis (pré-étiquetage par mots entiers et pseudonymisation renforcée, 9 décembre 2026) peuvent différer sur le pré-étiquetage._

**Sources et filtres utilisés dans tout le rapport**

- `codes×items` : `data/analysis/codes.csv` joint à `data/analysis/items.csv` (`id = item_id`).
- **Écoute** : `role_engagement == "na"` (967 messages, lots 007 à 010). **Pertinents** : `pertinence == "pertinent"` (694). Seuls les pertinents entrent dans les statistiques de tonalité et de couleur.
- **Cercle 2** : `query` dans `config/requetes.yaml › ecoute.cercle_2_pendant_rg`. **Cercle 3** : toutes les autres requêtes.
- **Cercle 1** : `role_engagement != "na"`, `org` ∈ {engie, engie_france}, et post parent qui parle du tournoi (mots de `config/enquete.yaml › mots_roland_garros`). Cela donne 214 commentaires : 206 sous les posts RG des comptes ENGIE, et 8 sous 3 posts RG de salariés (advocacy). Les 22 autres commentaires d'advocacy de la base (236) sont sous des posts LinkedIn sans lien avec RG : cession d'ENGIE Impact (18), contrat de stockage par batteries (2), appel à startups (2). Ils sont exclus. Les indicateurs H0 et H2 sont aussi donnés sur 206, la base du volet I.
- **Vue (a) « voix des publics »** : pertinents dont le locuteur est `particulier`, `professionnel` ou `indetermine`, **hors messages de marque** (émetteur = tiers indépendant ou invité d'ENGIE). n = 299. L'émetteur est un classement de l'analyste. Il est décrit en annexe A. Les effectifs par émetteur sont dans `rapports/annexes/volet2_emetteurs.csv` ; le détail message par message reste dans les données de travail (`data/coding/emetteurs_volet2.csv`), hors livrable.
- **Vue (b) « ensemble »** : les 694 pertinents. La règle v2.1 y est appliquée : 29 messages de marque, d'écosystème, de contenus sponsorisés ou de relais médias codés `vert` sont comptés `neutre`. 27 sont dans le lot 010, 1 dans le lot 009 (deux lots non harmonisés) et 1 dans le lot 008 (partenariat rémunéré que le codeur ne pouvait pas voir) (annexe A). Les codes bruts sont donnés pour mémoire.
- **Dates** : `published_at`. Les 418 commentaires Reddit n'ont pas de date : on retient la date du fil parent, estimée à partir de son identifiant (annexe B). « Fil de juin 2026 » signale cette estimation.
- Les verbatims sont courts (25 mots au plus), sans nom ni @ de particulier. « (trad.) » signale une traduction.

## En bref

1. **La voix des publics est plutôt négative et sensible.** 47,2 % de rouge, 10,0 % de vert, tonalité nette de −28,4 points (données : codes×items, vue a, n=299).
2. **L'ensemble ne paraît neutre-positif (+23,6 points) que parce qu'il contient la communication de la marque.** 38,5 % des messages pertinents viennent d'ENGIE, de son écosystème ou de contenus sponsorisés et parrainages (267 sur 694). Ils fournissent 76,6 % des messages positifs (219 sur 286) (données : codes×items, vue b, n=694).
3. **Trois tensions dominent : relation client, prix et factures, greenwashing.** Elles font 77,3 % du rouge des publics : 51, 42 et 16 messages sur 141 (données : codes×items, vue a, rouge, n=141).
4. **Les points forts sont rares et diffus.** 30 messages verts, dont 5 d'invités d'ENGIE : prix et offres jugés intéressants (8), producteur d'énergies renouvelables (5), employeur sérieux (5). Ces chiffres sont indicatifs (données : codes×items, vue a, vert, n=30).
5. **Pas d'effet Roland-Garros visible chez les tiers.** Aucun tiers indépendant ne parle d'ENGIE à Roland-Garros (0 sur 31 messages pertinents du cercle 2). 21 de ces 31 messages ne citent ENGIE que comme signature d'une série vidéo ou nom de tournoi. Un seul message de l'année sur 663 évoque RG. Cela confirme H1, de façon indicative vu la taille de l'échantillon (données : codes×items, cercles 2 et 3).

## Le corpus

| Cercle | Messages collectés | Citent ENGIE (titre ou texte) | Codés | Pertinents | Vue (a) |
|---|---|---|---|---|---|
| 2 — pendant RG | 518 | 52 (10,0 %) | 38 | 31 | 5 |
| 3 — année | 2 466 | 1 097 (44,5 %) | 929 | 663 | 294 |
| **Total** | **2 984** | **1 149** | **967** | **694** | **299** |

(données : `data/analysis/items.csv`, collector=listening, n=2 984 ; codes×items, écoute, n=967)

- **204 messages qui citent ENGIE n'ont pas été codés.** Ce sont 180 vidéos YouTube et 24 posts Reddit qui n'ont qu'un titre : l'export de codage exige un texte non vide. YouTube représente 33,9 % des messages collectés (1 011 sur 2 984), mais seulement 3 messages pertinents (données : items.csv, collector=listening, platform=youtube).
- **Reddit porte la voix des publics.** 252 des 299 messages de la vue (a) viennent de Reddit (84,3 %) (données : codes×items, vue a, n=299).
- **Le corpus est international.** 221 des 299 messages de la vue (a) sont en français (73,9 %), selon une détection par mots-outils (données : codes×items, vue a, n=299). Une partie de ces messages français vient de Belgique : Luminus, Electrabel, acomptes bruxellois.

**Qui parle dans les 694 messages pertinents** (données : codes×items, pertinents, n=694)

| Émetteur | n | Part |
|---|---|---|
| Tiers indépendants | 294 | 42,4 % |
| ENGIE, filiales, dirigeants, partenaires, clients BtoB, prestataires (« marque et écosystème ») | 206 | 29,7 % |
| Contenus sponsorisés et parrainages (dont 41 avec code ou lien de parrainage, 5 marqués partenariat rémunéré) | 61 | 8,8 % |
| Médias et comptes d'information | 90 | 13,0 % |
| Salariés et anciens salariés | 36 | 5,2 % |
| Invités d'ENGIE (tournoi, visite de site) | 5 | 0,7 % |
| Politiques | 2 | 0,3 % |

## 1. La couleur générale

### Constat

| Vue | n | Positif | Négatif | Neutre | Mixte | Tonalité nette | Rouge | Vert | Neutre |
|---|---|---|---|---|---|---|---|---|---|
| **(a) Voix des publics, cercles 2 et 3** | 299 | 30 (10,0 %) | 115 (38,5 %) | 146 (48,8 %) | 8 (2,7 %) | **−28,4 pts** | **141 (47,2 %)** | **30 (10,0 %)** | 128 (42,8 %) |
| (b) Ensemble, règle v2.1 appliquée | 694 | 286 (41,2 %) | 122 (17,6 %) | 276 (39,8 %) | 10 (1,4 %) | +23,6 pts | 162 (23,3 %) | 33 (4,8 %) | 499 (71,9 %) |
| (b) Ensemble, codes bruts (pour mémoire) | 694 | idem | idem | idem | idem | +23,6 pts | 162 (23,3 %) | 62 (8,9 %) | 470 (67,7 %) |

(données : codes×items, pertinents ; vue a n=299, vue b n=694)

**Par cercle**

| Cercle | Vue | n | Tonalité nette | Rouge | Vert | Neutre |
|---|---|---|---|---|---|---|
| 1 — commentaires sous les posts RG d'ENGIE et de salariés | — | 214 | +3,7 pts (21 positifs, 13 négatifs) | 26 (12,1 %) | 10 (4,7 %) | 178 (83,2 %) |
| 2 — pendant RG | (b) | 31 | +29,0 pts (9 positifs, 0 négatif) | 0 | 3 (9,7 %) | 28 (90,3 %) |
| 2 — pendant RG | (a) | 5 | indicatif : 3 positifs, 0 négatif | 0 | 3 | 2 |
| 3 — année | (b) | 663 | +23,4 pts (277 positifs, 122 négatifs) | 162 (24,4 %) | 30 (4,5 %) | 471 (71,0 %) |
| 3 — année | (a) | 294 | −29,9 pts (27 positifs, 115 négatifs) | 141 (48,0 %) | 27 (9,2 %) | 126 (42,9 %) |

(données : codes×items ; cercle 1 n=214 ; cercle 2 n=31 et n=5 ; cercle 3 n=663 et n=294)

**Le résultat de la vue (a) tient dans toutes les variantes testées** (données : codes×items, vue a) :

| Variante | n | Rouge | Vert | Tonalité nette |
|---|---|---|---|---|
| Sans les invités d'ENGIE | 294 | 48,0 % | 8,5 % | −30,6 pts |
| Messages en français seulement | 221 | 48,4 % | 11,8 % | −28,1 pts |
| Cercle 3, période stricte (déc. 2025 – nov. 2026) | 191 | 45,5 % | 8,4 % | −28,8 pts |
| Hors Reddit | 47 | 38,3 % | 10,6 % | −23,4 pts |
| Lots 007–008 seulement (accord de codage satisfaisant) | 167 | 52,1 % | 10,2 % | −31,1 pts |

**La communication de la marque produit l'essentiel du « positif ».** 219 des 286 messages positifs (76,6 %) sont publiés par la marque, son écosystème ou des contenus sponsorisés. Les tiers n'en publient que 25 (8,7 %) (données : codes×items, pertinents, tonalite=positive, n=286). 29 de ces messages étaient codés `vert`, contrairement à la règle v2.1. Les compter verts porterait la part de vert de 4,8 % à 8,9 % (données : codes×items, vue b, n=694).

**Le cercle 1 (commentaires sous les posts RG d'ENGIE et de ses salariés) est surtout neutre, parce qu'il est fait de participations aux jeux** (données : codes×items, cercle 1, n=214) :

- 115 commentaires sur 214 sont des participations à un jeu (53,7 %). 7 seulement font le lien entre ENGIE et le tournoi (3,3 %). Sur la base du volet I (206 commentaires sous les posts RG des comptes ENGIE), les mêmes chiffres donnent 55,8 % et 3,4 %.
- 19 des 26 commentaires rouges viennent d'une seule vidéo Facebook du 5 juin 2026 (26 commentaires collectés). 13 des 26 rouges, tous sur Facebook, visent la personne filmée, parfois avec des insultes homophobes, et non ENGIE. Parmi ceux qui visent la marque : « La propagande continue » (Facebook) ; « Je ne retournerai jamais plus chez Engie, des factures qui grimpent alors qu'on consomme moins » (TikTok) ; « Et quand il y a pas de vent, les matchs s'arrêtent ? La bonne blague. » (LinkedIn).
- 6 des 10 commentaires verts sont sur LinkedIn, dont 3 sous des posts RG de salariés. Exemple : « le partenariat va au-delà de la fourniture d'énergie » (trad.).
- Aucun des 22 commentaires exclus (posts sans lien avec RG) n'est rouge : 20 neutres et 2 verts en couleur, 10 positifs en tonalité. Les garder aurait porté la tonalité nette du cercle 1 à +7,6 points (données : codes×items, role_engagement≠na, org ∈ {engie, engie_france}, n=236).
- Écart avec le pré-étiquetage : le mot-clé `participation_jeu_probable` repère 18 commentaires sur 214 (8,4 %), le codage 115 (53,7 %). L'écart est de 45 points, au-delà du seuil de 10 points : les réponses aux quiz (« B » + tag d'ami) échappent aux mots-clés (données : `data/analysis/commentaires_preetiquetes.csv`, cercle 1, n=214).

### Ce que cela suggère

- **La couleur est plutôt négative et sensible quand on écoute les publics.** Elle n'est neutre-positive que si l'on compte la parole de la marque. Un tableau de bord qui mêle les deux lit surtout la production éditoriale d'ENGIE.
- **Les publics parlent d'ENGIE comme fournisseur.** Ils écrivent sur des forums d'entraide, à propos de factures et de contrats, rarement à propos de la marque, de ses engagements ou de ses partenariats.
- **Sous les posts RG, la conversation est surtout mécanique** (jeux). Les rares réactions de fond sont partagées entre adhésion professionnelle (LinkedIn) et rejet grand public (Facebook). Cela va dans le sens de H2.

## 2. Tensions (rouge)

### Constat : classement des thèmes

Les thèmes sont classés par volume de rouge dans la vue (a). Parmi les thèmes de 30 messages ou plus (relation client, prix, mix énergétique), le classement par part de rouge donne le même ordre. Greenwashing (88,9 %) et politique (50,0 %) ont une forte part de rouge, mais sur des effectifs indicatifs. `finance` (3 rouges sur 9) est trop petit pour être classé.

| Thème | n (a) | Rouge (a) | Part de rouge dans le thème | Part du rouge total (141) | Plateformes du rouge (a) | Rouge (b), avec les médias |
|---|---|---|---|---|---|---|
| relation_client | 70 | 51 | 72,9 % | 36,2 % | Reddit 47, TikTok 3, YouTube 1 | 62 |
| prix_factures | 85 | 42 | 49,4 % | 29,8 % | Reddit 35, TikTok 6, X 1 | 43 |
| rse_greenwashing | 18 | 16 | 88,9 % (indicatif) | 11,3 % | Reddit 11, LinkedIn 4, TikTok 1 | 19 |
| politique | 24 | 12 | 50,0 % (indicatif) | 8,5 % | Reddit 12 | 13 |
| mix_nucleaire_gaz | 42 | 10 | 23,8 % | 7,1 % | Reddit 9, X 1 | 13 |
| renouvelables_transition | 24 | 5 | 20,8 % (indicatif) | 3,5 % | Reddit 4, TikTok 1 | 5 |
| finance | 9 | 3 | indicatif | 2,1 % | Reddit 3 | 3 |
| sponsoring_evenements | 7 | 1 | indicatif | 0,7 % | Reddit 1 | 1 |
| emploi_social | 6 | 1 | indicatif | 0,7 % | Reddit 1 | 2 |
| innovation_services, autre | 14 | 0 | — | 0 % | — | 1 |
| **Total** | **299** | **141** | **47,2 %** | **100 %** | | **162** |

(données : codes×items, vue a n=299 ; vue b n=694)

**Évolution mensuelle du rouge des cinq premiers thèmes** (vue a ; mois de publication, ou mois du fil pour les commentaires Reddit)

| Thème | Avant déc. 2025 | Déc. | Janv. | Févr. | Mars | Avr. | Mai | Juin | Juil. | Août | Sept. | Oct. | Nov. | Déc. 2026 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| relation_client | 14 | 8 | 4 | 5 | 4 | 4 | 1 | 1 | 1 | 1 | 4 | 2 | 1 | 1 | 51 |
| prix_factures | 15 | 0 | 2 | 1 | 1 | 0 | 0 | 1 | 1 | 2 | 2 | 6 | 10 | 1 | 42 |
| rse_greenwashing | 9 | 0 | 0 | 0 | 0 | 2 | 0 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 16 |
| politique | 7 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 12 |
| mix_nucleaire_gaz | 2 | 0 | 0 | 0 | 1 | 3 | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 1 | 10 |
| **Total** | **47** | **9** | **6** | **6** | **6** | **9** | **3** | **8** | **2** | **4** | **6** | **8** | **14** | **3** | **131** |

(données : codes×items, vue a, rouge, 5 thèmes, n=131 ; 82 dates estimées depuis le fil Reddit, 49 dates de publication)

Les effectifs mensuels sont tous inférieurs à 30 : la chronologie est indicative. 47 messages sur 131 viennent de fils Reddit antérieurs à décembre 2025 (annexe B).

### 2.1 Relation client — 51 rouges sur 70 (72,9 %)

- **Ce qui est reproché.** Classement manuel des 51 messages, indicatif : environ 15 sur la facturation (régularisations, erreurs de relevé, recouvrement) ; 10 sur le démarchage et l'usurpation du nom ENGIE (faux conseillers, faux techniciens, appels répétés) ; 10 sur des contrats non souscrits ou signés à l'insu du client, souvent via le numéro de point de livraison ; 10 sur un service client ou un service d'entretien injoignable ; 3 sur l'accès au compte d'un autre client ; 3 sur des copies d'un même post où ENGIE est écarté « pour manque de fiabilité ».
- **Plateformes.** Reddit (47), TikTok (3), YouTube (1). Dans la vue (b), 11 messages de comptes d'information s'y ajoutent, presque tous sur la fuite de données d'octobre et novembre 2026 (voir § 5).
- **Évolution.** Le rouge des publics est réparti sur toute l'année, avec 8 messages en décembre 2025. Le pic d'octobre et novembre 2026 ne vient que des médias (fuite de données).
- **Verbatims types**
  - « Engie = gros gros arnaqueurs. Ils ont été plusieurs fois épinglés pour ce genre de pratiques. » (Reddit, fil d'avril 2026)
  - « L'ancien propriétaire a fourni le point de livraison à Engie, qui a fait un contrat à mon nom. » (Reddit, fil de mars 2026)
  - « silence radio du "meilleur service client de l'année, depuis 3 ans" mais quelle publicité mensongère » (TikTok, septembre 2026)

### 2.2 Prix et factures — 42 rouges sur 85 (49,4 %)

- **Ce qui est reproché.** Surtout des factures ou des acomptes qui augmentent sans explication, et des abonnements jugés chers par rapport à la consommation. Une minorité compare ENGIE défavorablement à EDF, en reprenant l'argument du « revendeur ».
- **Plateformes et langues.** Reddit (35), TikTok (6), X (1). 27 messages en français, 9 en anglais (notamment Belgique et Australie), 3 en roumain (données : codes×items, vue a, prix_factures, rouge, n=42).
- **Évolution.** Hausse en fin de période : 6 messages en octobre et 10 en novembre 2026, au moment des régularisations et des renouvellements de contrats d'hiver.
- **Verbatims types**
  - « ENGIE, vivement critiqué pour avoir des frais d'abonnement et des taxes plus élevés que le coût de la consommation » (TikTok, octobre 2026)
  - « Novembre sans chauffage, ont tiens bon. Par contre comment je peux payer une somme pareil sachant que quasi rien ne tourne chez moi » (TikTok, novembre 2026)
  - « Entre les acomptes d'Engie et Luminus qui explosent dès novembre… » (Reddit, Belgique, novembre 2026)

### 2.3 Greenwashing — 16 rouges sur 18 (indicatif)

- **Ce qui est reproché.** Le « gaz vert » et le biogaz présentés comme des alibis, l'hydrogène et la biomasse importée. Le 16 juin 2026, des associations de consommateurs (BEUC et membres nationaux) annoncent une plainte contre ENGIE, Eni Plenitude, Shell et TotalEnergies pour allégations environnementales trompeuses (date des posts qui annoncent la plainte « aujourd'hui »).
- **Plateformes.** Reddit (11), LinkedIn (4, posts d'associations), TikTok (1).
- **Évolution.** 9 messages viennent de fils antérieurs à décembre 2025. Le seul pic récent est la plainte : 5 messages publiés le 16 juin 2026, neuf jours après la finale du tournoi.
- **Verbatims types**
  - « Engie est régulièrement épinglé par la CRE dans leur promotion du gaz vert, publicité aggressive, mensongère etc. » (Reddit, fil d'avril 2026)
  - « Si tu trouvais que Total était dégueulasse en termes de climat, sache que ENGIE c'est pire. » (Reddit, fil d'avril 2026)
  - « Des associations de consommateurs de toute l'Europe déposent aujourd'hui une plainte contre Engie […] pour greenwashing » (trad., LinkedIn, BEUC, juin 2026)

### 2.4 Politique — 12 rouges sur 24 (indicatif)

- **Ce qui est reproché.** Le statut de « revendeur » qui profiterait de l'ARENH, la fin des tarifs réglementés et les privatisations. ENGIE y est souvent un exemple parmi d'autres.
- **Plateformes.** Reddit uniquement (12). 7 messages sur 12 viennent de fils antérieurs à décembre 2025.
- **Le programme de La France insoumise** propose de renationaliser ENGIE. Il apparaît dans 13 messages pertinents, dont 8 en novembre 2026. 12 de ces 13 messages sont neutres : il s'agit d'informations, pas encore de tensions (voir § 5).
- **Verbatims types**
  - « Engie vend de l'électricité […] cette électricité en grande partie (99%) elle l'achète, à prix cassé, à EDF et la revend » (Reddit, fil de mai 2026)
  - « la fin des tarifs réglementés, c'est grâce à TotalEnergies et ENI […] avec la complicité d'Engie » (Reddit, fil de 2023)

### 2.5 Mix énergétique, nucléaire et gaz — 10 rouges sur 42 (23,8 %)

- **Ce qui est reproché.** En Belgique, ENGIE aurait poussé la sortie du nucléaire au profit de centrales à gaz, alors que les centrales auraient été « payées par les factures des Belges ». En France, on lui reproche le lien avec le GNL russe.
- **Plateformes.** Reddit (9), X (1).
- **Évolution.** 3 messages en avril 2026, quand l'État belge annonce négocier le rachat du parc nucléaire. 2 en novembre, avec le projet de loi de reprise.
- **Verbatims types**
  - « Engie peut céder le tout à l'Euro symbolique : les centrales ont été entièrement payées à travers les factures des belges. » (X, avril 2026)
  - « ENGIE est un boulet de la transition qui fait juste tout pour qu'on continue à cramer du gaz. » (Reddit, fil d'avril 2026)

### Ce que cela suggère

- **La tension principale est opérationnelle, pas réputationnelle.** Deux tiers du rouge (93 messages sur 141) portent sur l'expérience de client : facture, contrat, démarchage. Ce sont ces sujets qui façonnent l'image d'ENGIE chez les particuliers qui s'expriment.
- **Le titre « Élu Service Client de l'Année » est retourné contre la marque.** Il est mis en avant par 6 messages de la marque, de salariés ou de contenus sponsorisés, puis repris ironiquement par un client en litige (verbatim § 2.1) (données : codes×items, pertinents, mention du titre, n=7).
- **Le greenwashing est la tension la plus dangereuse pour Roland-Garros**, même si elle est peu volumineuse. La plainte des associations de consommateurs est tombée neuf jours après la finale, alors que la promesse RG d'ENGIE est « l'électricité verte ». Sous un post RG, un commentaire ironise déjà sur l'intermittence (§ 1).

## 3. Points forts (vert)

### Constat

Les 30 messages verts de la vue (a) représentent 10,0 % des messages (n=299). Tous les détails par thème sont **indicatifs** (n < 30). 5 de ces 30 messages viennent de personnes invitées par ENGIE : ils sont signalés à part.

| Thème | n (a) | Vert (a) | Part de vert | Part du vert total (30) | Dont invités | Plateformes du vert |
|---|---|---|---|---|---|---|
| prix_factures | 85 | 8 | 9,4 % | 26,7 % | 0 | Reddit 8 |
| renouvelables_transition | 24 | 5 | indicatif | 16,7 % | 1 (visite d'un site) | Reddit 4, LinkedIn 1 |
| emploi_social | 6 | 5 | indicatif | 16,7 % | 1 (visite du campus) | Reddit 4, LinkedIn 1 |
| relation_client | 70 | 4 | 5,7 % | 13,3 % | 0 | Reddit 4 |
| sponsoring_evenements | 7 | 3 | indicatif | 10,0 % | 3 (invités à RG) | Instagram 1, LinkedIn 1, TikTok 1 |
| innovation_services | 3 | 2 | indicatif | 6,7 % | 0 | Reddit 2 |
| mix_nucleaire_gaz | 42 | 2 | 4,8 % | 6,7 % | 0 | Reddit 2 |
| finance | 9 | 1 | indicatif | 3,3 % | 0 | Reddit 1 |
| **Total** | **299** | **30** | **10,0 %** | **100 %** | **5** | |

(données : codes×items, vue a, n=299)

**Évolution mensuelle du vert des cinq premiers thèmes** (vue a, indicatif) : 7 messages viennent de fils antérieurs à décembre 2025. Les 18 autres se répartissent sur 10 mois, avec au plus 5 messages par mois (novembre 2026). Les 3 verts « sponsoring » datent de mai et juin 2026 et viennent tous d'invités à Roland-Garros (données : codes×items, vue a, vert, 5 thèmes, n=25).

### 3.1 Prix — 8 verts (indicatif)

Des clients satisfaits d'un prix bloqué ou d'un changement de fournisseur. ENGIE est aussi cité parmi les « fournisseurs producteurs » jugés plus sûrs que les nouveaux entrants.

- « Suis passé de EDF à engie en octobre et je gagne 22% sur ma facture. » (Reddit, fil de juillet 2026)
- « J'ai bloqué chez ENGIE pour 3 ans le gaz à la fin de l'hiver dernier pour 9,8 cts ttc du kwh. » (Reddit, fil de novembre 2026)

### 3.2 Producteur d'énergies renouvelables — 5 verts, dont 1 d'invité (indicatif)

Des tiers corrigent l'image de « simple revendeur » : ENGIE produit, et investit dans les renouvelables et les batteries.

- « Engie déploie énormément d'investissements dans les énergies renouvelables, les batteries un peu partout dans le monde. » (Reddit, fil d'avril 2026)
- « Engie produit aussi de l'électricité en France. Principalement provenant de renouvelables » (Reddit, fil de 2023)

### 3.3 Employeur — 5 verts, dont 1 d'invité (indicatif)

- « EDF/Engie ils sont plutot carrés sur les embauches » (Reddit, fil de janvier 2026)
- « ENGIE Bioz étant un des leaders du marché, faire ton alternance chez eux c'est t'assurer une ligne en or sur le CV. » (Reddit, fil de juin 2026)

### 3.4 Relation client — 4 verts (indicatif)

Le contrepoint, rare, des tensions du § 2.1 : 4 verts pour 51 rouges sur le même thème.

- « Et franchement le service client est vraiment bien chez ENGIE » (Reddit, fil de septembre 2025)
- « Chez Engie on peut ajuster librement l'acompte mensuel au besoin via le site web. » (Reddit, Belgique, fil d'août 2026)

### 3.5 Sponsoring — 3 verts, tous d'invités à Roland-Garros (indicatif)

- « Merci à ENGIE pour l'invitation et pour cette immersion au cœur d'un tournoi » (Instagram, juin 2026)
- « Merci à la #fondationengie pour les invitations ! » (TikTok, mai 2026)

### Ce que cela suggère

- **Aucun point fort n'est installé.** Le vert est une suite d'expériences individuelles (un bon prix, un technicien efficace), sans thème récurrent qui porterait la marque.
- **L'argument « producteur d'énergies renouvelables » est celui qui pourrait relier ENGIE à Roland-Garros.** Il n'apparaît que dans 5 messages verts, tous hors du contexte du tournoi.
- **Le seul vert lié au sport vient de l'hospitalité.** Les invités remercient pour une expérience, sans dire ce qu'ENGIE fait pour le tournoi. Un seul évoque vaguement « un avenir durable ».

## 4. L'effet Roland-Garros (indicateur de H1)

### Constat

| Indicateur | Cercle 2 — pendant RG | Cercle 3 — année | Source |
|---|---|---|---|
| Messages collectés | 518 | 2 466 | items.csv, collector=listening |
| Dont messages qui citent ENGIE | 52 (10,0 %) | 1 097 (44,5 %) | idem |
| Messages des hashtags #rolandgarros et #rg2026 qui citent ENGIE | 0 sur 84 | — | idem, query ∈ {#rolandgarros, #rg2026} |
| Messages pertinents parmi les codés | 31 sur 38 (81,6 %) | 663 sur 929 (71,4 %) | codes×items, écoute |
| Pertinents émis par des tiers indépendants | 2 (6,5 %), dont 0 sur RG | 292 (44,0 %) | codes×items, pertinents |
| Pertinents émis par la marque, l'écosystème, des contenus sponsorisés ou des salariés | 6 (19,4 %) | 297 (44,8 %) | idem |
| Pertinents émis par des invités d'ENGIE | 3 (9,7 %) | 2 (0,3 %) | idem |
| Pertinents où ENGIE n'est qu'un nom (signature de série, nom de tournoi) | 21 (67,7 %) | ENGIE cité en passant : 48 (7,2 %, borne basse d'après les notes des codeurs) | idem |
| Pertinents qui relient ENGIE à l'énergie ou à l'environnement au tournoi | 6, dont 0 de tiers | — | idem, recherche par mots-clés |
| Tonalité nette, vue (b) | +29,0 pts (n=31) | +23,4 pts (n=663) | idem |
| Tonalité nette, vue (a) | n=5, indicatif : 3 positifs (invités), 0 négatif | −29,9 pts (n=294) | idem |
| Rouge, vue (b) | 0 | 162 (24,4 %) | idem |
| Vert, vue (b) | 3 (9,7 %), tous d'invités | 30 (4,5 %) | idem |
| Messages de l'année qui évoquent RG ou le tennis | — | 1 sur 663 (post d'un salarié) | idem |
| Voix des publics datées pendant la fenêtre RG (11 mai – 14 juin) | — | 5, dont 4 rouges : prix (2), relation client, emploi, politique ; aucun sur RG | codes×items, vue a, cercle 3 |

- **La série « From Paris, with Clay by ENGIE » est presque toute la présence d'ENGIE dans la conversation RG.** Elle est publiée sur les comptes de Roland-Garros. 34 des 52 messages du cercle 2 qui citent ENGIE en sont des épisodes (65,4 %) : 20 posts Instagram et TikTok codés, et 14 vidéos YouTube non codées. Tous les posts codés sont neutres. ENGIE n'y apparaît que comme signature (données : items.csv, collector=listening, cercle 2, n=52).
- **Les 9 messages positifs du cercle 2 viennent tous du cercle de la marque** : 3 invités, 2 salariés, 1 post d'ENGIE Entreprises et Collectivités, 2 créateurs en partenariat rémunéré, 1 post du compte Roland-Garros sur le stand en balles recyclées (données : codes×items, cercle 2, tonalite=positive, n=9).
- **Les 7 messages du cercle 2 jugés hors sujet** sont des commentaires Reddit où « engie » désigne un personnage de jeu vidéo (données : codes×items, cercle 2, pertinence=hors_sujet, n=7).

### Ce que cela suggère

- **H1 est confirmée, de façon indicative : la visibilité ne se transforme pas en conversation de considération.** Pendant le tournoi, ENGIE est visible : signature de série, stand, loges, invitations. Mais aucun tiers indépendant ne parle d'ENGIE à Roland-Garros dans l'échantillon. Et le partenariat ne déborde pas sur la conversation de l'année (1 message sur 663).
- **H0 est cohérente avec ces données.** Aucun tiers ne relie ENGIE à l'énergie du tournoi. Les 6 messages qui le font viennent de la marque, de son écosystème, de créateurs rémunérés ou d'un invité. Sous les posts RG d'ENGIE et de ses salariés, 7 commentaires sur 214 seulement font ce lien (3,3 %, § 1).
- **Le partenariat ne protège pas la marque.** Pendant la fenêtre du tournoi, les rares voix des publics datées parlent de prix et de relation client, comme le reste de l'année.
- Ces conclusions reposent sur 31 messages pertinents au cercle 2 et 5 voix des publics : elles indiquent une direction, pas une mesure précise.

## 5. Thèmes émergents

**Méthode.** BERTopic n'a pas pu être utilisé : `data/analysis/topics_listening.csv` n'existe pas et le module n'est pas installé. À la place, on a relu les messages codés `autre` et les notes des codeurs, puis recherché les sujets par mots-clés (expressions en annexe C). Les comptages ci-dessous sont donc approximatifs.

| Sujet | Messages pertinents | Période | Émetteurs | Couleur | Code actuel dans la grille |
|---|---|---|---|---|---|
| Fuites de données, dont celle d'octobre 2026 via l'outil d'un partenaire commercial (9 messages) | 10 | 9 en octobre et novembre 2026, 1 en janvier 2026 (autre fuite, chez un prestataire) | médias 9, tiers 1 | 10 rouges | relation_client 9, autre 1 |
| Usurpation du nom ENGIE (faux conseillers, faux techniciens, démarcheurs douteux) — recoupe en partie la ligne précédente | 15 | 7 en octobre et novembre 2026, 5 de décembre 2025 à septembre 2026, 3 plus anciens | tiers 10, médias 5 | 12 rouges | relation_client 14 |
| Parrainage rémunéré (codes et liens de parrainage) | 41 | 18 en novembre 2026 | particuliers parrains | 41 neutres, 34 de tonalité positive | prix_factures 34 |
| Rachat du parc nucléaire belge par l'État | 41 | 14 en avril 2026, 11 en octobre et novembre | tiers 18, médias 15, autres 8 | 7 rouges, 2 verts, 32 neutres (couleur v2.1) | mix_nucleaire_gaz 32 |
| Programme de LFI (renationalisation d'ENGIE) | 13 | 8 en novembre 2026 | tiers 8, médias 5 | 12 neutres, 1 rouge | politique |
| Plainte européenne pour greenwashing (BEUC et associations nationales) | 5 | tous le 16 juin 2026 | associations de consommateurs | 5 rouges | rse_greenwashing 5 |
| « Élu Service Client de l'Année » | 7 | 5 en novembre 2026 | marque, salariés et contenus sponsorisés 6, tiers 1 | 1 rouge | relation_client |
| Série « From Paris, with Clay by ENGIE » | 20 codés, et 14 vidéos YouTube non codées | mai et juin 2026 | compte Roland-Garros | neutre | sponsoring_evenements |
| Sponsoring culturel (Star Academy, festivals) | 7 et 5 | été et automne 2026 | surtout la marque | neutre | sponsoring_evenements |

(données : codes×items, pertinents, n=694, recherche par mots-clés)

Le parrainage est très répétitif : 41 messages pour 17 codes distincts, dont un code publié 15 fois (données : idem, n=41). Pour la fuite de données, un compte d'information conseille : « Un conseiller Engie t'appelle avec ton vrai numéro de contrat ? Raccroche quand même. » (Instagram, novembre 2026).

**Propositions pour la grille de codage**

1. **Ajouter une dimension `emetteur`** (marque, écosystème, sponsorisé ou parrainage, invité, média, salarié, tiers). La règle v2.1 et la vue « voix des publics » deviendraient reproductibles sans liste manuelle (annexe A).
2. **Ajouter un thème `securite_fraude`** pour la fuite de données, l'usurpation, le faux démarchage et l'hameçonnage. Ce sujet est aujourd'hui dilué dans `relation_client`, qu'il gonfle.
3. **Ajouter un champ `pays`** (France, Belgique, autre). Le corpus est international, et le nucléaire belge ou les acomptes bruxellois ne disent rien du marché français.
4. **Pas de nouveau thème pour le nucléaire belge ni pour le programme de LFI.** Ils sont couverts par `mix_nucleaire_gaz` et `politique`. Un sous-code facultatif aiderait le volet IV.
5. **En option, scinder `sponsoring_evenements`** en sport et culture (Star Academy, festivals) : ENGIE multiplie les partenariats culturels.

## Pour 2027

Ces pistes découlent directement des constats ci-dessus.

1. **Mesurer RG 2027 sur la voix des tiers, pas sur le volume ni la tonalité globale**, que la communication de la marque gonfle. Deux indicateurs simples : les messages de tiers indépendants qui citent ENGIE à RG (2026 : 0 sur 31 pertinents) et ceux qui relient ENGIE à l'énergie du tournoi (2026 : 0).
2. **Ne pas promettre « l'électricité verte » sans preuve.** La plainte pour greenwashing et l'ironie sur l'intermittence montrent que l'allégation générique est attaquable. Il faut des preuves vérifiables : origine de l'électricité, garanties d'origine expliquées, chiffres du site.
3. **Donner du contenu aux invités et aux tiers.** Les seuls verts liés au tournoi viennent d'invités qui remercient pour l'hospitalité. Leur fournir un élément concret à partager sur le rôle énergétique d'ENGIE est la voie la plus courte vers une conversation de tiers.
4. **Donner un angle énergie à la série « From Paris, with Clay ».** Elle porte la visibilité RG, mais ENGIE n'y est qu'une signature.
5. **Préparer la modération Facebook.** Une seule vidéo a concentré 19 commentaires rouges, en majorité des moqueries de la personne filmée.
6. **Traiter la relation client et la sécurité avant d'amplifier.** Fuite de données, usurpations et contrats non souscrits pèsent sur la conversation de fin 2026. Une campagne de visibilité qui coïncide avec un pic de plaintes risque d'attirer des réponses rouges.
7. **Surveiller avec le volet IV le débat sur la renationalisation**, sans prendre position. Il est encore informatif (12 messages neutres sur 13), mais la présidentielle 2027 précède de peu le tournoi.
8. **Corriger le dispositif d'écoute avant 2027** :
   - coder les vidéos YouTube qui n'ont qu'un titre ;
   - harmoniser les lots 009 et 010 selon la règle v2.1, par le codeur et la CLI ;
   - ajouter `emetteur`, `securite_fraude` et `pays` à la grille.

## Limites

- **Échantillon.**
  - 694 messages pertinents, dont 299 voix des publics. Reddit en fournit 84,3 % (252 sur 299) : la vue (a) reflète surtout des forums d'entraide, dont une partie belge, roumaine ou australienne.
  - Le cercle 2 ne compte que 31 messages pertinents et 5 voix des publics : tous ses sous-détails sont indicatifs.
  - Les messages ne sont pas pondérés par leur audience (vues, likes).
- **Index Google limité à un an.** X, LinkedIn et Instagram (reels et hashtags) passent par l'index de Google : on n'en voit qu'un échantillon, biaisé vers le récent. Les messages pertinents passent de 21 à 44 par mois entre décembre 2025 et avril 2026, puis de 68 à 115 entre septembre et novembre 2026 (données : codes×items, pertinents, n=694).
- **Plateformes invisibles.**
  - Facebook n'est pas écouté (seulement les commentaires sous les posts ENGIE).
  - Threads : 11 messages collectés, aucun ne cite ENGIE.
  - Les groupes privés, messageries, avis clients (Google, Trustpilot) et forums de consommateurs hors Reddit ne sont pas couverts.
  - YouTube est presque absent du corpus codé : 180 vidéos qui citent ENGIE dans leur titre n'ont pas été exportées au codage, faute de texte.
- **Dates.**
  - Les 418 commentaires Reddit n'ont pas de date. On utilise la date estimée du fil (annexe B).
  - 111 messages pertinents du cercle 3 sortent ainsi de la fenêtre annuelle : 103 avant décembre 2025, 8 après novembre 2026. Ils sont gardés selon la définition des cercles par requête.
  - Restreinte à la fenêtre, la vue (a) du cercle 3 donne le même résultat : 45,5 % de rouge, n=191. Ce chiffre dépend un peu de la façon d'extrapoler les dates hors de la plage de calibrage : le vérificateur obtient 44,4 % sur 198 messages, et 15 rouges en novembre 2026 au lieu de 14.
- **Attribution des cercles par requête.** 9 messages trouvés à la fois par une requête du cercle 2 et une du cercle 3 portent la dernière requête (cercle 3), dont 2 codés (lecture de `data/processed/items_listening.jsonl`). Côté Reddit, les requêtes du cercle 2 ramènent surtout des homonymes issus du jeu vidéo.
- **Accord de codage** (annexe C).
  - Les accords cumulés de l'écoute dépassent tous 80 %. Mais quatre dimensions ont un lot sous le seuil : tonalité, thème et locuteur dans le lot 009, couleur dans le lot 010. Elles sont donc indicatives pour ces lots.
  - Le thème cumulé est à la limite (80,5 %).
  - Le désaccord sur la couleur du lot 010 correspond aux messages de marque codés verts, que l'analyse neutralise.
  - Dans les commentaires, le thème cumulé est sous le seuil (79,6 %).
- **Classement des émetteurs.** Il est fait par un seul analyste, sans double codage, sur la lecture des 287 messages hors Reddit et des 31 messages Reddit non « particulier ». Le détail message par message est conservé pour contrôle dans `data/coding/emetteurs_volet2.csv`, hors livrable : 618 des 694 messages viennent d'auteurs non publics, que leur identifiant suffirait à retrouver.
- **Doublons.** 35 des 694 messages pertinents ont les mêmes 120 premiers caractères qu'un autre message : parrainages répétés, reprises de médias. 1 seul doublon dans la vue (a). Les doublons n'ont pas été retirés.

## Annexe A — Classement des émetteurs et règle v2.1

Fichiers d'entrée : codes×items, écoute pertinente (n=694). Règles appliquées dans l'ordre :

1. `locuteur` ∈ {media, salarie, politique} → émetteur = ce locuteur (exclu de la vue a).
2. → `sponsorise` (61 messages), dans l'un de ces cas :
   - message marqué `is_paid_partnership` dans items.csv (5 messages, dont 2 TikTok d'abord classés « invités » : un vlog au tournoi et une visite de site de méthanisation) ;
   - code ou lien de parrainage dans le texte (41) ;
   - note de codeur mentionnant un parrainage ou une collaboration ;
   - sur Reddit, note « couleur harmonisée v2.1 » ;
   - hors Reddit, mention « collaboration commerciale », offre de parrainage ou hashtag de campagne #JAgisAvecENGIE.
3. Reddit → `tiers`. Les 31 messages Reddit non « particulier » ont été relus : aucun n'est un message de marque.
4. Hors Reddit, 42 messages lus un par un sont retenus comme **tiers** : associations de consommateurs, clients mécontents sur TikTok, passionnés d'éoliennes, commentateurs du nucléaire belge, comptes réduits à des hashtags.
5. 5 messages sont classés **invités** : personnes qui remercient ENGIE pour une invitation au tournoi (3) ou la visite d'un site (2), sans marque de partenariat rémunéré.
6. Tous les autres messages hors Reddit sont des messages de marque ou d'écosystème : comptes ENGIE, filiales, dirigeants, partenaires, clients BtoB annonçant un contrat, prestataires, bénéficiaires de mécénat, compte Roland-Garros.

**Vue (a)** : émetteur ∈ {tiers, invité} (299 messages). **Règle v2.1 dans la vue (b)** : les messages de marque, d'écosystème, sponsorisés ou partenaires codés `vert` passent en `neutre`, ainsi que deux relais médias d'annonces (résultats financiers d'ENGIE, nominations chez ENGIE Espagne). Cela concerne 29 messages : 27 du lot 010, 1 du lot 009, 1 du lot 008.

**Annexe livrée** : `rapports/annexes/volet2_emetteurs.csv`, effectifs seulement (45 lignes, 694 messages au total). Colonnes : `emetteur` (tiers, invite, marque, marque_ecosysteme, partenaire, sponsorise, media, salarie, politique), `plateforme`, `auteur` (public ou non public), `regle` (règle appliquée, ou « lecture du message par l'analyste », avec la mention « compté neutre (règle v2.1) » pour les 29 messages reclassés), `n`. Elle ne contient aucun identifiant de message. La vue (a) correspond à `emetteur` ∈ {tiers, invite}.

**Fichier de contrôle, hors livrable** : `data/coding/emetteurs_volet2.csv` (694 lignes, une par message : `item_id`, `emetteur`, `motif`). Il reste dans les données de travail, car 618 messages viennent d'auteurs non publics que leur identifiant permettrait de retrouver.

## Annexe B — Dates des commentaires Reddit

Les identifiants des posts Reddit sont des nombres en base 36 qui croissent avec le temps. Sur les 719 posts Reddit datés du corpus, l'interpolation entre identifiant et date reproduit la date réelle à moins d'une minute près (validation par exclusion successive de chaque post). Chaque commentaire reçoit la date de son fil, lue dans l'URL, par interpolation, ou par extrapolation linéaire hors de la plage décembre 2025 – novembre 2026. Un commentaire est postérieur à son fil. Les identifiants des commentaires suivent ceux des fils (corrélation de rang de 0,996) : la plupart des commentaires sont donc proches de la date du fil. 103 commentaires pertinents appartiennent à des fils de 2022 à novembre 2025 : la recherche Reddit limitée à « l'année » ne semble pas filtrer les commentaires anciens.

## Annexe C — Accord de codage et mots-clés

**Accord entre codeurs** (données : `data/analysis/accord_codage.csv`)

| Dimension | Écoute, lots 007–010 (n=87) | Lot sous le seuil de 80 % (écoute) | Commentaires, lots 001–006 (n=103) |
|---|---|---|---|
| couleur | 90,8 % | lot 010 : 78,9 % (κ=0,42) | 99,0 % |
| pertinence | 89,7 % | — | 100 % |
| tonalité | 87,3 % | lot 009 : 71,4 % (κ=0,48) | 98,1 % |
| locuteur | 83,9 % | lot 009 : 76,2 % | 83,5 % (lots 003 et 005 sous le seuil) |
| thème | 80,5 % | lot 009 : 61,9 % | 79,6 % (lots 003 et 004 sous le seuil) |
| rôle d'engagement | — | — | 92,2 % |

**Mots-clés des thèmes émergents** (insensibles à la casse) :

- fuite de données : `fuite de donn|data breach|cyberattaque|hackers` ;
- usurpation : `faux (conseiller|technicien)|pseudo technicien|se présent… comme|usurp|badge bidon|se disant`, plus les notes de codeurs « usurp », « frauduleux », « authenticit » ;
- parrainage : `code (de )?parrain|referral-code|code promo|lien de parrain|mon parrainage|parraiange|offre de parrainage|parrainage engie|parrainage 100|en tant que parrain|code parrain` ;
- nucléaire belge : `belg|bruxelles|brussel|wallon|luminus|electrabel|sibelga|doel|tihange|de wever|kerncentr`, combiné avec `nucl|kern|doel|tihange|réacteur|reactor` ;
- programme de LFI : `renationalis|insoumise|LFI|mélenchon` ;
- plainte pour greenwashing : lecture des 5 messages `rse_greenwashing` publiés le 16 juin 2026 (posts d'associations de consommateurs) ;
- « Élu Service Client de l'Année » : `service client de l'ann|customer service of the year|élu service client` ;
- lien avec Roland-Garros : `roland[- ]?garros|rolandgarros|#rg20|tennis|terre battue|chatrier` ;
- lien avec l'énergie : `énergie|électricité|renouvelable|verte|solaire|co2|décarbon|recycl|borne|ruche`.

## Réponse courte

- **Couleur générale.** Côté publics, la conversation est **plutôt négative et sensible** : 47,2 % de rouge, 10,0 % de vert, tonalité nette de −28,4 points (n=299). Elle ne paraît neutre-positive (+23,6 points, n=694) que parce que 38,5 % des messages viennent de la marque et de son écosystème.
- **Trois tensions principales** (vue a, rouge, n=141) :
  1. relation client (51 rouges : démarchage et usurpation, contrats non souscrits, facturation) ;
  2. prix et factures (42) ;
  3. greenwashing (16, indicatif), avec la plainte des associations de consommateurs en juin 2026.
- **Trois points forts, tous indicatifs** (vue a, vert, n=30) :
  1. prix bloqués et offres compétitives (8) ;
  2. producteur d'énergies renouvelables et de batteries (5, dont 1 d'invité) ;
  3. employeur sérieux (5, dont 1 d'invité).
- **Effet Roland-Garros.** Nul chez les tiers : 0 message de tiers indépendant sur ENGIE à RG parmi les 31 pertinents du cercle 2. 21 de ces 31 messages ne citent ENGIE que comme signature. 1 message sur 663 évoque RG dans la conversation de l'année. Cela confirme H1, de façon indicative.
