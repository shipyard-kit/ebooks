#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from __future__ import annotations
import json, shutil, sys, datetime
from pathlib import Path

def extract_fonts(font_dir: Path) -> None:
    from fontTools.ttLib import TTCollection
    font_dir.mkdir(parents=True, exist_ok=True)
    jobs = [
        ("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", "Noto Sans CJK SC", "NotoSansCJKsc-Regular.otf"),
        ("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", "Noto Sans CJK SC", "NotoSansCJKsc-Bold.otf"),
        ("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", "Noto Sans Mono CJK SC", "NotoSansMonoCJKsc-Regular.otf"),
        ("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", "Noto Sans Mono CJK SC", "NotoSansMonoCJKsc-Bold.otf"),
    ]
    for ttc, want, dest_name in jobs:
        dest = font_dir / dest_name
        if dest.exists() and dest.stat().st_size > 1000:
            continue
        col = TTCollection(ttc)
        face = next((f for f in col.fonts if f["name"].getDebugName(1) == want), None)
        if face is None:
            raise SystemExit(f"missing face {want} in {ttc}")
        face.save(str(dest))


def font_face_css(font_dir: Path) -> str:
    def url(name: str) -> str:
        return font_dir.joinpath(name).resolve().as_uri()
    parts = []
    for fam, weight, fn in [
        ("Noto Sans CJK SC", 400, "NotoSansCJKsc-Regular.otf"),
        ("Noto Sans CJK SC", 700, "NotoSansCJKsc-Bold.otf"),
        ("Noto Sans Mono CJK SC", 400, "NotoSansMonoCJKsc-Regular.otf"),
        ("Noto Sans Mono CJK SC", 700, "NotoSansMonoCJKsc-Bold.otf"),
    ]:
        parts.append(
            '@font-face{font-family:"%s";font-style:normal;font-weight:%s;'
            'src:url("%s") format("opentype");}' % (fam, weight, url(fn))
        )
    return "\n".join(parts)


def render_pdf(html_str: str, html_path: Path, pdf_path: Path, font_dir: Path, venv_python: Path) -> None:
    html_str = html_str.replace("<style>", "<style>\n" + font_face_css(font_dir), 1)
    html_path.write_text(html_str, encoding="utf-8")
    code = (
        "from weasyprint import HTML\n"
        "HTML(filename=%r, base_url=%r).write_pdf(%r)\n"
        % (str(html_path), str(html_path.parent), str(pdf_path))
    )
    import subprocess
    r = subprocess.run([str(venv_python), "-c", code], capture_output=True, text=True)
    if r.returncode != 0 or not pdf_path.exists():
        raise SystemExit("weasyprint failed: %s\n%s\n%s" % (r.returncode, r.stderr, r.stdout))


def locate(pdf: Path) -> tuple[dict, int]:
    import pymupdf as fitz
    doc = fitz.open(pdf)
    pages = {"cover": 1}
    rules = [
        ("ch1", "第 1 章"),
        ("ch2", "第 2 章"),
        ("ch3", "第 3 章"),
        ("ch4", "第 4 章"),
        ("ch5", "第 5 章"),
        ("ch6", "第 6 章"),
        ("ch7", "第 7 章"),
        ("ch8", "第 8 章"),
        ("ch9", "第 9 章"),
        ("ch10", "第 10 章"),
        ("s21", "2.1 真正要解决的问题"),
        ("s22", "2.2 必须遵守的约束"),
        ("s23", "2.3 本册明确不展开的内容"),
        ("s31", "3.1 交付总图"),
        ("s32", "3.2 分层：把隔离做进路径里"),
        ("s33", "3.3 身份与凭证的位置"),
        ("appa", "附录 A 历史资料匹配表"),
    ]
    for i, page in enumerate(doc, start=1):
        raw = page.get_text()
        txt = raw.replace("\u00a0", " ").replace("  ", " ")
        if "CONTENTS" in raw and "目录" in raw and "第 1 章" not in raw:
            pages["toc"] = i
            continue
        if "版本与声明" in txt:
            pages.setdefault("colophon", i)
        for hid, marker in rules:
            if hid not in pages and marker in txt:
                pages[hid] = i
    return pages, len(doc)


def set_meta(pdf: Path, dst: Path, page_map: dict, title: str, author: str, series: str, support: str, version: str, toc_spec) -> int:
    import pymupdf as fitz
    doc = fitz.open(pdf)
    existing = doc.get_toc()
    if not existing:
        toc = [
            [1, title, 1],
            [1, "版本与声明", page_map.get("colophon", 2)],
            [1, "目录", page_map.get("toc", 3)],
        ]
        for hid, level, heading in toc_spec:
            toc.append([level, heading.replace("  ", " "), page_map.get(hid, 4)])
        doc.set_toc(toc)
        existing = doc.get_toc()
    else:
        # ensure 目录 bookmark exists
        if not any(item[1] == "目录" for item in existing):
            toc = [[1, "目录", 3]] + existing
            # place after 版本与声明 if present
            pos = 0
            for i, item in enumerate(existing):
                if item[1] == "版本与声明":
                    pos = i + 1
                    break
            toc = existing[:pos] + [[1, "目录", 3]] + existing[pos:]
            doc.set_toc(toc)
            existing = doc.get_toc()
    # Clickable TOC: WeasyPrint may drop annotation links in flex layouts.
    toc_page = None
    for page in doc:
        txt = page.get_text()
        if "本册目录" in txt and "读者与目标" in txt and "第 1 章" not in txt:
            toc_page = page
            break
    if toc_page is not None:
        for level, heading, pn in existing:
            if pn < 1:
                continue
            hits = toc_page.search_for(heading)
            if not hits:
                hits = toc_page.search_for(heading.replace("  ", " "))
            if hits:
                toc_page.insert_link({
                    "kind": 1,  # LINK_GOTO
                    "from": hits[0],
                    "page": pn - 1,
                })
    doc.set_metadata({
        "title": f"{title} {version}",
        "author": author,
        "subject": f"{series} 第 1 册；{support}",
        "keywords": "IaC, DevOps, Terraform, OpenTofu, Ansible, State, CMDB",
        "creator": "XWork Technologies LLC solution series renderer",
        "producer": "WeasyPrint + PyMuPDF",
    })
    dst.parent.mkdir(parents=True, exist_ok=True)
    doc.save(dst, deflate=True, garbage=4)
    return doc.page_count
