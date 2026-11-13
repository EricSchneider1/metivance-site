#!/usr/bin/env bash
# Recopie le site généré (Site web Claude/site-v3/public) dans ce dépôt, puis commit et push.
# Usage : bash metivance-site/publier.sh "Message de commit"
set -euo pipefail
ICI="$(cd "$(dirname "$0")" && pwd)"
SOURCE="$ICI/../Site web Claude/site-v3/public"
MESSAGE="${1:-Met à jour le site}"

[ -f "$SOURCE/index.html" ] || { echo "Site introuvable : lancez d'abord site-v3/outils/build.py"; exit 1; }

cd "$ICI"
# Supprime l'ancien contenu, en gardant les fichiers propres au dépôt.
find . -mindepth 1 -maxdepth 1 \
  ! -name .git ! -name .nojekyll ! -name CNAME ! -name README.md \
  ! -name publier.sh ! -name 'MISE-EN-LIGNE-*.md' \
  -exec rm -rf {} +
cp -r "$SOURCE/." .
rm -rf demo  # page interne, jamais publiée

git add -A
if git diff --cached --quiet; then echo "Rien à publier."; exit 0; fi
git commit -q -m "$MESSAGE"
git push -q
echo "Publié. GitHub Pages met en ligne en une à deux minutes."
