#!/usr/bin/env bash
# Publica fichas de racks.
#
#   tools/publicar.sh                                  # solo publica lo que ya hay en racks/
#   tools/publicar.sh ~/Obsidian/Racks                 # copia *.md de esa carpeta y publica
#   tools/publicar.sh gdrive:Racks                     # idem desde un remoto rclone (gdrive:/onedrive:)
#   DRY_RUN=1 tools/publicar.sh ~/Obsidian/Racks       # sin hacer push
#
# Ignora los ficheros que empiezan por "_" (plantillas) y cualquier cosa que no sea .md.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
ORIGEN="${1:-}"

if [[ -n "$ORIGEN" ]]; then
  if [[ "$ORIGEN" == *:* ]]; then
    echo "== trayendo .md desde rclone $ORIGEN"
    rclone copy "$ORIGEN" racks/ --include "*.md" --exclude "_*" --stats-one-line
  else
    if [[ ! -d "$ORIGEN" ]]; then
      echo "error: no existe la carpeta $ORIGEN" >&2
      exit 1
    fi
    echo "== trayendo .md desde $ORIGEN"
    find "$ORIGEN" -maxdepth 1 -name "*.md" ! -name "_*" -exec cp -v {} racks/ \;
  fi
fi

echo "== construyendo sitio"
make build >/dev/null

git add -A
if git diff --cached --quiet; then
  echo "sin cambios: nada que publicar"
  exit 0
fi

git commit -qm "fichas: actualizacion $(date +%F_%H:%M)"
if [[ "${DRY_RUN:-0}" == "1" ]]; then
  echo "DRY_RUN: commit local hecho, sin push"
  git --no-pager log --oneline -1
  exit 0
fi
git push -q
echo "publicado: https://racks-dc.github.io/racks/  (1 min para que aparezca)"
