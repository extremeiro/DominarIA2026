#!/usr/bin/env bash
# Uso: ./scripts/new-chapter.sh NN parte-XX "Título del capítulo"
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
N=$(printf "%02d" "$1"); P="$2"; T="$3"
SLUG=$(echo "$T" | iconv -f utf8 -t ascii//TRANSLIT | tr 'A-Z ' 'a-z-' | tr -cd 'a-z0-9-' | cut -c1-40)
F="$ROOT/manuscript/$P/cap-$N-$SLUG.md"
[ -e "$F" ] && { echo "Ya existe: $F"; exit 1; }
sed -e "s/XX/$N/g" -e "s/TÍTULO/$T/g" "$ROOT/templates/capitulo.md" > "$F"
mkdir -p "$ROOT/prompts/cap-$N"
echo "Creado $F"
