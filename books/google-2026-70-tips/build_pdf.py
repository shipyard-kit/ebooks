#!/usr/bin/env python3
import re, subprocess, unicodedata, unicodedata
from pathlib import Path
import markdown
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent
MD = ROOT / "Google-2026年70条实用AI技巧与提示词-中文版.md"
HTML = ROOT / "book.html"
PDF = ROOT / "Google-2026年70条实用AI技巧与提示词-中文版.pdf"

SECTIONS = [
    ("第一部分", "办公协作与文档效率", "1–9"),
    ("第二部分", "个人助手、语音与多步代办", "10–19"),
    ("第三部分", "学习、研究与语言练习", "20–26"),
    ("第四部分", "编程、应用构建与本地开源模型", "27–33"),
    ("第五部分", "购物、理财、穿搭与居家生活", "34–47"),
    ("第六部分", "旅行规划、导航与出行", "48–55"),
    ("第七部分", "照片、视频与图像创作", "56–61"),
    ("第八部分", "家庭守护、反诈与账号安全", "62–70"),
]

CSS = r"""
@page {
  size: A4;
  margin: 16mm 15mm 16mm 15mm;
  @top-left {
    content: "Google 2026 年 70 条实用 AI 技巧与提示词 · 中文版";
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
  font-size: 10.6pt;
  line-height: 1.68;
  background: white;
}
.cover {
  width: 210mm;
  height: 297mm;
  break-after: page;
  background: #f6f1e8;
  position: relative;
  overflow: hidden;
  padding: 28mm 22mm 22mm 22mm;
}
.cover .rule { width: 28mm; height: 3px; background: #c45c26; margin-bottom: 10mm; }
.cover .kicker {
  font-size: 11pt;
  letter-spacing: 0.18em;
  color: #8a5a3a;
  margin: 0 0 8mm 0;
}
.cover h1 {
  font-family: "Noto Serif CJK SC", serif;
  font-weight: 700;
  font-size: 34pt;
  line-height: 1.28;
  margin: 0 0 6mm 0;
  color: #241f1c;
}
.cover .sub {
  font-size: 13pt;
  color: #5c534c;
  margin: 0 0 14mm 0;
  line-height: 1.6;
}
.cover .grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 4.2mm;
  margin-top: 4mm;
}
.cover .cell {
  background: rgba(255,255,255,0.72);
  border: 1px solid #e4d8c8;
  border-radius: 3mm;
  padding: 4.2mm 4.6mm;
}
.cover .cell .no { color: #c45c26; font-size: 9pt; letter-spacing: 0.08em; }
.cover .cell .name { font-size: 12pt; font-weight: 700; margin-top: 1mm; }
.cover .cell .range { color: #7a7068; font-size: 9.5pt; margin-top: 0.6mm; }
.cover .foot {
  position: absolute;
  left: 22mm; right: 22mm; bottom: 18mm;
  color: #6e655d;
  font-size: 10pt;
  border-top: 1px solid #e0d3c3;
  padding-top: 4mm;
}
.toc { break-after: auto; }
.toc h2 {
  font-family: "Noto Serif CJK SC", serif;
  font-size: 22pt;
  margin: 2mm 0 8mm 0;
}
.toc ol { list-style: none; padding: 0; margin: 0; }
.toc li {
  display: flex;
  align-items: baseline;
  gap: 3mm;
  padding: 3.4mm 0;
  border-bottom: 1px solid #eee6dc;
  font-size: 12pt;
}
.toc .label { white-space: nowrap; }
.toc .dots { flex: 1; border-bottom: 1px dotted #cbbba8; transform: translateY(-1.5mm); }
.toc .pg { font-variant-numeric: tabular-nums; color: #5c534c; min-width: 8mm; text-align: right; }
main > blockquote {
  margin: 6mm 0 3mm 0;
  padding: 3mm 4mm;
  background: #faf7f2;
  border-left: 3px solid #c45c26;
  color: #5c534c;
  font-size: 9.6pt;
}
main > blockquote p { margin: 0; }
.intro {
  background: #faf7f2;
  border-left: 3px solid #c45c26;
  padding: 4mm 5mm;
  margin: 0 0 7mm 0;
  color: #3d3732;
}
.part {
  break-before: auto;
  break-after: avoid;
  page-break-after: avoid;
  margin-top: 7mm;
  margin: 0 0 5mm 0;
  padding-bottom: 2.5mm;
  border-bottom: 2px solid #eadfce;
}
.part .eyebrow { color: #c45c26; font-size: 10pt; letter-spacing: 0.12em; margin: 0; }
.part h2 {
  font-family: "Noto Serif CJK SC", serif;
  font-size: 20pt;
  margin: 1mm 0 0 0;
  line-height: 1.3;
}
.tip {
  break-inside: avoid;
  page-break-inside: avoid;
  background: #fcfaf7;
  border: 1px solid #eee4d8;
  border-radius: 2.4mm;
  padding: 3.6mm 4.4mm 3.4mm 4.4mm;
  margin: 0 0 3.6mm 0;
}
.tip h3 {
  font-size: 12pt;
  line-height: 1.45;
  margin: 0 0 1.6mm 0;
  color: #241f1c;
}
.tip h3 .n {
  display: inline-block;
  min-width: 7.2mm;
  color: #c45c26;
  font-variant-numeric: tabular-nums;
}
.tip p { margin: 0 0 1.8mm 0; }
.tip p:last-child { margin-bottom: 0; }
.tip blockquote {
  margin: 1.6mm 0 1.8mm 0;
  padding: 2mm 3mm;
  background: #f4efe7;
  border-radius: 1.6mm;
  color: #3a342f;
  font-size: 9.6pt;
  line-height: 1.55;
}
.tip blockquote p { margin: 0; }
a { color: #1d4f8b; text-decoration: none; }
.closing {
  break-inside: avoid;
  margin-top: 4mm;
  padding: 4mm 5mm;
  background: #f6f1e8;
  border-radius: 2.4mm;
  color: #3d3732;
}
"""

def inline_tip_numbers(html: str) -> str:
    def repl(m):
        return f'<h3><span class="n">{m.group(1)}.</span> {m.group(2)}</h3>'
    return re.sub(r"<h3>(\d+)\.\s*(.*?)</h3>", repl, html)

def wrap_tips(html: str) -> str:
    parts = re.split(r"(?=<h3>)", html)
    out = [parts[0]]
    for chunk in parts[1:]:
        cut = len(chunk)
        for marker in ('<header class="part">', '<p class="closing">'):
            idx = chunk.find(marker)
            if idx != -1:
                cut = min(cut, idx)
        body, tail = chunk[:cut], chunk[cut:]
        out.append(f'<article class="tip">{body}</article>{tail}')
    return "".join(out)

def build(toc_pages: dict):
    raw = MD.read_text()
    # drop the markdown H1; cover carries the title
    raw = re.sub(r"^# .*\n+", "", raw)
    body = markdown.markdown(raw, extensions=["extra", "sane_lists"])
    body = inline_tip_numbers(body)
    # section headings
    def part_repl(m):
        title = m.group(1)
        # 不再输出重复的章节眉标（如单独一行的“第一部分”），避免眉标与大标题被分页拆开
        return f'<header class="part"><h2>{title}</h2></header>'
    body = re.sub(r"<h2>(第.+?)</h2>", part_repl, body)
    body = body.replace("<p>明年还会有更多内容。", '<p class="closing">明年还会有更多内容。')
    body = wrap_tips(body)

    cells = []
    for i, (part, name, rng) in enumerate(SECTIONS, 1):
        cells.append(f'<div class="cell"><div class="no">{part}</div><div class="name">{name}</div><div class="range">条目 {rng}</div></div>')

    toc_items = []
    labels = [("导语", "intro")] + [(f"{p}　{n}（{r}）", p) for p, n, r in SECTIONS] + [("结语", "closing")]
    for label, key in labels:
        pg = toc_pages.get(key, "·")
        toc_items.append(f'<li><span class="label">{label}</span><span class="dots"></span><span class="pg">{pg}</span></li>')

    html = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>Google 2026 年 70 条实用 AI 技巧与提示词（中文版）</title>
<style>{CSS}</style></head><body>
<section class="cover">
  <div class="rule"></div>
  <p class="kicker">GOOGLE · 2026 年度技巧合集</p>
  <h1>2026 年最实用的<br>70 条 AI 技巧<br>与提示词</h1>
  <p class="sub">完整中文译本 · 保留原始编号、提示词示例与原文链接<br>按 8 个主题整理，便于按场景查阅</p>
  <div class="grid">{''.join(cells)}</div>
  <div class="foot">译自 Google《70 of our most helpful tips and prompts of 2026》<br>原文发布于 2026 年 12 月 21 日 · 作者 Molly McHugh-Johnson</div>
</section>
<section class="toc">
  <h2>目录</h2>
  <ol>{''.join(toc_items)}</ol>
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
        text = unicodedata.normalize("NFKC", page.extract_text() or "")
        compact = re.sub(r"\s+", "", text)
        if "intro" not in found and "可以把这篇当作一整年技巧的合集" in compact and i >= 2:
            found["intro"] = i
        for part, name, rng in SECTIONS:
            key = part
            if key not in found and (part + ":" + name) in compact or (part + "：" + name) in compact:
                # avoid cover/toc which also mention names
                if i >= 2:
                    found[key] = i
        if "closing" not in found and "明年还会有更多内容" in compact and i > 2:
            found["closing"] = i
    return found, len(reader.pages)

def main():
    toc = {}
    for round_i in range(4):
        build(toc)
        render()
        found, pages = locate()
        print("round", round_i, "pages", pages, "found", found)
        if found == toc and len(found) >= 10:
            break
        toc = found
    print("PDF", PDF, "pages", pages)

if __name__ == "__main__":
    main()
