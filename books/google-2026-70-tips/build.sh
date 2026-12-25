#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
V="${BOOK_VERSION:-$(cat VERSION)}"; export BOOK_VERSION="$V"

[ -x ./fetch-assets.sh ] && ./fetch-assets.sh
mkdir -p dist

python3 build_pdf.py
python3 gpt-codex-deepseek-dsh/build_pdf.py
python3 solution-pdfs/chatgpt/build.py
python3 solution-pdfs/dsh/build.py
python3 solution-pdfs/google/build_solution.py

cp "Google-2026年70条实用AI技巧与提示词-中文版.pdf" "dist/google-2026-70-tips-${V}.pdf"
cp "gpt-codex-deepseek-dsh/GPT-Codex与DeepSeek-DSH-8大场景实操补充手册.pdf" "dist/"
cp "solution-pdfs/2026年度-ChatGPT-AI实用技巧-图文解决方案.pdf" "dist/"
cp "solution-pdfs/2026年度-DSH-AI实用技巧-图文解决方案.pdf" "dist/"
cp "solution-pdfs/2026年度-Google-AI实用技巧-图文解决方案.pdf" "dist/"
rm -f "Google-2026年70条实用AI技巧与提示词-中文版.pdf"       "gpt-codex-deepseek-dsh/GPT-Codex与DeepSeek-DSH-8大场景实操补充手册.pdf"       "solution-pdfs/"*.pdf
