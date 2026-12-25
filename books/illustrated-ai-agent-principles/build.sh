#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="${HOME}/.local/bin:${PATH}"
V="${BOOK_VERSION:-$(cat VERSION)}"; export BOOK_VERSION="$V"

mkdir -p diagrams/src diagrams/png diagrams/svg diagrams/gif dist
if [ "$(find diagrams/png -maxdepth 1 -name '*.png' | wc -l)" -lt 30 ]; then
  echo "==> Rendering Graphviz/PIL architecture diagrams"
  python3 scripts/render_diagrams.py >/dev/null
  python3 scripts/render_book_diagrams.py >/dev/null
fi

OUT_PDF="dist/illustrated-ai-agent-principles-${V}.pdf"
echo "==> Compiling Typst -> ${OUT_PDF}"
typst compile --root . src/main.typ "${OUT_PDF}"
pdfinfo "${OUT_PDF}" | grep -E '^(Pages|Page size):' || true
