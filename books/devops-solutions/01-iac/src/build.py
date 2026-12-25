#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A4 HTML -> Chrome PDF -> PyMuPDF headers, page numbers, bookmarks."""
from __future__ import annotations
import html as htmllib
import os, re, sys, json, datetime, subprocess, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from figs import FIGS, TABLE1, TABLE2, TABLEA

TITLE = "IaC DevOps 解决方案"
SERIES = "DevOps 解决方案系列"
VERSION = "v1.0"
AUTHOR = "Haitao Pan"
SUPPORT = "XWork Technologies LLC 服务支持"
DATE_LABEL = "2026-11-21（Asia/Shanghai）"
K_SHA = "4caf841d5e864c6f98f22750dd48a6e22003420c"
D_SHA = "b3bc0ae0afa3c64a5b6a244ca2144ab7679f0e1b"
OUT = ROOT.parent / "dist/01-IaC-DevOps解决方案-v1.0.pdf"
DIST = ROOT / "dist"
PREVIEW = ROOT / "preview"
CSS = (HERE / "style.css").read_text(encoding="utf-8")
MD = (HERE / "book.md").read_text(encoding="utf-8")

# chapter titles for TOC (id -> (level, text))
TOC_SPEC = [
    ("ch1", 1, "1  读者与目标"),
    ("ch2", 1, "2  场景与约束"),
    ("s21", 2, "2.1  真正要解决的问题"),
    ("s22", 2, "2.2  必须遵守的约束"),
    ("s23", 2, "2.3  本册明确不展开的内容"),
    ("ch3", 1, "3  参考架构"),
    ("s31", 2, "3.1  交付总图"),
    ("s32", 2, "3.2  分层：把隔离做进路径里"),
    ("s33", 2, "3.3  身份与凭证的位置"),
    ("ch4", 1, "4  方案与决策表"),
    ("ch5", 1, "5  最小实施路径"),
    ("ch6", 1, "6  安全与运维"),
    ("ch7", 1, "7  验收、回滚与排障"),
    ("ch8", 1, "8  与另外三册的边界"),
    ("ch9", 1, "9  落地清单"),
    ("ch10", 1, "10  来源、缺口与使用限制"),
    ("appa", 1, "附录 A  历史资料匹配表"),
]

ID_MAP = {
    "1 读者与目标": "ch1",
    "2 场景与约束": "ch2",
    "2.1 真正要解决的问题": "s21",
    "2.2 必须遵守的约束": "s22",
    "2.3 本册明确不展开的内容": "s23",
    "3 参考架构": "ch3",
    "3.1 交付总图": "s31",
    "3.2 分层：把隔离做进路径里": "s32",
    "3.3 身份与凭证的位置": "s33",
    "4 方案与决策表": "ch4",
    "5 最小实施路径": "ch5",
    "6 安全与运维": "ch6",
    "7 验收、回滚与排障": "ch7",
    "8 与另外三册的边界": "ch8",
    "9 落地清单": "ch9",
    "10 来源、缺口与使用限制": "ch10",
    "附录 A 历史资料匹配表": "appa",
}

def esc(s: str) -> str:
    return htmllib.escape(s, quote=True)

def inline(s: str) -> str:
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', s)
    return s

def render_body(src: str) -> str:
    # drop the leading title block (used on cover)
    src = re.sub(r"^# IaC DevOps 解决方案\n\n>.*?(?=\n## )", "", src, flags=re.S)
    parts = re.split(r"\n(?=## )", src.strip())
    out = []
    for part in parts:
        lines = part.splitlines()
        if not lines:
            continue
        header = lines[0]
        body = "\n".join(lines[1:]).strip()
        if header.startswith("## "):
            title = header[3:].strip()
            hid = ID_MAP.get(title, re.sub(r"[^\w]+", "-", title).strip("-"))
            num = title.split()[0]
            rest = title[len(num):].strip()
            if title.startswith("附录"):
                kicker = "APPENDIX"
                label = "附录"
            else:
                kicker = f"CHAPTER {num}" if num.isdigit() else "SECTION"
                label = f"第 {num} 章" if num.isdigit() else ""
            out.append(f'<section class="chapter" id="{hid}">')
            out.append('<div class="ch-head">')
            if label:
                out.append(f'<div class="ch-no">{esc(label)}</div>')
            out.append(f"<h1>{inline(title)}</h1></div>")
            out.append(render_blocks(body))
            out.append("</section>")
        else:
            out.append(render_blocks(part))
    return "\n".join(out)

def render_blocks(src: str) -> str:
    if not src:
        return ""
    blocks = re.split(r"\n\s*\n", src.strip())
    html = []
    i = 0
    while i < len(blocks):
        b = blocks[i].strip()
        if not b:
            i += 1
            continue
        if b.startswith("[[fig"):
            key = b.strip("[]")
            cap, svg = FIGS[key]
            html.append(f"<figure id='{key}'>{svg}<figcaption>{esc(cap)}</figcaption></figure>")
            i += 1
            continue
        if b.strip() == "[[table1]]":
            html.append(TABLE1); i += 1; continue
        if b.strip() == "[[table2]]":
            html.append(TABLE2); i += 1; continue
        if b.strip() == "[[tableA]]":
            html.append(TABLEA); i += 1; continue
        if b.startswith("### "):
            title = b[4:].strip()
            # may include following paragraph in same block? split first line
            first, *rest = b.splitlines()
            title = first[4:].strip()
            hid = ID_MAP.get(title, "")
            attr = f' id="{hid}"' if hid else ""
            html.append(f"<h2{attr}>{inline(title)}</h2>")
            if rest:
                html.append(render_blocks("\n\n".join(rest)))
            i += 1
            continue
        if b.startswith("```"):
            # fenced block may have been split; join until closing fence
            chunk = b
            while not re.search(r"```\s*$", chunk) or chunk.strip().count("```") < 2:
                i += 1
                if i >= len(blocks):
                    break
                chunk += "\n\n" + blocks[i]
            m = re.match(r"```(\w+)?\n([\s\S]*?)\n```", chunk.strip())
            code = m.group(2) if m else re.sub(r"^```\w*\n|\n```$", "", chunk.strip())
            html.append(f"<pre>{esc(code)}</pre>")
            i += 1
            continue
        if b.startswith("|") and "|" in b:
            html.append(render_table(b))
            i += 1
            continue
        if re.match(r"^[-*] ", b, re.M) or re.match(r"^\d+\. ", b, re.M):
            html.append(render_list(b))
            i += 1
            continue
        if b.startswith(">"):
            text = "\n".join(re.sub(r"^>\s?", "", ln) for ln in b.splitlines())
            html.append(f"<blockquote><p>{inline(text)}</p></blockquote>")
            i += 1
            continue
        paras = []
        for ln in b.splitlines():
            if ln.startswith("### "):
                if paras:
                    html.append("<p>" + "<br>".join(paras) + "</p>"); paras = []
                title = ln[4:].strip()
                hid = ID_MAP.get(title, "")
                attr = f' id="{hid}"' if hid else ""
                html.append(f"<h2{attr}>{inline(title)}</h2>")
            else:
                paras.append(inline(ln))
        if paras:
            html.append("<p>" + "<br>".join(paras) + "</p>")
        i += 1
    return "\n".join(html)

def render_table(block: str) -> str:
    rows = [ln.strip() for ln in block.splitlines() if ln.strip().startswith("|")]
    if len(rows) < 2:
        return f"<p>{inline(block)}</p>"
    def cells(row):
        parts = [c.strip() for c in row.strip("|").split("|")]
        return parts
    head = cells(rows[0])
    body_rows = rows[2:] if re.match(r"^\|?\s*:?-+:?(-+\s*\|)", rows[1]) or set(rows[1].replace("|","").replace(":","").replace("-","").replace(" ","")) == set() else rows[1:]
    th = "".join(f"<th>{inline(c)}</th>" for c in head)
    trs = []
    for r in body_rows:
        if re.match(r"^\|?\s*[-:| ]+$", r):
            continue
        trs.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells(r)) + "</tr>")
    return f"<table><thead><tr>{th}</tr></thead><tbody>{''.join(trs)}</tbody></table>"

def render_list(block: str) -> str:
    lines = block.splitlines()
    ordered = bool(re.match(r"^\d+\. ", lines[0].strip()))
    tag = "ol" if ordered else "ul"
    items = []
    buf = []
    def flush():
        if buf:
            items.append("<li>" + inline(" ".join(buf)) + "</li>")
            buf.clear()
    for ln in lines:
        m = re.match(r"^(\d+\.|[-*])\s+(.*)$", ln.strip())
        if m:
            flush()
            buf.append(m.group(2))
        else:
            buf.append(ln.strip())
    flush()
    return f"<{tag}>" + "".join(items) + f"</{tag}>"

def cover() -> str:
    return f'''
<section class="cover">
  <div class="bar"></div>
  <div class="inner">
    <div class="series">{esc(SERIES)}  ·  第 1 册</div>
    <h1>IaC DevOps<br><span>解决方案</span></h1>
    <p class="subtitle">把云资源、DNS、State 与 CMDB 的交付，收成一条可计划、可批准、可执行、可验收的路径。Terraform / OpenTofu 负责供给，Ansible 负责配置收敛，二者不对同一对象双写。</p>
    <div class="chips">
      <span>基础设施交付</span><span>State 与漂移</span><span>权限与密钥引用</span>
      <span>需求 → 计划 → 批准 → 执行</span>
    </div>
    <div class="card">
      <h2>本册你会带走什么</h2>
      <ol>
        <li>一张可落地的参考架构，以及与 GitOps / 制品 / 发布三册的边界</li>
        <li>管理方式决策表与上线验收表，判断依据写明，不冒充现网成绩</li>
        <li>从对话到回执的最小路径，命令均为未执行模板</li>
      </ol>
    </div>
  </div>
  <div class="meta">
    <div class="author">署名  {esc(AUTHOR)}</div>
    <div class="support">{esc(SUPPORT)}</div>
    <div class="ver">{esc(VERSION)}  ·  {esc(DATE_LABEL)}</div>
  </div>
  <div class="bottom"></div>
</section>
'''

def copyright_page() -> str:
    return f'''
<section class="front" id="colophon">
  <h1>版本与声明</h1>
  <p><strong>系列</strong>　{esc(SERIES)}（共四册）</p>
  <p><strong>本册</strong>　第 1 册　{esc(TITLE)}　{esc(VERSION)}</p>
  <p><strong>署名</strong>　{esc(AUTHOR)}</p>
  <p><strong>服务支持</strong>　{esc(SUPPORT)}</p>
  <p><strong>写成日期</strong>　{esc(DATE_LABEL)}</p>
  <p><strong>主来源</strong>　<a href="https://github.com/ai-workspace-services/knowledge/tree/{K_SHA}/content/02-iac-devops">ai-workspace-services/knowledge</a>，提交 <code>{K_SHA}</code></p>
  <p><strong>历史补充来源</strong>　<a href="https://github.com/haitaopanhq/documents/tree/{D_SHA}">haitaopanhq/documents</a>，提交 <code>{D_SHA}</code></p>
  <div class="notice">
    <div class="tag">使用说明</div>
    <p>本文是重新编写的解决方案，不是旧文拼接。文中命令、HCL 与 YAML 均为未在本次制作中执行的模板。不把历史环境的指标、收益或验收勾选写成读者环境的现状。配置示例只使用主机名与 <code>auditor@host</code> 形式，敏感值只写抽象密钥引用。实施前须用当时的官方文档与仓库提交再次核对。</p>
  </div>
  <p class="muted">本文件仅供方案沟通与实施准备，不构成对任何云账户或生产环境的操作授权。仓库均为只读引用，制作过程未修改、未提交、未部署。</p>
</section>
'''

def toc_page(page_map: dict[str, int] | None = None) -> str:
    rows = []
    for hid, level, title in TOC_SPEC:
        pn = ""
        if page_map and hid in page_map:
            pn = str(page_map[hid])
        else:
            pn = "\u00a0\u00a0"
        cls = "toc-row" if level == 1 else "toc-row l2"
        rows.append(
            f'<div class="{cls}"><a href="#{hid}">{esc(title)}</a>'
            f'<span class="pn">{pn}</span></div>'
        )
    return f'''
<section class="front toc" id="toc">
  <div class="kicker">本册目录</div>
  <h1>目录</h1>
  {''.join(rows)}
  <p class="muted" style="margin-top:14pt">目录条目可点击跳转，页码由排版引擎按最终页填写。</p>
</section>
'''

def end_page() -> str:
    return f'''
<section class="end">
  <div class="kicker">{esc(SERIES)}</div>
  <h1>第 1 册完</h1>
  <p>下一册将讨论 GitLab 端到端 DevOps，不再重复定义本册的 State、CMDB 与管理方式契约。</p>
  <p style="margin-top:16pt"><strong>{esc(AUTHOR)}</strong></p>
  <p>{esc(SUPPORT)}</p>
  <p class="muted">{esc(VERSION)}  ·  {esc(DATE_LABEL)}</p>
</section>
'''

def document(page_map=None) -> str:
    body = render_body(MD)
    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"/>
<title>{esc(TITLE)} {esc(VERSION)}</title>
<style>{CSS}</style>
</head>
<body>
{cover()}
{copyright_page()}
{toc_page(page_map)}
{body}
{end_page()}
</body>
</html>
'''

def chrome(html_str: str, pdf: Path, html_path: Path) -> None:
    html_path.write_text(html_str, encoding="utf-8")
    cmd = [
        "google-chrome",
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--disable-extensions",
        f"--print-to-pdf={pdf}",
        html_path.as_uri(),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not pdf.exists():
        raise SystemExit(f"chrome failed: {r.returncode}\n{r.stderr}\n{r.stdout}")

def locate(pdf: Path) -> dict:
    import pymupdf as fitz
    doc = fitz.open(pdf)
    pages = {}
    # search by dest names via links and text of headings
    for i, page in enumerate(doc, start=1):
        txt = page.get_text()
        # first page that contains exact heading text near top is recorded if not set
        for hid, level, title in TOC_SPEC:
            key = title.split("  ", 1)[-1] if "  " in title else title
            # heading in body is like "1 读者与目标" without double space
            body_title = title.replace("  ", " ")
            if hid not in pages and (body_title in txt.replace("\n", "") or body_title in txt):
                # skip toc page which also contains these strings
                if "CONTENTS" in txt and "目录" in txt and "读者与目标" in txt and hid != "ch1":
                    # toc has many titles; only skip if this isn't a chapter start layout
                    if txt.count("读者与目标") and "第 1 章" not in txt:
                        continue
                if "CONTENTS" in txt and "第 1 章" not in txt and hid.startswith("ch"):
                    continue
                if "CONTENTS" in txt and hid.startswith("s"):
                    continue
                pages[hid] = i
    pages["cover"] = 1
    pages["toc"] = 3 if len(doc) >= 3 else 1
    return pages, len(doc)

def decorate(src: Path, dst: Path, page_map: dict) -> int:
    import pymupdf as fitz
    doc = fitz.open(src)
    font_regular = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
    font_bold = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
    n = doc.page_count
    w, h = fitz.paper_size("a4")
    for i, page in enumerate(doc):
        if i == 0:
            continue  # cover
        # header
        header_y = 12
        page.insert_font(fontname="nzs", fontfile=font_regular)
        color_navy = (11/255, 61/255, 92/255)
        color_teal = (14/255, 138/255, 122/255)
        color_mut = (74/255, 98/255, 112/255)
        page.draw_rect(fitz.Rect(16, 0, w-16, 8), color=None, fill=(11/255, 61/255, 92/255))
        # thin teal accent under header bar? keep light
        page.insert_text((48, 28), TITLE, fontname="nzs", fontsize=8, color=color_navy)
        tw = fitz.get_text_length(f"{SERIES}  ·  第 1 册", fontname="china-ss", fontsize=8) if False else 120
        page.insert_text((w-48-90, 28), "系列第 1 册", fontname="nzs", fontsize=8, color=color_teal)
        # footer
        page.draw_line(fitz.Point(48, h-36), fitz.Point(w-48, h-36), color=(200/255, 221/255, 217/255), width=0.6)
        foot = f"{AUTHOR}  ·  {SUPPORT}"
        page.insert_text((48, h-22), foot, fontname="nzs", fontsize=8, color=color_mut)
        pn = f"{i+1} / {n}"
        pn_w = 40
        page.insert_text((w-48-30, h-22), pn, fontname="nzs", fontsize=8, color=color_navy)
    # bookmarks
    toc = []
    toc.append([1, TITLE, 1])
    toc.append([1, "版本与声明", 2])
    toc.append([1, "目录", 3])
    for hid, level, title in TOC_SPEC:
        pn = page_map.get(hid, 4)
        toc.append([level, title.replace("  ", " "), pn])
    doc.set_toc(toc)
    doc.set_metadata({
        "title": f"{TITLE} {VERSION}",
        "author": AUTHOR,
        "subject": f"{SERIES} 第 1 册；{SUPPORT}",
        "keywords": "IaC, DevOps, Terraform, OpenTofu, Ansible, State, CMDB",
        "creator": "XWork Technologies LLC solution series renderer",
        "producer": "Chrome + PyMuPDF",
    })
    DIST.mkdir(parents=True, exist_ok=True)
    doc.save(dst, deflate=True, garbage=4)
    return n

def main():
    from engine import extract_fonts, render_pdf, locate as loc, set_meta
    DIST.mkdir(parents=True, exist_ok=True)
    PREVIEW.mkdir(parents=True, exist_ok=True)
    font_dir = DIST / "_fonts"
    extract_fonts(font_dir)
    html_path = DIST / "book.html"
    raw_pdf = DIST / "_weasy.pdf"
    vpy = Path(os.environ.get("WEASYPRINT_PYTHON", sys.executable))
    render_pdf(document(None), html_path, raw_pdf, font_dir, vpy)
    # Prefer WeasyPrint outline page numbers for the second-pass TOC
    import pymupdf as fitz
    outline_map = {}
    d0 = fitz.open(raw_pdf)
    for _lv, heading, pn in d0.get_toc():
        outline_map[heading] = pn
    d0.close()
    page_map, n = loc(raw_pdf)
    # map hid via TOC_SPEC titles
    for hid, level, title in TOC_SPEC:
        key = title.replace("  ", " ")
        if key in outline_map:
            page_map[hid] = outline_map[key]
    html2 = DIST / "book.html"
    raw2 = DIST / "_weasy2.pdf"
    render_pdf(document(page_map), html2, raw2, font_dir, vpy)
    page_map2, n = loc(raw2)
    for hid, level, title in TOC_SPEC:
        key = title.replace("  ", " ")
        # re-read outline from second pdf inside set_meta
        page_map2[hid] = page_map.get(hid, page_map2.get(hid, 4))
    set_meta(raw2, DIST / OUT.name, page_map2, TITLE, AUTHOR, SERIES, SUPPORT, VERSION, TOC_SPEC)
    shutil.copyfile(DIST / OUT.name, OUT)
    info = {
        "pdf": str(OUT),
        "pages": n,
        "bytes": OUT.stat().st_size,
        "version": VERSION,
        "knowledge_sha": K_SHA,
        "documents_sha": D_SHA,
        "anchors": page_map,
        "built_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "engine": "weasyprint",
    }
    (DIST / "build-info.json").write_text(json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(info, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
