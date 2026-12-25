#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="${HOME}/.local/bin:${PATH}"
V="${BOOK_VERSION:-$(cat VERSION)}"; export BOOK_VERSION="$V"

[ -x ./fetch-assets.sh ] && ./fetch-assets.sh

mkdir -p figures dist
if [ "${REDRAW_FIGURES:-0}" = "1" ] || [ "$(find figures -maxdepth 1 -name 'f*.png' | wc -l)" -lt 15 ]; then
  echo "==> Rendering explanatory figures f01-f15"
  for script in figs_original figs_extra figs_extra2 figs_extra3 figs_extra4 figs_extra5 figs_extra6 figs_quality; do
    (cd src && python3 "${script}.py" >/dev/null)
  done
fi

echo "==> Converting Markdown -> Typst"
python3 src/md2typ.py >/dev/null

OUT_PDF="dist/cloud-neutral-saas-${V}.pdf"
echo "==> Compiling Typst -> ${OUT_PDF}"
typst compile --root . build/book.typ "${OUT_PDF}"
pdfinfo "${OUT_PDF}" | grep -E '^(Pages|Page size):' || true
