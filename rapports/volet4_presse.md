# Volet IV — Presse et présidentielle 2027

_Données presse arrêtées au 2026-12-01 (corpus Google News) · recherche web au 2026-12-08 · sources : voir chaque tableau et la section « Sources »_

_Version des données : commit `d5ac852` du dépôt (8 décembre 2026). Les chiffres de ce rapport sont ceux de cette version ; les tables recalculées depuis (pré-étiquetage par mots entiers et pseudonymisation renforcée, 9 décembre 2026) peuvent différer sur le pré-étiquetage._

Corpus : 13 259 articles Google News, 1er décembre 2025 – 1er décembre 2026, 6 thèmes et 23 requêtes
(`config/requetes.yaml`, section `presse`). Après dédoublonnage par titre normalisé + média : 13 244 articles,
1 426 médias (données : data/processed/items_press.jsonl, dédoublonné titre+média, n=13 244). Normalisation
des titres : apostrophes typographiques (’) converties en ' avant le retrait des accents, puis minuscules et
ponctuation remplacée par des espaces. Pas de texte
intégral ni de lien réel (liens Google masqués). Aucune donnée GDELT : `presse_gdelt_timelines.csv` est vide
(données : data/analysis/presse_gdelt_timelines.csv, n=0). Les articles clés des pics et de chaque tendance
ont été ouverts sur le web ; les pages ouvertes sont citées en lien.

## En bref

1. **ENGIE × Roland-Garros est invisible dans la presse.** 2 titres sur 13 244 citent ENGIE et Roland-Garros,
   et aucun ne parle du partenariat (deux tournois « Engie Open » du circuit féminin)
   (données : data/processed/items_press.jsonl, titre contient « engie » et « roland|garros », n=2/13 244).
2. **ENGIE est un sujet financier et de transformation, ponctué d'incidents grand public.** Sur 746 titres
   citant ENGIE, 17,8 % (133) relèvent de la Bourse et des résultats, 12,2 % (91) d'incidents d'image
   (cyberattaque, greenwashing, rappel de thermostats, démarchage), 3,2 % (24) du sport
   (données : data/processed/items_press.jsonl, titre contient « engie », hors sources ENGIE, n=746).
3. **2026 est l'année de la crise énergétique** (guerre en Iran, détroit d'Ormuz, mars–juin) **et de la PPE3**
   (décret du 12 février 2026) : prix, souveraineté et électrification dominent la couverture.
4. **Les énergéticiens et l'État actionnaire sont entrés dans la campagne** : renationalisation d'ENGIE (LFI),
   pôle public avec ENGIE et TotalEnergies (PCF), prix fondés sur les coûts français (RN et d'autres), sortie du
   marché européen (plusieurs candidats). Présidentielle les 18 avril et 2 mai 2027 : Roland-Garros 2027 suivra
   le second tour de quelques semaines.
5. **37 candidats déclarés au 8 décembre 2026** ; une position énergie publique a été trouvée pour 20 d'entre eux,
   aucune pour 17 (même protocole et même règle de sources pour tous).

## Grandes tendances

### Volumes et pics (constat)

**Volume mensuel par thème** (données : data/analysis/presse_volumes.csv, articles bruts ; l'écart avec le
dédoublonnage titre+média est de 0 à 2 articles par case, n=13 259)

| Mois | Transition | Renouvelables | Tennis | ENGIE | Concurrents | Présidentielle |
|---|---|---|---|---|---|---|
| 2025-12 | 197 | 197 | 137 | 102 | 90 | 171 |
| 2026-01 | 201 | 225 | 174 | 96 | 98 | 196 |
| 2026-02 | **273** | 216 | 164 | 105 | 88 | 165 |
| 2026-03 | 192 | 228 | 141 | 139 | 94 | 215 |
| 2026-04 | 213 | 243 | 207 | 133 | 92 | 197 |
| 2026-05 | 195 | 253 | 232 | 117 | 83 | 175 |
| 2026-06 | 201 | 274 | **253** | 91 | 109 | 179 |
| 2026-07 | 219 | 294 | 180 | 127 | 128 | 200 |
| 2026-08 | 169 | 240 | 218 | 88 | 80 | 188 |
| 2026-09 | 228 | 326 | 216 | 136 | 142 | 199 |
| 2026-10 | 233 | 336 | 215 | 130 | 131 | 225 |
| 2026-11 | 234 | **339** | 246 | 127 | **185** | **302** |

Attention : Google News plafonne vers 100 articles par requête et par mois. 44 couples requête × mois sur 269
atteignent 90 articles ou plus (dont 12 sur 12 pour « transition énergétique »)
(données : data/processed/items_press.jsonl, dédoublonné titre+média par requête, n=269 couples). Les volumes
sont donc des minima ; les pics se lisent **à l'intérieur** d'une requête, contre sa médiane hebdomadaire.

**Pics hebdomadaires et ce qui les explique** (données : data/processed/items_press.jsonl, query=…, semaine
du lundi, dédoublonné titre+média ; objet du pic vérifié sur la page ouverte indiquée)

| Requête | Semaine | Articles | Médiane hebdo | Objet du pic |
|---|---|---|---|---|
| programmation pluriannuelle de l'énergie | 2026-02-09 | 55 | 5 | Décret PPE3 publié le 13/02 ([Maire-info](https://www.maire-info.com/energie/la-programmation-pluriannuelle-de-lenergie-enfin-publiee-le-soutien-aux-energies-renouvelables-maintenu-art26-30480)) |
| ENGIE | 2026-02-23 | 43 | 14 | Rachat de UK Power Networks, résultats annuels ([Enerdata](https://www.enerdata.net/publications/daily-energy-news/french-engie-acquires-uk-power-networks-eur12bn-deal-uk.html)) |
| ENGIE | 2026-04-27 | 41 | 14 | Belgique : négociations pour reprendre le nucléaire d'ENGIE ([AFP / Connaissance des Énergies](https://www.connaissancedesenergies.org/afp/la-belgique-veut-prendre-le-controle-de-ses-centrales-nucleaires-va-negocier-avec-engie-260430)) |
| transition énergétique | 2026-04-20 | 59 | 22 | Crise d'Ormuz, plan d'électrification ([dossier de presse Bercy](https://www.ecologie.gouv.fr/sites/default/files/documents/20260423_DP_PLanElectrification.pdf)) |
| Roland-Garros 2026 | 2026-05-25 / 06-01 | 90 / 100 | 14 | Tournoi (2e semaine, finales) — titres du corpus |
| présidentielle 2027 énergie | 2026-08-24 | 38 | 11 | 1er débat des candidats, organisé par le Medef au stade Roland-Garros ([Euronews](https://fr.euronews.com/2026/08/28/presidentielle-de-2027-a-roland-garros-les-candidats-croisent-le-fer-sur-leconomie)) |
| présidentielle 2027 prix de l'électricité | 2026-10-05 | 32 | 7 | Annonce du Premier ministre (07/10) : pas de hausse de l'électricité cet hiver ([AFP / Connaissance des Énergies](https://www.connaissancedesenergies.org/afp/tarifs-de-lelectricite-pour-les-particuliers-stables-jusqua-la-fin-de-lhiver-selon-le-pdg-dedf-261107)) |
| stockage batteries électricité | 2026-07-20 | 32 | 11 | Tunisie : la STEG autorise les batteries domestiques (presse tunisienne, titres du corpus) |
| TotalEnergies sponsoring | 2026-11-09 | 19 | 2 | Xefi remplace TotalEnergies dans le cyclisme ([Cyclingnews](https://www.cyclingnews.com/pro-cycling/teams-riders/totalenergies-becomes-xefi-as-new-title-sponsor-steps-in-to-save-french-team/)) |
| TotalEnergies partenariat | 2026-11-16 | 32 | 9 | TotalEnergies sponsor-titre de l'équipe féminine FDJ United ([Escape Collective](https://escapecollective.com/totalenergies-becomes-title-sponsor-of-vollerings-fdj-united-suez-squad/)) |

**Familles de mots dans les titres, par mois** (données : data/processed/items_press.jsonl, tous thèmes,
dédoublonné titre+média, recherche par mots-clés dans le titre, n=13 244)

| Famille | Déc. | Janv. | Fév. | Mars | Avr. | Mai | Juin | Juil. | Août | Sept. | Oct. | Nov. | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Iran / Ormuz / Moyen-Orient | 1 | 6 | 9 | **31** | **38** | 16 | 13 | 16 | 8 | 9 | 3 | 3 | 153 |
| « crise énergétique », « choc pétrolier » | 0 | 0 | 1 | 5 | **20** | 6 | 3 | 1 | 1 | 6 | 4 | 1 | 48 |
| PPE | 4 | 1 | **61** | 10 | 3 | 2 | 0 | 2 | 1 | 3 | 2 | 8 | 97 |
| Électrification | 4 | 2 | 7 | 5 | **25** | 12 | 7 | 14 | 3 | 10 | 17 | 7 | 113 |
| Stockage / batteries | 38 | 45 | 43 | 42 | 49 | 43 | 53 | 79 | 47 | 94 | **100** | 98 | 734 |
| Biométhane / méthanisation | 12 | 16 | 9 | 11 | 14 | 18 | 29 | 23 | 18 | 38 | **50** | **51** | 290 |
| Canicule / incendies | 9 | 2 | 0 | 1 | 0 | 7 | 19 | **30** | 14 | 3 | 4 | 2 | 91 |

Expressions recherchées dans le titre normalisé (sans accents, minuscules, ponctuation remplacée par des espaces),
expressions régulières : Iran `\biran|ormuz|moyen orient` ; crise `crise (energetique|de l energie|des energies|du gaz)|choc petrolier|choc energetique` ;
PPE `\bppe|programmation pluriannuelle` ; électrification `electrification` ; stockage `stockage|batterie` ;
biométhane `biomethane|methanisa|biogaz` ; canicule `canicule|chaleur extreme|incendie`. Le total inclut le
1er décembre 2026 (colonne non affichée, 0 à 3 titres).

### Tendance 1 — La crise énergétique de 2026 a remis le prix et la souveraineté au centre ; l'État répond par l'électrification

**Période** : mars → novembre 2026 (pic avril).

**On observe.** Les titres liés à l'Iran et au détroit d'Ormuz passent de 9 en février à 31 en mars et 38 en
avril 2026 ; « électrification » culmine à 25 titres en avril (données : data/processed/items_press.jsonl,
familles de mots ci-dessus, n=153 et n=113). Le directeur de l'AIE parle de « la plus grande crise de
l'histoire » ([RTÉ / Reuters, 21/04/2026](https://www.rte.ie/news/business/2026/0421/1569355-iran-war-causing-biggest-energy-crisis-in-history-iea/)).
En juillet, il appelle l'Europe à électrifier (voitures, pompes à chaleur, industrie) et note que 600 GW de
projets renouvelables ont été abandonnés faute de réseau ([Euronews, 10/07/2026](https://fr.euronews.com/my-europe/2026/07/10/energies-une-grave-erreur-de-croire-leurope-tiree-daffaire-dit-le-chef-de-laie-a-euronews)).
Le plan d'électrification d'avril 2026 vise 40 % de fossiles en 2030 (58 % en 2024), 1 million de pompes à
chaleur et la sortie du gaz dans la construction neuve ([dossier de presse, avril 2026](https://www.ecologie.gouv.fr/sites/default/files/documents/20260423_DP_PLanElectrification.pdf)).
Le 7 octobre, le Premier ministre annonce que l'électricité « ne devait pas augmenter cet hiver »
([AFP / Connaissance des Énergies, 07/11/2026](https://www.connaissancedesenergies.org/afp/tarifs-de-lelectricite-pour-les-particuliers-stables-jusqua-la-fin-de-lhiver-selon-le-pdg-dedf-261107)).
Le 25 septembre, ENGIE verse 75 € à 720 000 clients bénéficiaires du chèque énergie (54 M€), en citant la
volatilité des marchés ([MoneyVox](https://www.moneyvox.fr/energie/actualites/110527/cheque-energie-un-versement-exceptionnel-de-75-euros-pour-720-000-clients-engie)) ;
24 titres de 24 médias différents relaient l'annonce, dont 22 entre le 25 et le 28 septembre (données :
data/processed/items_press.jsonl, titre contient « engie » et « 75 euros|cheque energie|54 millions », n=24,
indicatif).

**Cela suggère** que la question « combien je paie et qui me protège » prime sur la question climatique pour le
grand public, et que l'électrification est devenue la réponse officielle. L'aide de 75 € est l'un des sujets
ENGIE les plus repris de l'année (24 médias), derrière le nucléaire belge (33 médias) et devant UK Power
Networks (16 médias) (données : data/processed/items_press.jsonl, titres ENGIE hors sources ENGIE, par motif :
`nucleaire|tihange|doel|electrabel|de wever` n=76, `uk power|ukpn|britannique|royaume uni` n=33, aide n=24).

**Pour 2027.** ENGIE : être lisible sur l'électrification concrète (pompes à chaleur, recharge, réseaux de
chaleur et de froid) plutôt que sur des promesses générales. Dispositif social RG 2027 : un message « énergie »
sera lu à l'aune des factures ; prévoir une réponse type aux commentaires sur les prix et des preuves
d'utilité (aides, conseils) plutôt qu'un discours de marque.

### Tendance 2 — La PPE3 installe une priorité au nucléaire et freine l'éolien terrestre et le solaire ; la filière renouvelable entre en campagne

**Période** : février 2026 (décret) → novembre 2026 (campagne).

**On observe.** Pic de 55 articles la semaine du 9 février contre une médiane de 5 (données :
data/processed/items_press.jsonl, query=« programmation pluriannuelle de l'énergie », n=55). Le décret est
publié le 13 février 2026 : 6 EPR2 (premier visé en 2038), priorité au renouvellement des parcs éoliens
terrestres existants avec deux appels d'offres de 800 MW par période, 15 GW d'éolien en mer en 2035
([Maire-info, 13/02/2026](https://www.maire-info.com/energie/la-programmation-pluriannuelle-de-lenergie-enfin-publiee-le-soutien-aux-energies-renouvelables-maintenu-art26-30480)).
Objectifs : 48 GW de solaire en 2030, 31 GW d'éolien terrestre en 2030, biométhane de 9 à 47–82 TWh en 2035,
clause de revoyure en 2027 ([Connaissance des Énergies, MAJ 26/02/2026](https://www.connaissancedesenergies.org/ppe-3-ce-que-contient-la-feuille-de-route-tant-attendue?sstc=u82381nl183411)).
La CRE salue la visibilité et demande un équilibre avec les finances publiques
([CRE, 12/02/2026](https://www.cre.fr/fileadmin/Documents/Communiques_de_presse/2026/260212_CP_CRE_PPE.pdf)).
En septembre, le SER propose un « bouclier énergétique universel » en vue de la présidentielle
([L'Info Durable, 24/09/2026](https://www.linfodurable.fr/presidentielle-la-filiere-renouvelable-lance-lidee-dun-bouclier-energetique-59104)).
Plusieurs candidats proposent d'abroger la PPE3 ou ses soutiens aux renouvelables (voir tableau présidentiel).

**Cela suggère** que la planification énergétique reste ouverte : la revoyure de 2027 tombe en pleine
alternance politique. Le solaire et l'éolien sont devenus des marqueurs politiques.

**Pour 2027.** ENGIE, lauréate en 2026 d'appels d'offres éolien terrestre (GreenUnivers, 07/07/2026, titre ;
Régions de France, 10/07/2026, titre), est exposée à la révision de la PPE. Dispositif social : éviter de faire de l'éolien ou du solaire le cœur du récit
RG en période électorale ; parler d'usages (électricité du tournoi, efficacité) plutôt que de technologies
devenues clivantes.

### Tendance 3 — Le centre de gravité des renouvelables se déplace vers le stockage, le biométhane, les réseaux et les data centers

**Période** : juillet → novembre 2026.

**On observe.** Titres « stockage / batteries » : 38 en décembre 2025, 94 à 100 par mois de septembre à
novembre 2026 ; « biométhane » : de 12 à 50–51 (données : data/processed/items_press.jsonl, familles de mots,
n=734 et n=290). ENGIE dépasse 10,7 GW de stockage en service ou en construction, dont 1,1 GW ajouté en Europe
en juillet-août ([communiqué ENGIE, 04/09/2026](https://en.newsroom.engie.com/news/engie-exceeds-10-gw-of-storage-capacity-worldwide-driven-by-summer-growth-in-bess-across-europe-72a2a-314df.html), source de la marque).
ENGIE et CMA CGM annoncent une unité de 100 GWh/an de biométhane au Havre pour 2029
([AFP / Connaissance des Énergies, 13/10/2026](https://www.connaissancedesenergies.org/afp/engie-veut-produire-du-biomethane-au-havre-pour-la-flotte-de-cma-cgm-261013)).
La PPE3 multiplie l'objectif de biométhane par 5 à 9 ([Connaissance des Énergies](https://www.connaissancedesenergies.org/ppe-3-ce-que-contient-la-feuille-de-route-tant-attendue?sstc=u82381nl183411)).
L'AIE pointe le réseau comme goulet d'étranglement ([Euronews, 10/07/2026](https://fr.euronews.com/my-europe/2026/07/10/energies-une-grave-erreur-de-croire-leurope-tiree-daffaire-dit-le-chef-de-laie-a-euronews)).
ENGIE signe aussi un protocole avec Google pour un data center près de Châteauroux (7 titres, 7 médias, 13–16/11/2026 ;
données : data/processed/items_press.jsonl, titre contient « engie » et « google|chateauroux », un titre hors sujet
du 30/04 retiré, n=7, indicatif).
Le pic « stockage » de juillet vient surtout de la presse tunisienne (titres du corpus) : la tendance est
francophone, pas seulement française.

**Cela suggère** que la presse spécialisée valorise désormais la flexibilité (batteries, gaz renouvelable,
réseaux) plus que la seule production. C'est le terrain où ENGIE a le plus d'actualité positive.

**Pour 2027.** ENGIE : ces sujets sont moins clivants que l'éolien et le solaire et parlent aux décideurs BtoB
(H3). Dispositif social : un contenu BtoB « comment on alimente et on stabilise un grand événement » (stockage,
pilotage, réseau) est plus défendable qu'un message général sur la transition.

### Tendance 4 — ENGIE : une couverture dominée par la finance et la transformation, ponctuée d'incidents grand public

**Période** : décembre 2025 → novembre 2026.

**On observe.** Voir la section « ENGIE dans la presse ». Les deux plus gros pics ENGIE sont le rachat de
UK Power Networks (10,5 Md£, environ 12 Md€, 8,5 millions de clients ; [Enerdata, 27/02/2026](https://www.enerdata.net/publications/daily-energy-news/french-engie-acquires-uk-power-networks-eur12bn-deal-uk.html))
et l'ouverture de négociations exclusives avec l'État belge sur les sept réacteurs
([AFP / Connaissance des Énergies, 30/04/2026](https://www.connaissancedesenergies.org/afp/la-belgique-veut-prendre-le-controle-de-ses-centrales-nucleaires-va-negocier-avec-engie-260430)) ;
l'échéance a été repoussée au 12 décembre 2026 (titres du corpus, 04/11/2026). En face, des incidents grand
public : fuite de données via un outil de partenaires commerciaux (noms, contrats, références PDL/PCE ;
[Le Monde Informatique, 29/10/2026](https://www.lemondeinformatique.fr/actualites/lire-une-cyberattaque-expose-les-donnees-personnelles-de-clients-d-engie-100888.html)),
assignation par la CLCV pour les offres « gaz vert » devant le tribunal de Nanterre
([Économie Matin, 16/09/2026](https://www.economiematin.fr/engie-assignee-justice-gaz-vert)).

**Cela suggère** qu'ENGIE est connue des lecteurs financiers comme un groupe en transformation réussie, mais
que le grand public la rencontre surtout par la facture, le démarchage et les incidents.

**Pour 2027.** Dispositif social : s'attendre, sous les posts RG, à des commentaires sur la fuite de données,
les faux conseillers et le « gaz vert » ; préparer la modération et des réponses factuelles. Les contenus RG
gagneraient à relier le tournoi à un bénéfice client concret plutôt qu'à l'image du groupe.

### Tendance 5 — Les énergéticiens et l'État actionnaire deviennent un sujet de campagne

**Période** : avril → novembre 2026.

**On observe.** Le programme LFI publié le 6 novembre 2026 prévoit un pôle public de l'énergie « en
renationalisant Engie » ; l'État détient 22,64 % du capital ([L'Essentiel de l'Éco, 26/11/2026](https://lessentieldeleco.fr/9789-nationalisations-la-liste-des-entreprises-visees-par-le-programme-de-melenchon/)).
Un document du PCF prévoit « TotalEnergies et Engie nationalisés aux côtés d'EDF dans un pôle public »
([PCF, lettre aux énergéticiens, non datée](https://assets.nationbuilder.com/pcf/pages/44148/attachments/original/1789976303/lettre_aux_energeticiens.pdf)).
D'autres candidats proposent des prix fondés sur les coûts de production français, une baisse de la TVA ou la
sortie du marché européen ([Selectra, 17/11/2026](https://selectra.info/energie/actualites/marche/presidentielle-2027-facture-electricite-candidats) ;
tableau présidentiel). La directrice générale d'ENGIE s'est exprimée publiquement deux fois : en avril contre
des idées du RN jugées « mauvaises pour la France » ([AFP / Connaissance des Énergies, 21/04/2026](https://www.connaissancedesenergies.org/afp/la-dirigeante-dengie-denonce-des-idees-du-rn-mauvaises-pour-la-france-260421)),
en novembre contre la renationalisation proposée par LFI ([Reuters / Euronext, 18/11/2026](https://live.euronext.com/en/financial-news/frances-engie-chief-rejects-nationalisation-call-presidential-hopeful-melenchon)).
Le « tarif agent » des salariés d'EDF et d'ENGIE a donné lieu à une grève en septembre (titres du corpus, n=3, indicatif).

**Cela suggère** qu'ENGIE n'est plus seulement commentée comme entreprise, mais comme objet de programme. Toute
prise de parole de la marque pendant la campagne peut être lue comme une position politique.

**Pour 2027.** ENGIE : préparer des messages valables dans tous les scénarios (voir « Présidentielle 2027 »).
Dispositif social : aucune prise de position, aucun contenu sur les prix réglementés ou l'actionnariat pendant
la campagne ; consignes écrites pour les créateurs partenaires (ne pas commenter les programmes).

### Tendance 6 — Sponsoring sportif des énergéticiens : recentrage, contrats longs et exigence de cohérence

**Période** : juillet → novembre 2026.

**On observe.** EDF devient partenaire fondateur et fournisseur officiel d'électricité bas carbone des Jeux
d'hiver Alpes 2030 ([EDF, 02/07/2026](https://www.edf.fr/groupe-edf/espaces-dedies/journalistes/tous-les-communiques-de-presse/edf-devient-fournisseur-officiel-d-electricite-bas-carbone-et-partenaire-fondateur-des-jeux-olympiques-et-paralympiques-d-hiver-alpes-2030), source de la marque).
TotalEnergies quitte le sponsoring-titre de l'équipe cycliste vendéenne, reprise par Xefi pour 3 ans
([Cyclingnews, 11/2026](https://www.cyclingnews.com/pro-cycling/teams-riders/totalenergies-becomes-xefi-as-new-title-sponsor-steps-in-to-save-french-team/)),
et devient sponsor-titre de l'équipe féminine FDJ United pour 5 ans à partir de 2027
([Escape Collective, 16/11/2026](https://escapecollective.com/totalenergies-becomes-title-sponsor-of-vollerings-fdj-united-suez-squad/)).
Le gouvernement demande à EDF de mettre fin, fin 2026, à une prime CEE pour l'achat de voitures BYD
([Clubic, 17/09/2026](https://www.clubic.com/actualite-630226-edf-somme-par-le-gouvernement-de-rompre-avec-byd-ce-que-cela-change.html)).
La candidature de Teddy Riner conduit des partenaires à suspendre leur collaboration
([Sud Radio / AFP, 18/11/2026](https://www.sudradio.fr/sport-rugby/sport/candidature-de-teddy-riner-jusquou-est-ce-tenable-pour-ses-sponsors)).
Dans la requête « EDF sponsoring », 67 titres sur 140 parlent en fait de l'équipe de France de football
(« EdF ») (données : data/processed/items_press.jsonl, query=« EDF sponsoring », n=140).

**Cela suggère** que les énergéticiens choisissent des partenariats où l'énergie a un rôle visible (fournisseur
officiel) et des terrains moins exposés (sport féminin), et que la presse juge la cohérence entre partenariat et
politique publique.

**Pour 2027.** ENGIE : le modèle « fournisseur d'énergie de l'événement » (EDF Alpes 2030) est le même que celui
d'ENGIE à RG, mais EDF le revendique dans le titre de son contrat. Dispositif social : clauses de neutralité
politique pour tous les talents et créateurs en 2027 ; vérifier qu'aucun ambassadeur n'est candidat ou soutien
déclaré.

### Tendance 7 — Roland-Garros est très couvert, mais ENGIE n'y existe pas dans la presse ; le stade devient aussi une scène politique

**Période** : janvier → novembre 2026 (pics mai-juin et 27 août).

**On observe.** Voir la section « Tennis et Roland-Garros ». BNP Paribas renouvelle son partenariat pour au moins
5 ans à partir de 2027, avec un récit de 50 ans ([rolandgarros.com, 24/05/2026](https://www.rolandgarros.com/fr-fr/article/roland-garros-bnp-paribas-renouvellement-partenariat-histoire-2032)).
ENGIE présente sur son site un partenariat depuis 2014 et une électricité 100 % renouvelable fournie au tournoi
depuis 2016 ([engie.com, page modifiée le 21/05/2026](https://www.engie.com/en/partner-french-open), source de la marque).
Le premier débat entre sept candidats a eu lieu au stade Roland-Garros le 27 août 2026, organisé par le Medef
([Euronews, 28/08/2026](https://fr.euronews.com/2026/08/28/presidentielle-de-2027-a-roland-garros-les-candidats-croisent-le-fer-sur-leconomie)).

**Cela suggère** une confirmation de H0 côté presse : le lien ENGIE ↔ RG n'est pas un sujet journalistique.
Les partenaires qui existent dans la presse sont ceux qui racontent une histoire longue (BNP Paribas) ou une
activation propre (Schweppes, Perrier).

**Pour 2027.** ENGIE : se doter d'un fait racontable par la presse (une donnée, une innovation, une histoire de
terrain) et non d'un seul logo. Dispositif social : le social devra créer le lien que la presse ne fait pas.

## ENGIE dans la presse (volume, tonalité, sujets)

Périmètre : titres contenant « ENGIE », tous thèmes, dédoublonnés titre+média, apostrophes typographiques
normalisées : 780 titres, dont 34 de sources de la marque exclus (Newsroom Engie 27, ENGIE 6, ENGIE.com 1).
**Base : n=746**, dont 736 jusqu'au 30 novembre et 10 le 1er décembre (données : data/processed/items_press.jsonl,
titre contient « engie », hors sources ENGIE, n=746).

**Volume mensuel** (même source, n=746 ; +10 titres le 01/12/2026)

| Déc. | Janv. | Fév. | Mars | Avr. | Mai | Juin | Juil. | Août | Sept. | Oct. | Nov. |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 39 | 34 | 60 | 49 | 74 | 57 | 32 | 64 | 30 | 100 | 99 | 98 |

Pendant le tournoi (mai-juin), le volume ENGIE baisse (32 titres en juin) et aucun titre ne relie ENGIE au tournoi.

**Médias** : Les Echos 71, Idéal Investisseur 38, Boursier.com 27, Boursorama 20, Capital.fr 20, La Libre Belgique 15,
BFM 14, GreenUnivers 14, Le Figaro 14 ; les médias boursiers ou financiers représentent au moins 19,0 % des titres
(142/746) (même source).

**Sujets** (pré-étiquetage par mots-clés sur le titre, une catégorie par titre, attribuée dans cet ordre de
priorité : incidents, politique, nucléaire belge, Bourse, acquisitions, renouvelables, réseaux de chaleur,
clients, sport, data, gouvernance ; même source, n=746)

| Sujet | Titres | Part | Exemples (vérifiés) |
|---|---|---|---|
| Incidents d'image | 91 | 12,2 % | Cyberattaque ; greenwashing ; thermostats ; perquisition ; démarchage |
| Bourse, résultats, objectifs | 133 | 17,8 % | Objectifs relevés (juillet, novembre) |
| Renouvelables, stockage, biométhane, hydrogène | 95 | 12,7 % | 10,7 GW de stockage ; biométhane au Havre |
| Clients, prix, offres | 98 | 13,1 % | Aide de 75 € ; comparatifs d'offres |
| Nucléaire belge | 72 | 9,7 % | Négociations avec l'État belge |
| Acquisitions, cessions | 45 | 6,0 % | UK Power Networks ; Home Services |
| Réseaux de chaleur et de froid | 25 | 3,4 % | Perte du contrat parisien ; Cannes, Marseille |
| Tennis, sport, divertissement | 24 | 3,2 % | Engie Open (circuit féminin) |
| Politique, État | 20 | 2,7 % | Débats avec le RN (avril) et LFI (novembre) |
| Gouvernance, RH ; data, IA | 28 | 3,8 % | 1 000 postes supprimés d'ici 2028 ; Google |
| Autres | 115 | 15,4 % | — |

Mots-clés de chaque sujet (expressions régulières appliquées au titre normalisé, dans l'ordre de priorité) :
- Incidents : `rappel|thermostat|cyberattaque|fuite de donnees|pirat|donnees (de|des) clients|arnaque|faux (conseill|agent|demarch)|demarch|greenwashing|trompeu|plainte|assign|accus|suppr\w* .*postes|postes|greve|tarif agent|deboute|recours|erreurs? dans les factures|opposants|vol de cables|favoritisme|perquisi|epstein|se separer|millier de salaries|abandon`
- Politique, État : `\brn\b|\blfi\b|melenchon|bompard|renationalis|insoumi|presidentiel|lecornu|ministre|gouvernement|executif|arbitrage`
- Nucléaire belge : `nucleaire|tihange|doel|electrabel|belg|de wever|nationalis`
- Bourse : `bourse|action|\bcac\b|resultat|ebit|dividende|objectifs?|analyste|turbo|augmentation de capital|rachat d actions|euro stoxx|cours|guidance|rnpg|previsions?|support|resistance|sbf|potentiel|investir|benefice|placement`
- Acquisitions : `rach[eaè]|acqui|cede|cession|vend|uk power|ukpn|home services|siradel|storengy|ceder`
- Renouvelables : `eolien|eolienne|solaire|photovolt|stockage|batterie|biomethane|methanis|biogaz|hydrogene|geothermie|biomasse|renouvelable|hydro|gw|mw|ppa`
- Réseaux de chaleur : `reseaux? de (chaleur|froid)|chaleur|froid|thalassothermie|chauffage|chaufferie`
- Clients : `factures?|prix|tarifs?|offres?|clients?|cheque energie|aide|kwh|abonnement|heures (super )?creuses|comparatif|avis|fournisseur|gaz|electricite gratuite|recharge|pompe a chaleur|borne`
- Sport : `tennis|\bopen\b|tournoi|star academy`
- Data, IA : `data ?center|centre de donnees|\bia\b|intelligence artificielle|google|oracle`
- Gouvernance : `macgregor|clamadieu|giannuzzi|drh|nomm|comex|gouvernance|directrice|patron|dirigeant|salaries|alternants|recrut`

Les noms propres de ces expressions sont ceux de responsables publics (dirigeants du groupe, élus, membres du
gouvernement). Correction par rapport à la version précédente : un motif tiré d'un nom propre a été retiré, car
il captait aussi « recommandations » et « fondation » (8 titres reclassés : incidents 99 → 91, Bourse 126 → 133,
clients 97 → 98).

Médias financiers comptés dans « 142/746 » (même source) : Idéal Investisseur 38, Boursier.com 27, Capital.fr 20,
Le Revenu 13, ABC Bourse 12, Investir Les Echos 8, Zonebourse 6, BFM Bourse 6, Bourse Direct 3, L'Agefi 2,
Fortuneo 2, TradingView 2, XTB.com 1, Option Finance 1, Investing.com France 1. Les Echos (71) n'y sont pas
comptés, d'où « au moins ».

**Incidents d'image, par épisode** (même source ; titres comptés par motif ; n indicatif, tous sous 30)

| Épisode | Période | Titres | Médias |
|---|---|---|---|
| Rappel de thermostats connectés (risque d'incendie), puis fin du service | 05/12/2025–30/03/2026 (11 titres du 5 au 15/12) | 13 | 10 |
| Diplomate salarié cité dans les dossiers Epstein, fin de fonctions | 10/02–16/03/2026 | 15 | 14 |
| Perquisition dans une procédure du PNF visant une ancienne ministre | 17/04/2026 | 15 | 15 |
| Fuite de données clients (revendication en avril et juillet, confirmée fin octobre) | 20/04–30/10/2026 | 16 | 13 |
| Greenwashing : plainte (juin), assignation CLCV (septembre) | 16/06–14/09/2026 | 7 | 7 |
| Faux conseillers, arnaques, démarchage | 12/2025–10/2026 | 7 | 6 |

Motifs : thermostats `thermostat|pilotage elec|boitiers connectes` ; Epstein `epstein` ; perquisition
`perquisi` ; fuite `cyberattaque|fuite de donnees|pirat|vol de donnees|donnees personnelles` ;
greenwashing `greenwashing|trompeu|allegations` ; démarchage `faux (conseill|agent|demarch)|arnaque`.

**Tonalité** (indicatif, faute de GDELT). Lexique appliqué aux titres (mots négatifs : rappel, fuite,
assignée, chute… ; positifs : record, relève, remporte…) : négatif 17,4 % (130/746), positif 10,2 % (76/746),
neutre 71,3 % (532/746), mixte 1,1 % (8/746). Les mois les plus négatifs sont décembre 2025 (15/39, 38,5 %),
avril 2026 (23/74, 31,1 %) et octobre 2026 (22/99, 22,2 %). Contrôle manuel sur 40 titres tirés au hasard
(graine 2026) : accord 34/40 avec le lexique, les écarts portant surtout sur des titres classés neutres
(conflit social, opposition locale, ton critique). Le mot « volé » ne déclenche plus « envolée » (correction du
lexique). Ce chiffre est un pré-étiquetage, pas une mesure de tonalité.

**Ce que cela suggère.** La presse traite ENGIE comme un groupe industriel et financier (UKPN, Belgique, Bourse),
pas comme une marque de partenariat sportif. La tonalité négative vient d'épisodes grand public (données,
démarchage, greenwashing, procédures), qui sont aussi les sujets que le public peut apporter sous les posts RG.

**Concurrents (repères).** EDF : partenariat BYD contesté (septembre), Alpes 2030 (juillet), Renault et la
recharge bidirectionnelle (octobre). TotalEnergies : partenariat de 100 M€ avec Mistral AI (15/09/2026, titres
du corpus), sortie du cyclisme masculin, entrée dans le cyclisme féminin (tendance 6). Le volet III approfondit.

## Tennis et Roland-Garros

**On observe.**

- Thème tennis : 2 381 articles, dont 717 (30,1 %) citent Roland-Garros dans le titre (expression
  `roland garros|rolandgarros`) ; la FFT et le site du tournoi sont eux-mêmes parmi les premières sources
  (189 et 179 titres) (données : data/processed/items_press.jsonl, theme=tennis, dédoublonné titre+média, n=2 381).
- **ENGIE et Roland-Garros ensemble : 2 titres sur 13 244**, tous deux sur des tournois Engie Open
  (Perros-Guirec, 20/02/2026 ; Saint-Gaudens, 10/05/2026). La requête « ENGIE Roland-Garros » ne renvoie que
  17 articles en un an, dont 2 citent ENGIE dans le titre (données : data/processed/items_press.jsonl,
  query=« ENGIE Roland-Garros », n=17, indicatif).
- ENGIE existe dans la presse tennis par le **circuit Engie Open** (tournois féminins ITF) : 22 titres dans
  12 médias (Andrézieux-Bouthéon, Perros-Guirec, Mâcon, Nantes, Saint-Gaudens, Périgueux, Touraine), surtout en
  presse régionale ; l'Engie Open de Périgueux a été annulé pour canicule (ici, 21/06/2026, titre du corpus) et
  celui de Touraine n'a pas eu lieu en 2025 (La Nouvelle République, 04/12/2025, titre) (données :
  data/processed/items_press.jsonl, titre contient « engie » et « tennis|engie open|open engie », hors sources
  ENGIE, n=22, indicatif).
- Les partenaires visibles en 2026 : BNP Paribas (renouvellement 5 ans minimum, [rolandgarros.com](https://www.rolandgarros.com/fr-fr/article/roland-garros-bnp-paribas-renouvellement-partenariat-histoire-2032)),
  Schweppes (nouveau partenaire pour 3 éditions, SportsMarketing.fr 28/01/2026 et LSA 02/02/2026, titres du
  corpus), Rolex (prolongé avec la FFT, 28–29/10/2026, titres), Perrier (« installe durablement l'esthétique de
  la terrasse parisienne », 18/05/2026, titre), Renault (Junior Series).
- Faits du tournoi 2026 repris par la presse sponsoring : absence de Carlos Alcaraz (L'Équipe, 23/05/2026),
  finaliste féminine issue des qualifications et sans sponsor (Le Parisien, RTL, 05–06/06/2026), sponsors
  d'Alexander Zverev célébrant « son Roland-Garros » (Sport Buzz Business, 08/06/2026) — titres du corpus.
- Le stade a accueilli le 27 août 2026 le premier débat de la présidentielle, avec sept candidats, organisé par
  le Medef ([Euronews](https://fr.euronews.com/2026/08/28/presidentielle-de-2027-a-roland-garros-les-candidats-croisent-le-fer-sur-leconomie)) ;
  RTL titrait « sur le court central de Roland-Garros » (23/07/2026, titre du corpus).

**Cela suggère.** La presse parle des partenaires de RG quand ils ont une histoire longue ou une activation propre ;
ENGIE n'apparaît ni dans l'une ni dans l'autre. Son ancrage tennis réel est le tennis féminin régional (Engie
Open), qui n'est jamais relié à RG dans les titres. RG est aussi devenu en 2026 un lieu de débat politique et
patronal, ce qui renforce la lecture « affaires » du stade.

**Pour 2027.** Relier explicitement le circuit Engie Open et Roland-Garros (parcours de joueuses, ramasseurs de
balles, données d'énergie du tournoi) ; viser au moins une reprise presse ciblée (presse sport-business et
presse régionale des tournois Engie Open) avant le tournoi.

## Présidentielle 2027 (tableau daté)

**Calendrier** : premier tour le dimanche 18 avril 2027, second tour le dimanche 2 mai 2027
([service-public.gouv.fr, 02/07/2026](https://www.service-public.gouv.fr/particuliers/actualites/A15053?lang=fr)).
Date limite des parrainages : 12 mars 2027 à 18 h ; la liste officielle dépend du Conseil constitutionnel
([Toute l'Europe, 03/12/2026](https://www.touteleurope.eu/vie-politique-des-etats-membres/presidentielle-2027-qui-sont-les-candidats-deja-declares/)).

### Liste des candidats déclarés au 8 décembre 2026

Règle : est retenu tout candidat présenté comme déclaré par au moins 2 des 3 suivis consultés : Toute l'Europe
(TE, mis à jour le 03/12/2026), [presidentielle-france.fr](https://presidentielle-france.fr/candidats/) (PF,
vérifié le 08/12/2026), [poligraph.fr](https://poligraph.fr/elections/presidentielle-2027/candidats) (PG, mis
à jour le 07/12/2026). Ordre alphabétique.

| # | Candidat | Parti ou mouvement | Déclaration (date, source) | Suivis |
|---|---|---|---|---|
| 1 | Nathalie Arthaud | Lutte ouvrière | date non trouvée | TE, PF, PG |
| 2 | François Asselineau | UPR | date non trouvée | TE, PF, PG |
| 3 | Gabriel Attal | Renaissance | 22/05/2026 (TE) | TE, PF, PG |
| 4 | Delphine Batho | Génération écologie | 25/11/2025 ([L'Info Durable](https://www.linfodurable.fr/lex-ministre-delphine-batho-candidate-la-presidentielle-pour-conjurer-la-rikikisation-de-lecologie)) | TE, PF, PG |
| 5 | Olivier Becht | non indiqué | 24/09/2026 (TE) | TE, PF, PG |
| 6 | Xavier Bertrand | Nous France | 27/08/2026 ([LCP](https://lcp.fr/actualites/2027-figure-de-la-droite-xavier-bertrand-confirme-qu-il-sera-candidat-a-l-election)) ; officialisation annoncée d'ici fin 2026 (TE) | TE, PF, PG |
| 7 | Augustin Billetdoux | non indiqué | date non trouvée | PF, PG |
| 8 | Juan Branco | Les Ruches | date non trouvée | TE, PF, PG |
| 9 | Bernard Cazeneuve | La Convention | date non trouvée | TE, PF, PG |
| 10 | Joël Chevé | La France adulte | date non trouvée | PF, PG |
| 11 | Christian Collovati | non indiqué | date non trouvée | PF, PG |
| 12 | Dominique de Villepin | La France humaniste | 20/11/2026 (TE ; [LCP](https://lcp.fr/actualites/presidentielle-2027-que-retenir-des-258-propositions-du-programme-de-dominique-de)) | TE, PF, PG |
| 13 | Nicolas Dupont-Aignan | Debout la France | date non trouvée | TE, PF, PG |
| 14 | Sylvain Durif | non indiqué | date non trouvée | PF, PG |
| 15 | Clara Egger | Solution démocratique | date non trouvée | TE, PF, PG |
| 16 | Raphaël Glucksmann | Place publique, soutenu par le PS | vainqueur de la primaire « Choisir 2027 », 9–11/10/2026 (TE) | TE, PF, PG |
| 17 | Anasse Kazib | Révolution permanente | date non trouvée | TE, PF, PG |
| 18 | Selma Labib | NPA-Révolutionnaires | date non trouvée | TE, PF, PG |
| 19 | Francis Lalanne | non indiqué (France Libre selon PG) | 19/08/2026 ([La Libre](https://www.lalibre.be/international/europe/2026/08/19/francis-lalanne-officiellement-candidat-a-la-presidentielle-2027-IYHINYS4IJG43AHUFIS2XZVX54/)) | TE, PF, PG |
| 20 | Marine Le Pen | Rassemblement national | 07/07/2026 (TE) | TE, PF, PG |
| 21 | Jean-François Legendre | À nous maintenant | date non trouvée | PF, PG |
| 22 | David Lisnard | Nouvelle Énergie | 31/03/2026 (TE) | TE, PF, PG |
| 23 | Mira Markovic | Parti animaliste | date non trouvée | TE, PF, PG |
| 24 | Benoît Mathieu | non indiqué | date non trouvée | TE, PF, PG |
| 25 | Jean-Luc Mélenchon | La France insoumise | 03/05/2026 (TE) | TE, PF, PG |
| 26 | Antoine Mikolajczak | Équinoxe | date non trouvée | TE, PF, PG |
| 27 | Manolo Mlekuz | Trajectoire | date non trouvée | PF, PG |
| 28 | Édouard Philippe | Horizons | septembre 2024 (TE) | TE, PF, PG |
| 29 | Florian Philippot | Les Patriotes | 09/05/2026 ([LaPresse](https://za.lapresse.it/world-za/2026/05/09/france-sovereigntist-leader-philippot-announces-bid-for-the-presidency/)) | TE, PF, PG |
| 30 | Gilles Platret | non indiqué | date non trouvée | PF, PG |
| 31 | Natacha Polony | non indiqué | 14/10/2026 (TE) | TE, PF, PG |
| 32 | Bruno Retailleau | Les Républicains | 12/02/2026 (Le Figaro, titre du corpus) ; désigné par LR le 19/04/2026 (TE) | TE, PF, PG |
| 33 | Teddy Riner | non indiqué | 09/11/2026 (TE ; [LCP](https://lcp.fr/actualites/retraites-salaires-securite-que-propose-teddy-riner-pour-la-presidentielle-444935)) | TE, PF, PG |
| 34 | Erwan Rohou | Mouvement écologiste indépendant | date non trouvée | PF, PG |
| 35 | Fabien Roussel | Parti communiste français | candidature validée le 06/09/2026 (TE) | TE, PF, PG |
| 36 | Marine Tondelier | Les Écologistes | désignée le 08/12/2025 (Ouest-France, titre du corpus) ; vote des adhérents prévu du 10 au 13/12/2026 (TE) ; statut discordant selon les sources, voir « Limites » | TE, PF, PG |
| 37 | Éric Zemmour | Reconquête | 10/11/2026 (TE) | TE, PF, PG |

Non retenus : Jean Lassalle (déclaré pour PF, « pressenti » pour PG, non déclaré pour TE) ; Emmanuel Dubuisson,
Rémi Revillon d'Apreval, Serge Tinland (PG seul). Retraits ou non retenus : François Ruffin (21/11/2026),
Karim Bouamrane (03/12/2026), Clémentine Autain, Jordan Bardella, Laurent Wauquiez ; Olivier Faure,
Ségolène Royal, Emmanuel Maurel, Jérôme Guedj (primaire). François Hollande : possible, non déclaré
(TE, PF, PG). La liste évoluera d'ici le 12 mars 2027.

### Positions énergie (au 8 décembre 2026)

**Protocole, identique pour chaque candidat** : (1) fiche « climat » du candidat sur
[votons-2027](https://votons-2027.fr/themes/climat) lorsqu'elle existe (tentée pour les 37 : 23 fiches avec des
mesures, dont 4 sans mesure énergie ; 2 fiches « programme non disponible » ; 12 absentes ou en erreur), utilisée seulement comme renvoi vers
la source primaire qu'elle cite ; (2) lecture de trois synthèses transversales :
[Selectra, 17/11/2026](https://selectra.info/energie/actualites/marche/presidentielle-2027-facture-electricite-candidats),
[Bourse Inside, 19/11/2026](https://bourseinside.fr/?p=15887),
[ECOinfos, 28/08/2026, débat du Medef](https://www.les-energies-renouvelables.eu/article/actualites/energies/ce-que-chaque-candidat-a-la-presidentielle-veut-faire-a-votre-facture-electricite-1719/) ;
(3) une recherche web avec le même gabarit « <nom> présidentielle 2027 énergie nucléaire prix électricité » et
ouverture d'au plus deux pages ; (4) balayage automatique des 13 244 titres du corpus pour chaque nom croisé avec
un mot de l'énergie.

**Règle de sources, la même pour tous.** Une position est retenue si elle est rattachée à une source primaire
identifiable : document ou site de campagne du candidat ou de son parti pour 2027 (daté de 2026 ou non daté,
signalé « n.d. »), ou propos rapportés par un média et datés de 2026. Elle est écartée si sa source est datée
d'avant 2026 ou relève d'une campagne antérieure (présidentielle 2022, européennes 2024), ou si la page qui la
rapporte ne la rattache à aucune source primaire. C'est ce dernier critère, et non l'éditeur, qui exclut
ÉlyséeScope (pages sans document ni date) et qui permet d'utiliser votons-2027 (chaque mesure renvoie à une URL du
candidat). Les positions de seconde main sont signalées par leur intermédiaire ; « titre » signale une position lue
dans le titre d'un article du corpus, dont le texte n'a pas été consulté.

**Légende** : « — » = pas de position publique trouvée à cette date ; « n.d. » = source non datée. Aucun ordre de
préférence ; ordre alphabétique.

| Candidat | Nucléaire | Renouvelables (éolien, solaire) | Prix de l'électricité et du gaz | Rôle des énergéticiens et de l'État actionnaire | Sobriété |
|---|---|---|---|---|---|
| Arthaud | — | — | — | — | — |
| Asselineau | — | — | — | — | — |
| Attal | 14 EPR, un réacteur construit par an ; plan « Messmer II » (attalpresident.fr/programme, n.d., via [votons-2027](https://votons-2027.fr/candidats/attal/programme/climat) ; [L'Info Durable / AFP, 23/09/2026](https://www.linfodurable.fr/carburant-attal-soutient-le-gouvernement-et-developpe-deux-plan-desendettement-et-sortie-des-59092)) | Pompes à chaleur, géothermie, réseaux de chaleur ; géoénergie multipliée par 5 d'ici 2035 (même programme) | Prix de l'électricité autour de 75 €/MWh, contrats sous 50 €/MWh pour les industriels exposés ; stabilité des prix sur 5 ans (même programme) ; électricité TTC moins chère que les fossiles (AFP, 23/09/2026) | Prêts de très long terme de la Banque des Territoires pour les réseaux ; leasing social et bornes (même programme) | Rénovation thermique massive et électrification (même programme) |
| Batho | — | Géothermie et autoconsommation collective (delphinebatho.fr/priorites, n.d., via [votons-2027](https://votons-2027.fr/candidats/batho/programme/climat)) | — | — | « il faut investir dans la sortie des énergies fossiles et la sobriété par la rénovation des logements » ; lutte contre le gaspillage d'énergie (même source) |
| Becht | — | — | Propose d'agir sur le prix de l'électricité face à la hausse des carburants (franceinfo, 21/09/2026, titre) | — | — |
| Bertrand | — | Production locale, dont solaire, avec participation des citoyens (nousfrance.fr/vision, n.d., via [votons-2027](https://votons-2027.fr/candidats/bertrand/programme/climat)) ; soutien à une fédération d'opposants à l'éolien (Le Monde, 29/05/2026, titre) | Prix de l'électricité réduits pour les citoyens associés aux projets (même source) | Financement par la Caisse des dépôts avec des « opérateurs industriels » (même source) | — |
| Billetdoux | — | — | — | — | — |
| Branco | 14 EPR2, filière de neutrons rapides ; fin de la privatisation des projets de petits réacteurs (ruches.org/le-projet, n.d., via [votons-2027](https://votons-2027.fr/candidats/branco/programme/climat)) | — | Sortie du marché européen de l'électricité ; tarifs modulés selon la consommation avec un minimum vital forfaitaire (même source) | Nationalisation de la distribution d'électricité ; arrêt de la privatisation de l'hydroélectricité (même source) | Tarifs modulés selon la consommation (même source) |
| Cazeneuve | Prolonger les réacteurs, construire des EPR2, démonstrateur de neutrons rapides vers 2050 ([ECOinfos, 02/07/2026](https://www.les-energies-renouvelables.eu/article/actualites/energies/nucleaire-ou-renouvelables-cazeneuve-refuse-de-choisir-1086/), propos du 22/06/2026) | « Double effort » nucléaire et renouvelables (même source) | — | Livre blanc sur la planification ; une PPE « stable » (même source) | Premier pilier : réduire la consommation (logement, transport) (même source) |
| Chevé | — | — | — | — | — |
| Collovati | — | — | — | — | — |
| de Villepin | Poursuivre les six EPR2 en tenant compte de l'ensemble des coûts avant les tranches suivantes (lafrancehumaniste.fr, « Réussir à nouveau », publié le 20/11/2026, via [votons-2027](https://votons-2027.fr/candidats/villepin/programme/climat)) ; la sortie du nucléaire, « une absurdité » (BFM, 10/11/2026, titre) | Nouvelles capacités décidées technologie par technologie selon leur coût de long terme (même programme) | Contrats pour différence pour des prix proches du coût de production, suppression de certaines taxes sur l'électricité ; prix du gaz encadré entre le prix de l'électricité et son double (même programme) ; −15 % sur la facture (Orange Actualités, 26/11/2026, titre) | Budget de décarbonation en hausse d'environ 4,5 Md€ par an (même programme) | — |
| Dupont-Aignan | Au moins 70 % de nucléaire ; EPR2 et petits réacteurs accélérés, 4e génération (debout-la-france.fr/notre-projet, n.d., via [votons-2027](https://votons-2027.fr/candidats/dupont-aignan/programme/climat)) | Suppression des aides à l'éolien et au solaire par l'annulation du décret PPE3 ; solaire sur les bâtiments publics (même source) | Arrêt de la hausse de la CSPE ; isolation et aides au chauffage pour baisser les factures (même source) ; « baisse des prix de l'énergie » (CNews, 12/11/2026, titre) | Maintien de l'actionnariat public d'EDF ; barrages gardés chez EDF, nationalisation de ceux déjà privatisés (même source) | Isolation ; livret d'épargne pour les économies d'énergie (même source) |
| Durif | — | — | — | — | — |
| Egger | — | — | — | — | — |
| Glucksmann | Prolonger et sécuriser les réacteurs, nouvelles unités (place-publique.eu, « L'acte I », n.d., via [votons-2027](https://votons-2027.fr/candidats/glucksmann/programme/climat)) ; nouveaux réacteurs après expertise de la Cour des comptes ([ECOinfos, 10/11/2026](https://www.les-energies-renouvelables.eu/article/actualites/energies/glucksmann-veut-plus-que-doubler-les-renouvelables-dici-2035-sans-lacher-le-nucleaire-2522/)) | Doubler les capacités renouvelables d'ici 2035 ; autoconsommation ; réseau et stockage (même programme) | Une partie des prix fixée sur le coût de production nucléaire et renouvelable ; moratoire sur les hausses de taxes sur l'électricité (même programme) ; chèque énergie de 500 € pour 6 millions de foyers ([Selectra, 17/11/2026](https://selectra.info/energie/actualites/marche/presidentielle-2027-facture-electricite-candidats)) | 200 Md€ d'investissements publics sur le quinquennat (ECOinfos, 10/11/2026) ; retrait d'EDF, Framatome et Orano des partenariats avec Rosatom (même programme) | Politique de sobriété énergétique ; 1 million de pompes à chaleur à 1 € par jour ; MaPrimeRénov' relancée (même programme) |
| Kazib | — | — | — | — | — |
| Labib | — | — | — | — | — |
| Lalanne | — | — | — | — | — |
| Le Pen | Priorité au nucléaire ; 60 % nucléaire et 40 % renouvelables en 2050 ([ECOinfos, 19/10/2026](https://www.les-energies-renouvelables.eu/article/actualites/energies/baisse-de-la-tva-arret-du-photovoltaique-ce-que-le-programme-energie-du-rn-changerait-pour-les-menages-2302/), programme présenté par le RN au colloque du SER le 29/09/2026) | Arrêter de développer l'éolien et le photovoltaïque (même source ; BFM, 29/09/2026, titre) | TVA de 20 % à 5,5 % sur l'électricité et le gaz ; prix fondé sur les coûts de production français (débat du Medef, 27/08/2026, via [Selectra](https://selectra.info/energie/actualites/marche/presidentielle-2027-facture-electricite-candidats), qui cite aussi le fioul ; ECOinfos précise que le fioul n'en relève pas) ; prix réglementé national sur 10 ans (ECOinfos, 19/10/2026) | Refonte des certificats d'économies d'énergie, financés éventuellement par le budget de l'État (ECOinfos, 19/10/2026) | — |
| Legendre | — | — | — | — | — |
| Lisnard | Prolongation à 60 ans, nouveaux EPR, mini-réacteurs, R&D sur les déchets (unenouvelleenergie.fr/notre-programme, n.d., via [votons-2027](https://votons-2027.fr/candidats/lisnard/programme/climat)) | Projets renouvelables ramenés au droit commun (fin du régime dérogatoire aux règles de marché et d'urbanisme) (même programme) ; pas de financement de l'appel d'offres éolien en mer AO10 ; autoconsommation et solaire sur hangars agricoles ([ECOinfos, 02/11/2026](https://www.les-energies-renouvelables.eu/article/actualites/energies/david-lisnard-devoile-sa-vision-de-lenergie-et-leolien-en-mer-en-fait-les-frais-2461/)) | — | Réforme du DPE pour ne plus pénaliser le chauffage électrique (même programme) | — |
| Markovic | — | — | — | — | — |
| Mathieu | — | — | — | — | — |
| Mélenchon | Arrêt du programme EPR2 ; fermeture progressive, pas de prolongation au-delà de 60 ans ; abandon de Cigéo ([ECOinfos, 10/11/2026](https://www.les-energies-renouvelables.eu/article/actualites/energies/100-renouvelables-en-2060-fin-des-epr2-ce-que-lfi-prevoit-pour-lenergie-2523/), programme publié le 06/11/2026) | 100 % renouvelables au plus tard en 2060 ; éolien en mer et énergies marines, au moins 45 GW en 2050 ; stockage planifié (même source ; melenchon2027.fr/programme/livre, via [votons-2027](https://votons-2027.fr/candidats/melenchon/programme/climat)) | Tarifs réglementés de l'électricité et du gaz fondés sur les coûts de production ; gratuité des premières quantités ; annulation de la libéralisation (ECOinfos, 10/11/2026) | Pôle public de l'énergie avec EDF et des coopératives, renationalisation d'Engie, arrêt de la privatisation des barrages (ECOinfos, 10/11/2026 ; renationalisation confirmée par [L'Essentiel de l'Éco, 26/11/2026](https://lessentieldeleco.fr/9789-nationalisations-la-liste-des-entreprises-visees-par-le-programme-de-melenchon/)) | Rénovation de 700 000 logements par an (ECOinfos, 10/11/2026) ; efficacité et sobriété énergétiques (programme, via votons-2027) |
| Mikolajczak | — | — | Taxe sur les énergies fossiles selon leurs émissions, dont fioul et gaz ; prix du carbone d'au moins 100 €/tCO2e en 2030 (parti-equinoxe.fr/programme-2027, n.d., via [votons-2027](https://votons-2027.fr/candidats/mikolajczak/programme/climat)) | Revenu carbone (80 % des recettes reversées aux ménages) et Caisse nationale de la transition énergétique (20 %) (même source) | Financement de la rénovation thermique et de l'électrification par cette caisse (même source) |
| Mlekuz | — | — | — | — | — |
| Philippe | 8 EPR en plus des 6 prévus (edouardphilippe.fr, n.d., via [votons-2027](https://votons-2027.fr/candidats/philippe/programme/climat)) ; prolonger le parc ([ECOinfos, 15/10/2026](https://www.les-energies-renouvelables.eu/article/actualites/energies/plan-energie-edouard-philippe-impact-sur-votre-facture-2282/), propos d'un représentant au colloque du SER) | Développer les renouvelables (même site) ; stockage, batteries, pilotage de la consommation (ECOinfos, 15/10/2026) | Pas de bouclier sur le prix à la pompe ; aides au changement d'équipement (ECOinfos, 15/10/2026) | Fonds chaleur étendu aux réseaux de froid (même site) ; maintien des certificats d'économies d'énergie (ECOinfos, 15/10/2026) | — |
| Philippot | Investir massivement dans le nucléaire et l'hydroélectricité, nucléaire de nouvelle génération (les-patriotes.fr/projetpourlafrance, n.d., via [votons-2027](https://votons-2027.fr/candidats/philippot/programme/climat)) | Moratoire définitif sur l'éolien terrestre et en mer ; démantèlement des éoliennes installées (même source) | Quitter le marché européen de l'électricité (même source) ; « sortir de l'UE » sur l'énergie (CNews, 13/07/2026, titre) | Monopole public dans l'électricité ; empêcher la privatisation des barrages (même source) | — |
| Platret | — | — | — | — | — |
| Polony | Défense du nucléaire (natachapolony2027.fr, « Ma vision », déclarations de septembre à novembre 2026, via [votons-2027](https://votons-2027.fr/candidats/polony/programme/climat)) | — | Électricité « abondante, décarbonée, à prix bas et stable » (même source) | Renationalisation d'EDF, lui « redonner les moyens d'investir et de produire » ; refus de privatiser les barrages (même source) | — |
| Retailleau | Exploitation des centrales jusqu'à 80 ans ; 6 EPR2 puis 8 de plus ; priorité de production au nucléaire (avecretailleau.fr/projet, n.d., via [votons-2027](https://votons-2027.fr/candidats/retailleau/programme/climat)) | Abroger le volet électricité de la PPE3 ; déclarer infructueux les appels d'offres non attribués (solaire, éolien en mer) ; supprimer les avantages du photovoltaïque (même programme) ; arrêt des subventions (débat du Medef, 27/08/2026, via [ECOinfos](https://www.les-energies-renouvelables.eu/article/actualites/energies/ce-que-chaque-candidat-a-la-presidentielle-veut-faire-a-votre-facture-electricite-1719/)) | Prix indexé sur les coûts réels du parc ; contrat de long terme et contrat pour différence entre EDF et les fournisseurs (même programme) ; −10 % annoncé (Medef, 27/08/2026) ; sortir du marché européen serait « une fausse piste » (avril 2026, via Selectra) | Obligations d'achat des renouvelables transférées d'EDF aux gestionnaires de réseau ; au moins 40 % des capacités hydrauliques ouvertes à des tiers (même programme) ; suppression des certificats d'économies d'énergie sur les carburants (Sud Ouest, 15/09/2026, titre) | — |
| Riner | — | — | — | — | — |
| Rohou | — | Soutien à des opposants à un projet éolien (La Voix du Nord, 07/11/2026, titre) ; réunion publique sur l'éolien en mer (Le Télégramme, 29/11/2026, titre) | — | — | — |
| Roussel | « Doubler nos capacités de production d'électricité décarbonée (nucléaire, hydraulique et renouvelables) » ([document du PCF, non daté et non signé, qui évoque la présidentielle 2027](https://assets.nationbuilder.com/pcf/pages/44148/attachments/original/1789976303/lettre_aux_energeticiens.pdf)) | Même source, même objectif | Baisse jusqu'à 30 % des prix de l'électricité (TF1 Info, 11/05/2026, titre) | TotalEnergies et ENGIE nationalisés aux côtés d'EDF dans un pôle public ; défense du statut des IEG et du tarif particulier (même document du PCF) ; « renationaliser » TotalEnergies (La Tribune, 20/10/2026, titre) | — |
| Tondelier | Opposée à une relance du nucléaire ([ECOinfos, 03/07/2026](https://www.les-energies-renouvelables.eu/article/actualites/energies/tondelier-veut-atteindre-100-de-renouvelables-sans-nucleaire-1096/), Entretiens de Terra Nova) ; sortie « pas possible » à l'horizon 2032 (BFM, 12/11/2026, titre) | Mix 100 % renouvelable, objectifs régionaux, 10 000 communautés énergétiques citoyennes (ECOinfos, 03/07/2026) | Découpler le prix de l'électricité de celui des énergies fossiles (lesecologistes.fr, « Projet 2027 », n.d., via [votons-2027](https://votons-2027.fr/candidats/tondelier/programme/climat)) ; prix « compétitif et stable » grâce aux renouvelables (débat du Medef, via ECOinfos 28/08/2026) | Prêt à taux zéro de la Caisse des dépôts jusqu'à 60 % du coût des projets renouvelables (ECOinfos, 03/07/2026) ; planification et électrification des usages (même projet) | Vitesse limitée à 110 km/h sur autoroute ; écoconception ; numérique sobre (même projet) |
| Zemmour | — | — | — | — | — |

Bilan : au moins une position trouvée pour 20 candidats (Attal, Batho, Becht, Bertrand, Branco, Cazeneuve,
de Villepin, Dupont-Aignan, Glucksmann, Le Pen, Lisnard, Mélenchon, Mikolajczak, Philippe, Philippot, Polony,
Retailleau, Rohou, Roussel, Tondelier), aucune pour 17.

**Positions écartées par la règle de sources** (source datée d'avant 2026 ou d'une campagne antérieure) :
Asselineau (programme présidentiel 2022 selon votons-2027 :
« sources d'énergie propre », sans précision) ; Bertrand (préférence pour le photovoltaïque face aux éoliennes,
entretien de 2021) ; Le Pen (« 22 mesures » du RN, programme 2022 : arrêt des projets éoliens, sortie du marché
européen) ; Roussel (programme « La France des jours heureux » de 2022) ; Zemmour (programme des européennes 2024 :
fin des financements de l'éolien, baisse des taxes sur l'énergie) ; Retailleau (tribune du 03/07/2025,
[Public Sénat](https://www.publicsenat.fr/actualites/politique/fin-des-subventions-aux-eoliennes-et-au-photovoltaique-la-tribune-de-bruno-retailleau-met-le-socle-commun-en-surchauffe)).

**Fiches votons-2027 sans position énergie** : Arthaud (tract de Lutte ouvrière du 03/11/2026 : contrôle des rejets industriels, transports), Kazib (anasse2027.fr : dépollution, transports), Labib
(intervention du 12/09/2026, sans mesure énergie), Cazeneuve (bc2027.fr : rénovation des logements, sans mesure
énergie ; ses positions viennent d'ECOinfos), Riner et Egger (« programme non disponible »). **Fiches absentes ou en
erreur** : Becht, Billetdoux, Chevé, Collovati, Durif, Lalanne, Legendre, Markovic, Mathieu, Mlekuz, Platret, Rohou.
Pour Riner, Bertrand et de Villepin, les articles LCP ouverts ([10/11](https://lcp.fr/actualites/retraites-salaires-securite-que-propose-teddy-riner-pour-la-presidentielle-444935),
[27/08](https://lcp.fr/actualites/2027-figure-de-la-droite-xavier-bertrand-confirme-qu-il-sera-candidat-a-l-election),
[20/11](https://lcp.fr/actualites/presidentielle-2027-que-retenir-des-258-propositions-du-programme-de-dominique-de))
ne traitent pas l'énergie.

Pages programme ajoutées à `config/watchlist.yaml` (section `candidats`) : toutes les pages de candidats trouvées
par ce protocole et rattachées à la campagne 2027 sont actives : 20 pages pour 19 candidats, plus trois suivis de
candidatures, le calendrier officiel et deux synthèses énergie. Les URL citées par votons-2027 et non ouvertes
directement sont à vérifier au premier lancement. Même règle que pour le tableau : une page rattachée à une campagne
antérieure reste en commentaire (M. Le Pen : programme 2022 ; É. Zemmour : européennes 2024 ; F. Asselineau : page
du programme attribuée par votons-2027 à 2022). Les 18 candidats sans page de campagne 2027 ont une ligne en commentaire.

### Ce que cela implique pour ENGIE (scénarios, sans préférence)

- **Si la priorité allait à une maîtrise publique accrue du secteur** (pôle public et renationalisation d'ENGIE :
  J.-L. Mélenchon ; ENGIE et TotalEnergies : F. Roussel ; monopole public de l'électricité : F. Philippot ;
  distribution d'électricité : J. Branco ; EDF : N. Polony, N. Dupont-Aignan) : la question de l'actionnariat
  d'ENGIE (État à 22,64 %) deviendrait centrale et la communication de marque serait lue comme une prise de position.
- **Si la priorité allait à une baisse des factures par la fiscalité ou les règles de marché** (TVA et prix fondés
  sur les coûts français : M. Le Pen ; contrats pour différence ou contrats de long terme entre EDF et les fournisseurs :
  B. Retailleau, D. de Villepin ; part des prix fixée sur les coûts de production : R. Glucksmann ; prix cible de
  l'électricité : G. Attal ; découplage des prix fossiles : M. Tondelier ; sortie du marché européen : J. Branco,
  F. Philippot ; baisse de 30 % : F. Roussel) : les conditions d'approvisionnement et les marges des fournisseurs
  comme ENGIE seraient directement modifiées ; les certificats d'économies d'énergie, utilisés par ENGIE pour ses
  offres de rénovation, sont visés par plusieurs propositions (M. Le Pen, B. Retailleau).
- **Si la priorité allait à l'arrêt des soutiens à l'éolien et au solaire** (M. Le Pen, B. Retailleau, N. Dupont-Aignan,
  F. Philippot ; éolien en mer AO10 : D. Lisnard) : le portefeuille renouvelable français d'ENGIE serait le plus exposé.
- **Si la priorité allait à l'accélération des renouvelables et de l'électrification** (R. Glucksmann,
  M. Tondelier, J.-L. Mélenchon, G. Attal, É. Philippe, B. Cazeneuve, D. Batho) : stockage, biométhane, pompes à
  chaleur et réseaux de chaleur seraient portés ; certaines de ces propositions vont avec un rôle accru de l'État.
- **Si la priorité allait à la sobriété et au prix du carbone** (rénovation, sobriété : D. Batho, B. Cazeneuve,
  R. Glucksmann, J.-L. Mélenchon, M. Tondelier ; taxe carbone et revenu carbone : A. Mikolajczak) : la demande de
  gaz baisserait plus vite, et les services d'efficacité et de rénovation gagneraient en poids.
- **Nucléaire** : ENGIE négocie sa sortie du nucléaire belge et n'exploite pas de réacteur en France ; le débat
  nucléaire la touche surtout par le prix de gros et l'accès à l'électricité nucléaire.

**Pour le dispositif social RG 2027.** Le tournoi se tiendra quelques semaines après le second tour (2 mai 2027),
pendant la formation d'un nouveau gouvernement. Dans tous les scénarios : pas de contenu sur les prix réglementés,
l'actionnariat ou les filières contestées ; clauses de neutralité politique pour les créateurs ; réponses types
prêtes pour les commentaires « nationalisation », « factures », « fuite de données ».

## Signaux faibles

1. **Neutralité des talents.** La candidature de Teddy Riner a conduit des partenaires à suspendre leur
   collaboration ([Sud Radio / AFP, 18/11/2026](https://www.sudradio.fr/sport-rugby/sport/candidature-de-teddy-riner-jusquou-est-ce-tenable-pour-ses-sponsors)).
   Un sportif ambassadeur peut devenir un acteur politique en cours de contrat.
2. **La chaleur menace le tennis d'été.** L'Engie Open de Périgueux a été annulé pour canicule (ici, 21/06/2026,
   titre du corpus) ; « canicule / incendies » culmine à 30 titres en juillet (données :
   data/processed/items_press.jsonl, famille canicule, n=91). ENGIE développe les réseaux de froid (100 études
   avec Villes de France, juillet 2026, titres du corpus) : un lien énergie ↔ confort des joueurs et du public.
3. **L'IA entre dans le sponsoring et l'énergie.** Wimbledon crée une catégorie de sponsoring dédiée à l'IA
   juridique (Sport Business Club, 18/11/2026, titre) ; ENGIE–Google (data center, 13/11/2026) ;
   TotalEnergies–Mistral AI (15/09/2026). Le récit « énergie des données » est disponible.
4. **Le sport féminin, terrain des énergéticiens.** TotalEnergies passe au cyclisme féminin pour 5 ans ;
   ENGIE a son circuit Engie Open, et les « Trophées du tennis féminin » de novembre 2026 sont couverts
   (We Love Tennis, Tennis Actu, 16–18/11/2026, titres). ENGIE a là un actif légitime peu relié à RG.
5. **Confiance client.** Fuite de données via l'outil des démarcheurs et faux conseillers : risque de
   commentaires « arnaque » sous les posts et de faux comptes ENGIE pendant le tournoi
   ([Le Monde Informatique, 29/10/2026](https://www.lemondeinformatique.fr/actualites/lire-une-cyberattaque-expose-les-donnees-personnelles-de-clients-d-engie-100888.html)).
6. **Fronde locale contre les data centers et les projets solaires.** « Fronde contre les data centers : les
   nouvelles éoliennes de 2027 ? » (Libération, 01/07/2026, titre) ; opposants au projet solaire d'ENGIE à
   Curbans (Alpes 1, 20/11/2026, titre). Les projets ENGIE peuvent devenir des sujets locaux de campagne.
7. **RG, lieu d'affaires et de politique.** Le débat du Medef au stade (27/08/2026) installe RG comme scène
   économique et politique : utile pour le BtoB (H3), mais l'hospitalité RG 2027 tombera juste après l'élection.

## Sources

**Données** : `data/processed/items_press.jsonl` (13 259 lignes, 13 244 après dédoublonnage titre+média) ;
`data/analysis/presse_volumes.csv` ; `data/analysis/presse_gdelt_timelines.csv` (vide). Les titres du corpus
cités « titre » n'ont pas de lien réel (Google News masque l'URL).

**Pages ouvertes — tendances et pics**
- [RTÉ / Reuters, 21/04/2026 — AIE, crise énergétique](https://www.rte.ie/news/business/2026/0421/1569355-iran-war-causing-biggest-energy-crisis-in-history-iea/)
- [Euronews, 10/07/2026 — AIE, électrification et réseaux](https://fr.euronews.com/my-europe/2026/07/10/energies-une-grave-erreur-de-croire-leurope-tiree-daffaire-dit-le-chef-de-laie-a-euronews)
- [Dossier de presse « Plan d'électrification », avril 2026](https://www.ecologie.gouv.fr/sites/default/files/documents/20260423_DP_PLanElectrification.pdf)
- [AFP / Connaissance des Énergies, 07/11/2026 — tarifs stables cet hiver](https://www.connaissancedesenergies.org/afp/tarifs-de-lelectricite-pour-les-particuliers-stables-jusqua-la-fin-de-lhiver-selon-le-pdg-dedf-261107)
- [Maire-info, 13/02/2026 — PPE3 publiée](https://www.maire-info.com/energie/la-programmation-pluriannuelle-de-lenergie-enfin-publiee-le-soutien-aux-energies-renouvelables-maintenu-art26-30480)
- [Connaissance des Énergies — contenu de la PPE3](https://www.connaissancedesenergies.org/ppe-3-ce-que-contient-la-feuille-de-route-tant-attendue?sstc=u82381nl183411)
- [CRE, 12/02/2026 — communiqué PPE3](https://www.cre.fr/fileadmin/Documents/Communiques_de_presse/2026/260212_CP_CRE_PPE.pdf)
- [L'Info Durable, 24/09/2026 — SER, bouclier énergétique](https://www.linfodurable.fr/presidentielle-la-filiere-renouvelable-lance-lidee-dun-bouclier-energetique-59104)
- [ENGIE, 04/09/2026 — 10,7 GW de stockage](https://en.newsroom.engie.com/news/engie-exceeds-10-gw-of-storage-capacity-worldwide-driven-by-summer-growth-in-bess-across-europe-72a2a-314df.html) (source de la marque)
- [AFP / Connaissance des Énergies, 13/10/2026 — biométhane au Havre](https://www.connaissancedesenergies.org/afp/engie-veut-produire-du-biomethane-au-havre-pour-la-flotte-de-cma-cgm-261013)
- [Enerdata, 27/02/2026 — UK Power Networks](https://www.enerdata.net/publications/daily-energy-news/french-engie-acquires-uk-power-networks-eur12bn-deal-uk.html)
- [AFP / Connaissance des Énergies, 30/04/2026 — nucléaire belge](https://www.connaissancedesenergies.org/afp/la-belgique-veut-prendre-le-controle-de-ses-centrales-nucleaires-va-negocier-avec-engie-260430)
- [Le Monde Informatique, 29/10/2026 — fuite de données](https://www.lemondeinformatique.fr/actualites/lire-une-cyberattaque-expose-les-donnees-personnelles-de-clients-d-engie-100888.html)
- [Économie Matin, 16/09/2026 — assignation « gaz vert »](https://www.economiematin.fr/engie-assignee-justice-gaz-vert)
- [MoneyVox, 09/2026 — aide de 75 €](https://www.moneyvox.fr/energie/actualites/110527/cheque-energie-un-versement-exceptionnel-de-75-euros-pour-720-000-clients-engie)
- [L'Essentiel de l'Éco, 26/11/2026 — nationalisations du programme LFI](https://lessentieldeleco.fr/9789-nationalisations-la-liste-des-entreprises-visees-par-le-programme-de-melenchon/)
- [Reuters / Euronext, 18/11/2026 — ENGIE et la renationalisation](https://live.euronext.com/en/financial-news/frances-engie-chief-rejects-nationalisation-call-presidential-hopeful-melenchon)
- [AFP / Connaissance des Énergies, 21/04/2026 — ENGIE et le RN](https://www.connaissancedesenergies.org/afp/la-dirigeante-dengie-denonce-des-idees-du-rn-mauvaises-pour-la-france-260421)
- [EDF, 02/07/2026 — Alpes 2030](https://www.edf.fr/groupe-edf/espaces-dedies/journalistes/tous-les-communiques-de-presse/edf-devient-fournisseur-officiel-d-electricite-bas-carbone-et-partenaire-fondateur-des-jeux-olympiques-et-paralympiques-d-hiver-alpes-2030) (source de la marque)
- [Cyclingnews, 11/2026 — Xefi remplace TotalEnergies](https://www.cyclingnews.com/pro-cycling/teams-riders/totalenergies-becomes-xefi-as-new-title-sponsor-steps-in-to-save-french-team/)
- [Escape Collective, 16/11/2026 — TotalEnergies et FDJ United](https://escapecollective.com/totalenergies-becomes-title-sponsor-of-vollerings-fdj-united-suez-squad/)
- [Clubic, 17/09/2026 — EDF et BYD](https://www.clubic.com/actualite-630226-edf-somme-par-le-gouvernement-de-rompre-avec-byd-ce-que-cela-change.html)
- [Sud Radio / AFP, 18/11/2026 — sponsors de Teddy Riner](https://www.sudradio.fr/sport-rugby/sport/candidature-de-teddy-riner-jusquou-est-ce-tenable-pour-ses-sponsors)
- [rolandgarros.com, 24/05/2026 — BNP Paribas](https://www.rolandgarros.com/fr-fr/article/roland-garros-bnp-paribas-renouvellement-partenariat-histoire-2032)
- [engie.com — partenaire de Roland-Garros](https://www.engie.com/en/partner-french-open) (source de la marque)
- [Euronews, 28/08/2026 — débat au stade Roland-Garros](https://fr.euronews.com/2026/08/28/presidentielle-de-2027-a-roland-garros-les-candidats-croisent-le-fer-sur-leconomie)

**Pages ouvertes — présidentielle**
- [service-public.gouv.fr — dates du scrutin](https://www.service-public.gouv.fr/particuliers/actualites/A15053?lang=fr)
- [Toute l'Europe, 03/12/2026](https://www.touteleurope.eu/vie-politique-des-etats-membres/presidentielle-2027-qui-sont-les-candidats-deja-declares/) ·
  [presidentielle-france.fr, 08/12/2026](https://presidentielle-france.fr/candidats/) ·
  [poligraph.fr, 07/12/2026](https://poligraph.fr/elections/presidentielle-2027/candidats) ·
  [data.gouv.fr (Hémicycle), 03/12/2026](https://www.data.gouv.fr/datasets/candidats-a-lelection-presidentielle-2027-liste-partis-et-sources)
- [Selectra, 17/11/2026](https://selectra.info/energie/actualites/marche/presidentielle-2027-facture-electricite-candidats) ·
  [Bourse Inside, 19/11/2026](https://bourseinside.fr/?p=15887) ·
  [ECOinfos, 28/08/2026](https://www.les-energies-renouvelables.eu/article/actualites/energies/ce-que-chaque-candidat-a-la-presidentielle-veut-faire-a-votre-facture-electricite-1719/) ·
  [votons-2027, thème climat](https://votons-2027.fr/themes/climat)
- Fiches « climat » votons-2027 ouvertes le 08/12/2026 (même gabarit d'URL `votons-2027.fr/candidats/<nom>/programme/climat`) :
  Arthaud, Asselineau, Attal, Batho, Bertrand, Branco, Cazeneuve, Dupont-Aignan, Egger, Glucksmann, Kazib, Le Pen,
  Lisnard, Mélenchon, Mikolajczak, Philippe, Philippot, Polony, Retailleau, Riner, Roussel, Tondelier, de Villepin,
  Zemmour ; [fiche programme de S. Labib](https://votons-2027.fr/candidats/labib/programme). Absentes ou en erreur :
  Becht, Billetdoux, Chevé, Collovati, Durif, Lalanne, Legendre, Markovic, Mathieu, Mlekuz, Platret, Rohou.
- Pages par candidat : liens dans le tableau des positions et dans la liste des candidats.

**Pages bloquées ou en erreur** (non utilisées) : franceinfo, liste des candidats (robots) ; hemicycle-france.fr
(autorisation non accordée à temps) ; Le Temps (N. Polony), RCF (MEI), Reporterre (Équinoxe), info.gouv.fr
(mesures de crise) : erreur du site ; fr.wikipedia.org : copie d'avril 2025, non utilisée.

## Limites

- **Titres seulement.** Google News ne donne ni texte ni lien réel ; les sujets et la tonalité viennent des titres.
  Les faits marquants ont été vérifiés sur les pages ouvertes listées ; les autres faits sont signalés « titre ».
- **Volumes plafonnés.** Environ 100 articles par requête et par mois (44 couples requête × mois sur 269 à 90 ou
  plus) : les volumes sont des minima et ne se comparent pas d'un thème à l'autre.
- **Bruit des requêtes.** « EDF sponsoring » : 67 titres sur 140 parlent de l'équipe de France de football.
  Thème présidentielle : 325 titres sur 2 414 (13,5 %) concernent David Lisnard ou son parti « Nouvelle Énergie »
  (le mot « énergie » déclenche la requête), 79 le nucléaire iranien ; seuls 147 (6,1 %) croisent présidentielle
  et énergie (données : data/processed/items_press.jsonl, theme=presidentielle, n=2 414).
- **Presse francophone, pas seulement française** (Belgique, Tunisie, Maghreb) ; **sources propriétaires
  incluses** (Newsroom ENGIE, FFT, site de Roland-Garros, EDF, TotalEnergies), exclues seulement pour la section ENGIE.
- **Pas de GDELT** : la tonalité est un pré-étiquetage lexical sur titres (accord 34/40 au contrôle manuel),
  pas une mesure.
- **Normalisation corrigée.** Une première version perdait les titres écrits avec une apostrophe typographique
  (« d’Engie ») : la base ENGIE est passée de 692 à 746 titres après correction ; tous les chiffres de ce rapport
  sont calculés avec la normalisation corrigée.
- **Présidentielle.** La liste bouge (vote des Écologistes du 10 au 13 décembre, officialisation de X. Bertrand,
  décision de F. Hollande, parrainages jusqu'au 12 mars 2027). L'absence de position dans le tableau signifie
  « non trouvée avec ce protocole », pas « inexistante ». Beaucoup de positions sont lues via un intermédiaire
  (ECOinfos, Selectra, votons-2027) ; votons-2027, dont l'éditeur n'est pas identifié, n'est utilisé que comme
  renvoi vers l'URL du candidat qu'il cite, et ses résumés n'ont pas été comparés mot à mot aux documents
  d'origine. Plusieurs documents de campagne ne sont pas datés (« n.d. »). La couverture inégale des candidats
  reflète leur production de programme et l'attention des médias, pas l'effort de recherche, identique pour tous.
- **Statut de M. Tondelier.** Sa fiche [votons-2027](https://votons-2027.fr/candidats/tondelier/programme/climat)
  (consultée le 08/12/2026) indique « N'est plus candidat depuis le 30 novembre 2026 — soutient Jean-Luc Mélenchon ».
  Les trois suivis utilisés pour la liste la comptent encore parmi les candidats déclarés :
  [Toute l'Europe](https://www.touteleurope.eu/vie-politique-des-etats-membres/presidentielle-2027-qui-sont-les-candidats-deja-declares/)
  (03/12/2026, candidature soumise au vote des adhérents du 10 au 13/12),
  [presidentielle-france.fr](https://presidentielle-france.fr/candidats/) (08/12/2026) et
  [poligraph.fr](https://poligraph.fr/elections/presidentielle-2027/candidats) (07/12/2026). La règle « 2 suivis sur
  3 » la retient ; son statut est à confirmer après le vote des adhérents avant toute réutilisation.
- **Corpus arrêté au 1er décembre 2026** ; recherche web au 8 décembre 2026. L'échéance belge du 12 décembre
  et le vote des Écologistes ne sont pas couverts.
