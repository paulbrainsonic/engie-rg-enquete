# Outils open source utilisés ou disponibles

| Outil | Dépôt | Licence | Rôle dans l'enquête | Où il tourne |
|---|---|---|---|---|
| trafilatura | [adbar/trafilatura](https://github.com/adbar/trafilatura) | Apache-2.0 | Texte des articles et des pages | GitHub Actions / local |
| feedparser | [kurtmckee/feedparser](https://github.com/kurtmckee/feedparser) | BSD | Flux Google News | GitHub Actions / local |
| changedetection.io | [dgtlmoon/changedetection.io](https://github.com/dgtlmoon/changedetection.io) | Apache-2.0 | Surveillance des newsrooms et programmes | Docker local |
| 4CAT | [digitalmethodsinitiative/4cat](https://github.com/digitalmethodsinitiative/4cat) | MPL-2.0 | Base d'analyse visuelle (facultative), imports Zeeschuimer | Docker local (`outils/4cat-docker`) |
| Zeeschuimer | [digitalmethodsinitiative/zeeschuimer](https://github.com/digitalmethodsinitiative/zeeschuimer) | MPL-2.0 | Collecte manuelle de secours (TikTok, Instagram, X, Threads) | Firefox |
| BERTopic | [MaartenGr/BERTopic](https://github.com/MaartenGr/BERTopic) | MIT | Thèmes émergents (volets II et IV) | Local |
| Media Cloud client | [mediacloud/api-client](https://github.com/mediacloud/api-client) | Apache-2.0 | Archive presse par collection | GitHub Actions / local |
| crawl4ai | [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | Apache-2.0 | Pages dynamiques (si trafilatura ne suffit pas) | Local |
| Instaloader, yt-dlp, youtube-comment-downloader | [instaloader](https://github.com/instaloader/instaloader), [yt-dlp](https://github.com/yt-dlp/yt-dlp), [egbertbouman](https://github.com/egbertbouman/youtube-comment-downloader) | MIT / Unlicense | Secours si ScrapeCreators échoue | Local |
| CLI et skills ScrapeCreators | [scrapecreators-cli](https://github.com/ScrapeCreators/scrapecreators-cli), [social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills) | MIT | Vérifications ponctuelles, méthodes d'analyse | Local / agents |

ScrapeCreators lui-même est un service payant (API), pas un outil open source.

## Zeeschuimer en 4 étapes

1. `bash outils/installer_outils.sh --zeeschuimer`, puis ouvrir `outils/zeeschuimer.xpi` avec Firefox.
2. Activer la capture pour la plateforme voulue, recharger la page, faire défiler (profil, hashtag, recherche).
3. Exporter en `.ndjson`.
4. `python -m enquete import-zeeschuimer export.ndjson --org engie` : les données rejoignent la base,
   pseudonymisées comme les autres.

## Règles d'usage

- Comptes dédiés à l'enquête pour toute collecte connectée, volumes modestes : le scraping est
  contraire aux conditions d'utilisation des plateformes.
- Jamais de données brutes dans Git (`data/raw/` est ignoré) ; suppression à la fin de la mission.
