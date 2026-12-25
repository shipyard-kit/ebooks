#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="${HOME}/.local/bin:${PATH}"
V="${BOOK_VERSION:-$(cat VERSION)}"; export BOOK_VERSION="$V"

mkdir -p diagrams/src diagrams/png diagrams/svg diagrams/gif dist
echo "==> Rendering Graphviz/PIL architecture diagrams"
python3 scripts/render_diagrams.py >/dev/null
python3 scripts/render_book_diagrams.py >/dev/null

# Hand-authored Graphviz sources (Cua Driver special and stack/selection maps)
# are committed as .dot text. Render any that the generators above do not emit.
echo "==> Rendering committed Graphviz sources"
shopt -s nullglob
for dot in diagrams/src/*.dot; do
  name="$(basename "$dot" .dot)"
  if [ ! -s "diagrams/png/${name}.png" ]; then
    dot -Gdpi=160 -Tpng "$dot" -o "diagrams/png/${name}.png"
  fi
done

OUT_PDF="dist/illustrated-ai-agent-principles-${V}.pdf"
echo "==> Compiling Typst -> ${OUT_PDF}"
typst compile --root . src/main.typ "${OUT_PDF}"
pdfinfo "${OUT_PDF}" | grep -E '^(Pages|Page size):' || true
