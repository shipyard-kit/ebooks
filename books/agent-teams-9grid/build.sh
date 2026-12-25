#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
V="${BOOK_VERSION:-$(cat VERSION)}"; export BOOK_VERSION="$V"

[ -x ./fetch-assets.sh ] && ./fetch-assets.sh
mkdir -p dist

(cd sellable-collection && python3 build.py)
cp "sellable-collection/别再折腾AI工作台-参考这9宫格AI流水线.pdf" "dist/agent-teams-9grid-${V}.pdf"
rm -f "sellable-collection/别再折腾AI工作台-参考这9宫格AI流水线.pdf"
