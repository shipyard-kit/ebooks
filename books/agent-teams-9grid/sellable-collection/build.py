#!/usr/bin/env python3
"""构建《别再折腾 AI 工作台，参考这 9 宫格 AI 流水线》（售卖版）。
用法：cd sellable-collection && python3 build.py
输入：../<场景>.md（9 篇原文，只读）、covers/*.png（去网站链接封面）、src/front-matter.md、src/back-matter.md、src/style.css
输出：别再折腾AI工作台-参考这9宫格AI流水线.md / .html / .pdf
依赖：google-chrome（渲染 PDF，支持彩色 emoji 与页码）、pypdf（读取书签页码）、pdftotext（校验）。
"""
import html, json, os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC_DIR = HERE.parent
OUT = "别再折腾AI工作台-参考这9宫格AI流水线"
IDS = ["sre-closed-loop", "daily-briefing-cron", "multi-repo-pr-review", "indie-content-factory",
       "data-reconciliation-clean", "ecosystem-competitor-research", "multi-platform-release-loop",
       "finops-cost-governance", "web-growth-seo-ads-loop"]
TITLE = "别再折腾 AI 工作台，参考这 9 宫格 AI 流水线"
CREDIT = "Haitao Pan · XWork Technologies LLC 解决方案支持"

def esc(s):
    s = html.escape(s, quote=False)
    return re.sub(r'(https?://[^\s<]+)', r'<a href="\1">\1</a>', s)

def parse_scene(idx):
    sid = IDS[idx]
    text = (SRC_DIR / f"{sid}.md").read_text(encoding="utf-8")
    lines = text.split("\n")
    m = re.match(r"# (\d+)\. (\S+)（(.+?)）多平台解决方案文案包", lines[0])
    no, _, cat = m.groups()
    assert int(no) == idx + 1, (no, idx)
    cat_en, _, cat_zh = cat.partition(" · ")
    blocks, cur, section = [], [], None
    sections = []  # list of (heading, [blocks])
    note = []
    for ln in lines[1:]:
        if ln.startswith("封面：assets/"):
            continue
        if ln.startswith("## "):
            sections.append([ln[3:].strip(), []])
            continue
        if not sections:
            if ln.strip():
                note.append(ln.strip())
            continue
        sections[-1][1].append(ln)
    out_sections = []
    for head, body in sections:
        paras, cur = [], []
        for ln in body:
            if ln.strip():
                cur.append(ln.rstrip())
            elif cur:
                paras.append(cur); cur = []
        if cur:
            paras.append(cur)
        out_sections.append((head, paras))
    xhs_title = None
    for head, paras in out_sections:
        for p in paras:
            if p[0].startswith("主标题："):
                xhs_title = p[0][4:]
    return dict(id=sid, no=int(no), cat_en=cat_en, cat_zh=cat_zh, note=note,
                sections=out_sections, xhs_title=xhs_title, raw=text)

def para_html(p, cls=""):
    inner = "<br>".join(esc(x) for x in p)
    c = f' class="{cls}"' if cls else ""
    return f"<p{c}>{inner}</p>"

LABELS = ("封面钩子：", "承接方式：")

def section_html(head, paras, kind):
    h = [f'<h2>{esc(head)}</h2>']
    if kind == "x":
        # group into tweets starting at n/3
        tweets, cur = [], None
        for p in paras:
            if re.match(r"^[123]/3", p[0]):
                cur = [p]; tweets.append(cur)
            elif cur is None:
                cur = [p]; tweets.append(cur)
            else:
                cur.append(p)
        for t in tweets:
            h.append('<div class="tweet">')
            first = t[0]
            h.append(f'<p class="tweet-head">{esc(first[0])}</p>')
            rest = first[1:]
            if rest:
                h.append(para_html(rest))
            for p in t[1:]:
                h.append(para_html(p))
            h.append('</div>')
        return "\n".join(h)
    box_open = False
    for i, p in enumerate(paras):
        if kind == "xhs" and p[0].startswith("主标题："):
            h.append('<div class="post">')
            box_open = True
            h.append(f'<p class="post-title"><span class="lbl">主标题</span>{esc(p[0][4:])}</p>')
            continue
        if kind == "wx" and i == 0:
            h.append('<div class="post wx">')
            box_open = True
            h.append(f'<p class="post-title">{esc(p[0])}</p>')
            continue
        if p[0] == "金句卡片" and len(p) > 1:
            h.append(f'<div class="quote"><span class="lbl">金句卡片</span>{"<br>".join(esc(x) for x in p[1:])}</div>')
            continue
        if p[0].startswith("#"):
            h.append(para_html(p, "tags"))
            continue
        if p[0].startswith("说明："):
            h.append(para_html(p, "note"))
            continue
        if kind == "diag":
            for pre in LABELS:
                if p[0].startswith(pre):
                    break
            h.append('<p class="diag">' + "<br>".join(
                (f'<b>{esc(pre)}</b>' + esc(x[len(pre):])) if (x.startswith(pre)) else esc(x)
                for x in p for pre in [next((q for q in LABELS if x.startswith(q)), "")]
            ) + '</p>')
            continue
        h.append(para_html(p))
    if box_open:
        h.append('</div>')
    return "\n".join(h)

def md_inline_keep(lines):
    return "  \n".join(lines)

def build_md(scenes, front, back):
    L = [l for l in front.split("\n") if not l.startswith("<!--")]
    L = [("# " + l[2:]) if l.startswith("# ") else l for l in L]
    L += ["", "---", "", "## 目录", "", "- 前言"]
    for s in scenes:
        L.append(f"- 场景 {s['no']}　{s['cat_zh']}（{s['id']}）")
        for head, _paras in s["sections"]:
            L.append(f"  - {head}")
    L += ["- 版权与使用说明", ""]
    for s in scenes:
        L += ["---", "", f"# 场景 {s['no']}　{s['cat_zh']}", "",
              f"{s['id']} · {s['cat_en']}", "",
              f"![场景 {s['no']} 封面](covers/{s['id']}-xhs-cover.png)", ""]
        for n in s["note"]:
            L += [f"> {n}", ""]
        for head, paras in s["sections"]:
            L += [f"## {head}", ""]
            for p in paras:
                L += [md_inline_keep(p), ""]
    L += ["---", ""] + back.split("\n")
    return "\n".join(L).rstrip() + "\n"

def build_html(scenes, front, back, toc_pages):
    css = (HERE / "src" / "style.css").read_text(encoding="utf-8")
    import markdown
    fl = [l for l in front.split("\n") if not l.startswith("<!--")]
    # drop cover lines (first block) from front matter
    txt = "\n".join(fl)
    parts = txt.split("## 前言", 1)
    preface_md = "## 前言" + parts[1]
    preface_html = markdown.markdown(preface_md)
    back_html = markdown.markdown(back)
    thumbs = "\n".join(f'<img src="covers/{s["id"]}-xhs-cover.png" alt="">' for s in scenes)
    H = [f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>{TITLE}</title><style>{css}</style></head><body>']
    H.append(f'''<section class="cover">
<div class="cover-kicker">XWORKMATE · AGENTTEAMS</div>
<h1 class="cover-title">别再折腾 AI 工作台，<br><span>参考这 9 宫格 AI 流水线</span></h1>
<div class="cover-sub">别再被 AI 工作台的概念忽悠了，用 9 宫格一线场景案例，搭一套顺手的 AI 流水线</div>
<div class="thumbs">{thumbs}</div>
<div class="cover-credit">{CREDIT}</div>
</section>''')
    def pg(key):
        v = toc_pages.get(key)
        return "" if v is None else str(v)
    toc = ['<section class="toc" id="toc"><h1>目录</h1><div class="toc-cols">']
    toc.append('<div class="toc-group"><ul>')
    toc.append(f'<li><a href="#preface"><span class="t">前言</span><span class="dots"></span><span class="p">{pg("preface")}</span></a></li>')
    toc.append('</ul></div>')
    for s in scenes:
        toc.append('<div class="toc-group"><ul>')
        toc.append(f'<li class="scene-row"><a href="#scene-{s["no"]}"><span class="n">场景 {s["no"]}</span><span class="t">{esc(s["cat_zh"])}</span><span class="dots"></span><span class="p">{pg("scene-"+str(s["no"]))}</span></a></li>')
        for i, (head, _paras) in enumerate(s["sections"], 1):
            toc.append(f'<li class="sub"><a href="#scene-{s["no"]}-sec-{i}"><span class="t">{esc(head)}</span><span class="dots"></span><span class="p">{pg(f"scene-{s["no"]}-sec-{i}")}</span></a></li>')
        toc.append('</ul></div>')
    toc.append('<div class="toc-group"><ul>')
    toc.append(f'<li><a href="#copyright"><span class="t">版权与使用说明</span><span class="dots"></span><span class="p">{pg("copyright")}</span></a></li>')
    toc.append('</ul></div>')
    toc.append('</div></section>')
    H += toc
    H.append(f'<section class="preface" id="preface">{preface_html}</section>')
    kinds = {"一": "diag", "二": "xhs", "三": "wx", "四": "x"}
    for s in scenes:
        H.append(f'<section class="scene" id="scene-{s["no"]}">')
        H.append(f'<div class="scene-head"><div class="scene-no">场景 {s["no"]} / 9</div><h1>{esc(s["cat_zh"])}</h1><div class="scene-id">{esc(s["id"])} · {esc(s["cat_en"])}</div><div class="scene-xhs">小红书标题：{esc(s["xhs_title"])}</div></div>')
        H.append(f'<figure class="scene-cover"><img src="covers/{s["id"]}-xhs-cover.png" alt="场景 {s["no"]} 封面"><figcaption>场景 {s["no"]} 封面</figcaption></figure>')
        for n in s["note"]:
            H.append(f'<div class="note">{esc(n)}</div>')
        for i, (head, paras) in enumerate(s["sections"], 1):
            block = section_html(head, paras, kinds.get(head[0], ""))
            block = block.replace("<h2>", f'<h2 id="scene-{s["no"]}-sec-{i}">', 1)
            H.append(block)
        H.append('</section>')
    H.append(f'<section class="copyright" id="copyright">{back_html}</section>')
    H.append('</body></html>')
    return "\n".join(H)

def render_pdf(html_path, pdf_path):
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--generate-pdf-document-outline", "--run-all-compositor-stages-before-draw",
                    f"--print-to-pdf={pdf_path}", Path(html_path).resolve().as_uri()],
                   check=True, capture_output=True)

def outline_pages(pdf_path):
    from pypdf import PdfReader
    r = PdfReader(pdf_path)
    res = {}
    scene_no = 0
    def walk(items, parent=None):
        nonlocal scene_no
        pending_scene = None
        sub_i = 0
        for it in items:
            if isinstance(it, list):
                walk(it, pending_scene)
                continue
            title = it.title
            page = r.get_destination_page_number(it) + 1
            if parent is None and title not in ("目录目录", TITLE) and not title.startswith("版权"):
                # top-level scene headings are unique
                pass
            res[title] = page
            if title == "前言":
                res["preface"] = page
            elif title == "版权与使用说明":
                res["copyright"] = page
            elif parent is None and title not in ("目录目录", TITLE, "前言"):
                scene_no += 1
                pending_scene = scene_no
                res[f"scene-{scene_no}"] = page
                sub_i = 0
            elif parent is not None:
                sub_i += 1
                res[f"scene-{parent}-sec-{sub_i}"] = page
            pending_scene = pending_scene if isinstance(it, list) else pending_scene
    # Walk top level, attaching child lists to the preceding scene.
    top = r.outline
    pending = None
    idx = 0
    while idx < len(top):
        it = top[idx]
        if isinstance(it, list):
            if pending is None:
                for child in it:
                    if isinstance(child, list):
                        continue
                    if child.title == "前言":
                        res["preface"] = r.get_destination_page_number(child) + 1
            if pending is not None:
                sub_i = 0
                for child in it:
                    if isinstance(child, list):
                        continue
                    title = child.title
                    page = r.get_destination_page_number(child) + 1
                    if title == "版权与使用说明":
                        res["copyright"] = page
                        continue
                    sub_i += 1
                    res[f"scene-{pending}-sec-{sub_i}"] = page
            idx += 1
            continue
        title = it.title
        page = r.get_destination_page_number(it) + 1
        if title == "前言":
            res["preface"] = page
            pending = None
        elif title == "版权与使用说明":
            res["copyright"] = page
        elif title not in ("目录目录", TITLE):
            scene_no += 1
            pending = scene_no
            res[f"scene-{scene_no}"] = page
        idx += 1
    return res

def main():
    scenes = [parse_scene(i) for i in range(9)]
    front = (HERE / "src" / "front-matter.md").read_text(encoding="utf-8")
    back = (HERE / "src" / "back-matter.md").read_text(encoding="utf-8")
    (HERE / f"{OUT}.md").write_text(build_md(scenes, front, back), encoding="utf-8")
    html_path = HERE / f"{OUT}.html"
    pdf_path = HERE / f"{OUT}.pdf"
    toc = {}
    for attempt in range(4):
        html_path.write_text(build_html(scenes, front, back, toc), encoding="utf-8")
        render_pdf(html_path, pdf_path)
        op = outline_pages(pdf_path)
        new = {"preface": op.get("preface"), "copyright": op.get("copyright")}
        for s in scenes:
            new[f"scene-{s['no']}"] = op.get(f"scene-{s['no']}")
            for i in range(1, len(s["sections"]) + 1):
                new[f"scene-{s['no']}-sec-{i}"] = op.get(f"scene-{s['no']}-sec-{i}")
        if new == toc:
            break
        toc = new
    print("目录页码：", json.dumps(toc, ensure_ascii=False))
    (HERE / "check").mkdir(exist_ok=True)
    json.dump(toc, open(HERE / "check" / "toc-pages.json", "w"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
