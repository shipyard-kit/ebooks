#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="${HOME}/.local/bin:${PATH}"
V="${BOOK_VERSION:-$(cat VERSION)}"; export BOOK_VERSION="$V"

mkdir -p dist

echo "==> Building 01-IaC (HTML -> Chrome -> PyMuPDF)"
python3 01-iac/src/build.py

echo "==> Building 04-GitOps (Typst)"
typst compile --root 04-gitops 04-gitops/src/main.typ "dist/04-GitOps与渐进发布解决方案-v1.1.pdf"

echo "==> Merging into dist/devops-solutions-${V}.pdf"
python3 - <<PY
from pypdf import PdfWriter
w = PdfWriter()
for p in ("dist/01-IaC-DevOps解决方案-v1.0.pdf", "dist/04-GitOps与渐进发布解决方案-v1.1.pdf"):
    w.append(p)
with open("dist/devops-solutions-${V}.pdf", "wb") as f:
    w.write(f)
PY
pdfinfo "dist/devops-solutions-${V}.pdf" | grep -E '^(Pages|Page size):' || true
