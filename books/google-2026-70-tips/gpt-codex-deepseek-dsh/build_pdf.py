#!/usr/bin/env python3
import re, subprocess, unicodedata
from pathlib import Path
import markdown
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
MD = ROOT / "GPT-Codex与DeepSeek-DSH-8大场景实操补充手册.md"
HTML = ROOT / "book.html"
PDF = ROOT / "GPT-Codex与DeepSeek-DSH-8大场景实操补充手册.pdf"

SECTIONS = [
    ("overview", "开篇总览：三大生态分工对照", "开篇总览"),
    ("第一部分", "办公协作与文档效率", "对应 Google 第 1–9 条"),
    ("第二部分", "个人助手、语音与多步代办", "对应 Google 第 10–19 条"),
    ("第三部分", "学习、研究与语言练习", "对应 Google 第 20–26 条"),
    ("第四部分", "编程、应用构建与本地开源模型", "对应 Google 第 27–33 条"),
    ("第五部分", "购物、理财、穿搭与居家生活", "对应 Google 第 34–47 条"),
    ("第六部分", "旅行规划、导航与出行", "对应 Google 第 48–55 条"),
    ("第七部分", "照片、视频与图像创作", "对应 Google 第 56–61 条"),
    ("第八部分", "家庭守护、反诈与账号安全", "对应 Google 第 62–70 条"),
    ("closing", "结语：一张可以带走的分工纸条", "结语"),
]

CSS = r"""
@page {
  size: A4;
  margin: 16mm 15mm 16mm 15mm;
  @top-left {
    content: "举一反三 · GPT / Codex 与 DeepSeek / DSH 8 大场景实操补充";
    font-family: "Noto Sans CJK SC", sans-serif;
    font-size: 8.5pt;
    color: #8a8178;
  }
  @bottom-center {
    content: counter(page);
    font-family: "Noto Sans CJK SC", sans-serif;
    font-size: 9pt;
    color: #6f675f;
  }
}
@page:first {
  margin: 0;
  @top-left { content: none; }
  @bottom-center { content: none; }
}
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body {
  font-family: "Noto Sans CJK SC", "Noto Serif CJK SC", sans-serif;
  color: #2b2724;
  font-size: 10.4pt;
  line-height: 1.56;
  background: white;
}
.cover {
  width: 210mm;
  height: 297mm;
  break-after: page;
  background: #f6f1e8;
  position: relative;
  overflow: hidden;
  padding: 26mm 22mm 22mm 22mm;
}
.cover .rule { width: 28mm; height: 3px; background: #c45c26; margin-bottom: 9mm; }
.cover .kicker {
  font-size: 11pt;
  letter-spacing: 0.16em;
  color: #8a5a3a;
  margin: 0 0 7mm 0;
}
.cover h1 {
  font-family: "Noto Serif CJK SC", serif;
  font-weight: 700;
  font-size: 32pt;
  line-height: 1.28;
  margin: 0 0 6mm 0;
  color: #241f1c;
}
.cover h1 em { font-style: normal; color: #c45c26; }
.cover .sub {
  font-size: 12.5pt;
  color: #5c534c;
  margin: 0 0 10mm 0;
  line-height: 1.6;
}
.cover .grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 3.6mm;
  margin-top: 3mm;
}
.cover .cell {
  background: rgba(255,255,255,0.72);
  border: 1px solid #e4d8c8;
  border-radius: 3mm;
  padding: 3.6mm 4.4mm;
}
.cover .cell .no { color: #c45c26; font-size: 9pt; letter-spacing: 0.08em; }
.cover .cell .name { font-size: 11.5pt; font-weight: 700; margin-top: 0.8mm; }
.cover .cell .range { color: #7a7068; font-size: 9.2pt; margin-top: 0.4mm; }
.cover .foot {
  position: absolute;
  left: 22mm; right: 22mm; bottom: 16mm;
  color: #6e655d;
  font-size: 10pt;
  border-top: 1px solid #e0d3c3;
  padding-top: 4mm;
}
.toc { break-after: page; }
.toc h2 {
  font-family: "Noto Serif CJK SC", serif;
  font-size: 22pt;
  margin: 2mm 0 7mm 0;
}
.toc ol { list-style: none; padding: 0; margin: 0; }
.toc li {
  display: flex;
  align-items: baseline;
  gap: 3mm;
  padding: 3.1mm 0;
  border-bottom: 1px solid #eee6dc;
  font-size: 12pt;
}
.toc .label { white-space: nowrap; }
.toc .dots { flex: 1; border-bottom: 1px dotted #cbbba8; transform: translateY(-1.5mm); }
.toc .pg { font-variant-numeric: tabular-nums; color: #5c534c; min-width: 8mm; text-align: right; }
.toc .note {
  margin-top: 8mm;
  padding: 3.5mm 4.5mm;
  background: #faf7f2;
  border-left: 3px solid #c45c26;
  color: #5c534c;
  font-size: 9.6pt;
}
main > blockquote {
  margin: 0 0 5mm 0;
  padding: 3mm 4mm;
  background: #faf7f2;
  border-left: 3px solid #c45c26;
  color: #5c534c;
  font-size: 9.5pt;
}
main > blockquote p { margin: 0 0 1mm 0; }
h2 {
  break-after: avoid;
  page-break-after: avoid;
  break-inside: avoid;
  font-family: "Noto Serif CJK SC", serif;
  font-size: 18.5pt;
  line-height: 1.32;
  margin: 7mm 0 3.5mm 0;
  padding-bottom: 2mm;
  border-bottom: 2px solid #eadfce;
  color: #241f1c;
}
h3 {
  break-after: avoid;
  page-break-after: avoid;
  font-size: 13pt;
  margin: 5mm 0 2.4mm 0;
  color: #8a4b22;
}
p { margin: 0 0 2.4mm 0; orphans: 3; widows: 3; }
ul, ol { margin: 0 0 3mm 0; padding-left: 5.5mm; }
li { margin: 0 0 1.2mm 0; }
table {
  width: 100%;
  border-collapse: collapse;
  margin: 2mm 0 4mm 0;
  font-size: 8.1pt;
  line-height: 1.38;
}
th, td {
  border: 1px solid #e4d8c8;
  padding: 1.35mm 1.8mm;
  vertical-align: top;
  text-align: left;
}
th { background: #f6f1e8; font-weight: 700; }
th:first-child, td:first-child { width: 16mm; white-space: nowrap; }
h2 { font-size: 17.5pt; }
#overview-anchor { break-before: auto; }
tr { break-inside: avoid; page-break-inside: avoid; }
code {
  font-family: "Noto Sans CJK SC", monospace;
  font-size: 9pt;
  background: #f4efe7;
  padding: 0 1mm;
  border-radius: 1mm;
}
blockquote {
  break-inside: avoid;
  page-break-inside: avoid;
  margin: 1.4mm 0 3mm 0;
  padding: 2.2mm 3.2mm;
  background: #f4efe7;
  border-radius: 1.6mm;
  color: #3a342f;
  font-size: 9.5pt;
  line-height: 1.55;
}
blockquote p { margin: 0; }
strong { font-weight: 700; }
"""

COVER_CELLS = [
    ("第一部分", "办公协作与文档效率", "对应 Google 第 1–9 条"),
    ("第二部分", "个人助手、语音与多步代办", "对应 Google 第 10–19 条"),
    ("第三部分", "学习、研究与语言练习", "对应 Google 第 20–26 条"),
    ("第四部分", "编程、应用构建与本地开源模型", "对应 Google 第 27–33 条"),
    ("第五部分", "购物、理财、穿搭与居家生活", "对应 Google 第 34–47 条"),
    ("第六部分", "旅行规划、导航与出行", "对应 Google 第 48–55 条"),
    ("第七部分", "照片、视频与图像创作", "对应 Google 第 56–61 条"),
    ("第八部分", "家庭守护、反诈与账号安全", "对应 Google 第 62–70 条"),
]

def build(toc_pages):
    raw = MD.read_text()
    raw = re.sub(r"^# .*\n+", "", raw)
    body = markdown.markdown(raw, extensions=["extra", "sane_lists", "tables"])
    body = body.replace("<h2>开篇总览：三大生态分工对照</h2>", '<h2 id="overview-anchor">开篇总览：三大生态分工对照</h2>', 1)
    cells = []
    for part, name, rng in COVER_CELLS:
        cells.append(f'<div class="cell"><div class="no">{part}</div><div class="name">{name}</div><div class="range">{rng}</div></div>')
    labels = [("导语：怎么对照着读", "intro")]
    for key, name, extra in SECTIONS:
        if key == "overview":
            labels.append((name, key))
        elif key == "closing":
            labels.append((name, key))
        else:
            labels.append((f"{key}　{name}", key))
    toc_items = []
    for label, key in labels:
        pg = toc_pages.get(key, "·")
        toc_items.append(f'<li><span class="label">{label}</span><span class="dots"></span><span class="pg">{pg}</span></li>')
    html = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>举一反三：GPT / Codex 与 DeepSeek / DSH 8 大场景实操补充手册</title>
<style>{CSS}</style></head><body>
<section class="cover">
  <div class="rule"></div>
  <p class="kicker">GOOGLE 70 条技巧 · 姊妹篇</p>
  <h1>举一反三<br><em>GPT / Codex</em> 与<br>DeepSeek / DSH<br>8 大场景实操补充</h1>
  <p class="sub">沿用 Google 2026 年 70 条技巧的同一分类与顺序<br>补齐另外两大主力生态的对应做法、提示词与分工建议</p>
  <div class="grid">{''.join(cells)}</div>
  <div class="foot">对照 Google《70 of our most helpful tips and prompts of 2026》中文版<br>整理于 2026 年 12 月 · 只写公开能力与可复用工作流</div>
</section>
<section class="toc">
  <h2>目录</h2>
  <ol>{''.join(toc_items)}</ol>
  <div class="note">页码为正文实际页。每个场景都按「分工建议 → GPT / Codex 实操 → DeepSeek / DSH 实操」排列，便于和 Google 70 条逐段对照。</div>
</section>
<main>
{body}
</main>
</body></html>"""
    HTML.write_text(html)

def render():
    subprocess.check_call([
        "google-chrome", "--headless", "--no-sandbox", "--disable-gpu",
        "--no-pdf-header-footer", "--generate-pdf-document-outline",
        "--run-all-compositor-stages-before-draw",
        f"--print-to-pdf={PDF}", str(HTML)
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def locate():
    reader = PdfReader(str(PDF))
    found = {}
    for i, page in enumerate(reader.pages, 1):
        if i < 3:
            continue
        text = unicodedata.normalize("NFKC", page.extract_text() or "")
        compact = re.sub(r"\s+", "", text)
        if "intro" not in found and "怎么对照着读" in compact:
            found["intro"] = i
        if "overview" not in found and "开篇总览" in compact and "三大生态分工对照" in compact:
            found["overview"] = i
        for key, name, extra in SECTIONS:
            if key in ("overview", "closing"):
                continue
            if key not in found and (key + ":" + name) in compact:
                found[key] = i
        if "closing" not in found and "一张可以带走的分工纸条" in compact:
            found["closing"] = i
    return found, len(reader.pages)

def main():
    toc = {}
    pages = 0
    for round_i in range(5):
        build(toc)
        render()
        found, pages = locate()
        print("round", round_i, "pages", pages, "found", found)
        if found == toc and len(found) >= 11:
            break
        toc = found
    print("PDF", PDF, "pages", pages)

if __name__ == "__main__":
    main()
