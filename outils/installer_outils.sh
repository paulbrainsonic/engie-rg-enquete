#!/usr/bin/env bash
# Installe les outils open source sur ton ordinateur (macOS ou Linux).
# Usage : bash outils/installer_outils.sh [--extra] [--analyse] [--4cat] [--zeeschuimer]
set -euo pipefail
cd "$(dirname "$0")/.."

echo "→ Environnement Python (.venv)"
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

for arg in "$@"; do
  case "$arg" in
    --extra)
      echo "→ Options : Media Cloud, décodeur Google News, collectes de secours, crawl4ai"
      pip install -r requirements-extra.txt
      crawl4ai-setup || echo "  (crawl4ai-setup a échoué : relancer à la main si besoin)"
      ;;
    --analyse)
      echo "→ BERTopic (PyTorch + modèle multilingue, ~1 Go)"
      pip install -r requirements-analyse.txt
      ;;
    --4cat)
      echo "→ 4CAT (Docker) : http://localhost après démarrage"
      cp -n outils/4cat-docker/4cat.env.exemple outils/4cat-docker/.env || true
      echo "  Pense à changer POSTGRES_PASSWORD dans outils/4cat-docker/.env"
      (cd outils/4cat-docker && docker compose up -d)
      ;;
    --zeeschuimer)
      echo "→ Zeeschuimer : téléchargement de la dernière version signée (.xpi pour Firefox)"
      url=$(curl -s https://api.github.com/repos/digitalmethodsinitiative/zeeschuimer/releases/latest \
            | python3 -c "import json,sys; a=json.load(sys.stdin)['assets']; print(next(x['browser_download_url'] for x in a if x['name'].endswith('.xpi')))")
      curl -L -o outils/zeeschuimer.xpi "$url"
      echo "  Ouvre outils/zeeschuimer.xpi avec Firefox pour l'installer."
      ;;
  esac
done

if command -v npm >/dev/null 2>&1; then
  echo "→ CLI ScrapeCreators (npx scrapecreators …)"
  npm install --silent
fi

[ -f .env ] || { cp .env.example .env; echo "→ .env créé : renseigne SCRAPECREATORS_API_KEY et PSEUDO_SALT"; }
echo "Terminé. Active l'environnement avec : source .venv/bin/activate"
