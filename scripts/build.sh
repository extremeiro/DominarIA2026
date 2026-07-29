#!/usr/bin/env bash
# Genera DOCX, EPUB, PDF y HTML a partir del manuscrito.
# Requisitos: pandoc >= 3.x; para PDF: tectonic o texlive (xelatex).
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/exports"
mkdir -p "$OUT"

# Orden canónico del manuscrito
FILES=("$ROOT/manuscript/prologo.md")
for p in 00 01 02 03 04 05 06 07 08 09 10; do
  while IFS= read -r f; do FILES+=("$f"); done < <(find "$ROOT/manuscript/parte-$p" -name '*.md' | sort)
done
while IFS= read -r f; do FILES+=("$f"); done < <(find "$ROOT/manuscript/apendices" -name '*.md' | sort)

META=(--metadata title="Dominar la Inteligencia Artificial en 2026" \
      --metadata subtitle="De usuario a arquitecto de soluciones basadas en IA" \
      --metadata lang=es --toc --toc-depth=2 --number-sections)

pandoc "${FILES[@]}" "${META[@]}" -o "$OUT/DominarIA2026.docx"
pandoc "${FILES[@]}" "${META[@]}" -o "$OUT/DominarIA2026.epub"
pandoc "${FILES[@]}" "${META[@]}" -s -o "$OUT/DominarIA2026.html"
if command -v xelatex >/dev/null || command -v tectonic >/dev/null; then
  pandoc "${FILES[@]}" "${META[@]}" --pdf-engine="$(command -v tectonic >/dev/null && echo tectonic || echo xelatex)" -o "$OUT/DominarIA2026.pdf"
else
  echo "AVISO: sin motor LaTeX — PDF omitido (instala tectonic o texlive)."
fi
echo "Exportaciones en $OUT"
