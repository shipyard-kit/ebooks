#!/usr/bin/env python3
"""Convert the 2026-12-25 whitepaper markdown into Typst body markup."""
from pathlib import Path
import re, posixpath
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SRC = str(ROOT / "source/cloud-neutral-saas-architecture-whitepaper.zh.2026-12-25.md")
OUT = str(ROOT / "build/body.typ")
BASE = "docs/reference"
GH = "https://github.com/shipyard-kit/knowledge/blob/main/"
MISSING = {"../01-console/plans/public-entrypoint-migration.md"}

ANCHORS = {
    "shipyard-社区版": "sec-shipyard-ce",
    "内核只固定四类契约": "sec-four-contracts",
    "共享优先按能力选择隔离强度": "sec-isolation",
    "xconnect-profile-示例": "sec-profile-example",
}
HEADING_LABELS = {
    "Shipyard 社区版": "sec-shipyard-ce",
    "内核只固定四类契约": "sec-four-contracts",
    "共享优先，按能力选择隔离强度": "sec-isolation",
    "XConnect Profile 示例": "sec-profile-example",
}
AFTER_HEADING = {
    "内核只固定四类契约": ("f05-four-contracts.png", "内核只固定四类契约：左侧为内核保证的行为，右侧为由外部模块决定的部分"),
    "Core API v1 严格四组端点与数据契约": ("f06-core-api-v1-groups.png", "Core API v1：严格四组端点"),
    "P0–P2 分阶段收敛实施蓝图与落地状态（2026-12-25 基线）": ("f13-p0-p2-rollout.png", "Core API v1 P0–P2 与渐进实施顺序"),
    "同一用户在三个租户中如何使用产品": ("f09-one-user-three-tenants.png", "同一用户在三个租户中如何使用产品"),
    "开通、变更和撤销如何收敛": ("f10-provisioning-convergence.png", "开通、变更和撤销如何收敛"),
    "共享优先，按能力选择隔离强度": ("f08-pool-bridge-silo.png", "共享优先，按能力选择隔离强度：Pool、Bridge 与 Silo"),
    "云原生、容器化与混合部署": ("f11-deployment-modes-cloudrun.png", "部署形态与 Cloud Run Mode A"),
    "从推广到收款的示范旅程": ("f12-promotion-to-payment.png", "从推广到收款的示范旅程"),
    "三个产品如何验证共享边界": ("f14-three-products-boundary.png", "三个产品如何验证共享边界"),
    "代码分析、代码质量与架构约束工作流": ("f15-static-analysis-governance-workflow.png", "Vibe Coding 工程质量门禁与架构约束工作流：从 AI 编码 / PR 提交，经 Layer 1 质量门禁与 Layer 2 架构约束棘轮，到 weekly-static-audit.yml 周度巡检（调用只读底座 reusable-static-audit.yml）、PG DBA 审计与人工闸门闭环修复"),
}
BEFORE_HEADING = {
    "硬边界排除与跨契约横切规范": ("f07-three-layer-call-surface.png", "三层调用面隔离"),
}
MERMAID = {
    "一个控制面，多种产品运行方式": ("f04-control-application-plane.png", "一个控制面，多种产品运行方式"),
    "Shipyard 架构逻辑图": ("f01-shipyard-architecture.png", "Shipyard 架构逻辑图"),
    "Shipyard 技术选型层次图": ("f02-technology-layers.png", "Shipyard 技术选型层次图"),
    "产品入口与服务调用关系": ("f03-entry-and-services.png", "产品入口与服务调用关系"),
}

fig_no = [0]
used = []

def esc(s):
    out = []
    for ch in s:
        if ch in "\\#$*_" + chr(96) + "<>@[]":
            out.append("\\" + ch)
        else:
            out.append(ch)
    return "".join(out)

def figure(fname, caption):
    fig_no[0] += 1
    used.append((fig_no[0], fname, caption))
    return '#figure-img("../figures/%s", [%d], [%s])\n' % (fname, fig_no[0], esc(caption))

LINK_RE = re.compile(r"\[((?:[^\[\]]|\[[^\]]*\])*)\]\(([^)\s]+)\)")

def resolve_rel(href):
    frag = ""
    if "#" in href:
        href, frag = href.split("#", 1)
    p = posixpath.normpath(posixpath.join(BASE, href))
    url = GH + quote(p)
    if frag:
        url += "#" + quote(frag)
    return url

def inline(s):
    res = []
    i = 0
    n = len(s)
    while i < n:
        ch = s[i]
        if ch == chr(96):
            j = s.find(chr(96), i + 1)
            if j == -1:
                res.append(esc(ch)); i += 1; continue
            code = s[i+1:j]
            res.append('#raw("' + code.replace("\\", "\\\\").replace('"', '\\"') + '")')
            i = j + 1
            continue
        if ch == "[":
            m = LINK_RE.match(s, i)
            if m:
                text, href = m.group(1), m.group(2)
                label = inline(text)
                if href.startswith("#"):
                    lab = ANCHORS.get(href[1:])
                    if not lab:
                        raise SystemExit("unknown anchor " + href)
                    res.append("#link(<%s>)[%s]" % (lab, label))
                elif href.startswith("http://") or href.startswith("https://"):
                    res.append('#link("%s")[%s]' % (href, label))
                elif href in MISSING:
                    res.append(label)
                else:
                    res.append('#link("%s")[%s]' % (resolve_rel(href), label))
                i = m.end()
                continue
        if s.startswith("**", i):
            j = s.find("**", i + 2)
            if j != -1:
                res.append("#strong[" + inline(s[i+2:j]) + "]")
                i = j + 2
                continue
        if s.startswith("<br/>", i):
            res.append("#linebreak()"); i += 5; continue
        if s.startswith("<br>", i):
            res.append("#linebreak()"); i += 4; continue
        res.append(esc(ch))
        i += 1
    return "".join(res)

def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    cells, cur, incode = [], "", False
    for ch in line:
        if ch == chr(96):
            incode = not incode
        if ch == "|" and not incode:
            cells.append(cur.strip()); cur = ""
        else:
            cur += ch
    cells.append(cur.strip())
    return cells

def is_sep(line):
    return bool(re.match(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$", line))

def vlen(t):
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = t.replace("**", "").replace(chr(96), "").replace("<br/>", " ")
    return sum(2 if ord(x) > 0x2E80 else 1 for x in t)

def plain_cell(t):
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    return t.replace("**", "").replace(chr(96), "").replace("<br/>", " ").strip()

def is_count_col(rows, c):
    """Only a 数量-style column whose body cells are plain numbers may go narrow."""
    header = plain_cell(rows[0][c]) if c < len(rows[0]) else ""
    if header not in ("数量", "条数", "个数", "计数"):
        return False
    vals = [plain_cell(r[c]) for r in rows[1:] if c < len(r)]
    if not vals:
        return False
    return all(re.fullmatch(r"[\d.,/%\s]+", v or "") for v in vals)

def enforce_floors(fr, floors):
    fr = list(fr)
    for _ in range(12):
        total = sum(fr) or 1.0
        fr = [f / total for f in fr]
        low = [i for i, f in enumerate(fr) if f < floors[i] - 1e-9]
        if not low:
            break
        for i in low:
            fr[i] = floors[i]
        spare = 1.0 - sum(floors)
        free = [i for i in range(len(fr)) if i not in low]
        free_sum = sum(fr[i] for i in free)
        if spare <= 0 or free_sum <= 0:
            break
        scale = spare / free_sum
        for i in free:
            fr[i] *= scale
    total = sum(fr) or 1.0
    return [f / total for f in fr]

def col_widths(rows):
    ncol = len(rows[0])
    weights = []
    for c in range(ncol):
        lens = [vlen(r[c]) for r in rows if c < len(r)]
        mx = max(lens) if lens else 1
        avg = sum(lens) / max(1, len(lens))
        weights.append(max(0.5 * mx + 0.9 * avg, 6))
    fr = [w / sum(weights) for w in weights]
    if ncol <= 2:
        minshare = 0.22
    elif ncol == 3:
        minshare = 0.18
    else:
        minshare = 0.14
    floors = [0.09 if is_count_col(rows, c) else minshare for c in range(ncol)]
    headers = [plain_cell(h) for h in rows[0]]
    if ncol == 4 and headers[0] == "端点" and headers[1] == "调用层":
        rest = max(weights[2] + weights[3], 1e-6)
        f2 = 0.61 * weights[2] / rest
        f3 = 0.61 - f2
        fr = [0.26, 0.13, f2, f3]
        floors = [0.26, 0.13, 0.14, 0.14]
    return enforce_floors(fr, floors)

def render_table(lines):
    rows = [split_row(l) for l in lines if not is_sep(l)]
    sep = [l for l in lines if is_sep(l)][0]
    aligns = []
    for c in split_row(sep):
        c = c.strip()
        if c.endswith(":") and c.startswith(":"):
            aligns.append("center")
        elif c.endswith(":"):
            aligns.append("right")
        else:
            aligns.append("left")
    ncol = max(len(r) for r in rows)
    while len(aligns) < ncol:
        aligns.append("left")
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    fr = col_widths(rows)
    size = "8.5pt" if ncol <= 3 else "8.2pt"
    out = ['#set text(size: %s)' % size, "#table(",
           "  columns: (%s)," % ", ".join("%.3ffr" % f for f in fr),
           "  align: (%s)," % ", ".join(aligns[:ncol])]
    out.append("  table.header(" + ", ".join("[" + inline(c) + "]" for c in rows[0]) + "),")
    for r in rows[1:]:
        out.append("  " + ", ".join("[" + inline(c) + "]" for c in r) + ",")
    out.append(")")
    return "#block(width: 100%, breakable: true)[\n" + "\n".join(out) + "\n]\n"

def code_escape(code):
    return code.replace("\\", "\\\\").replace('"', '\\"')

def main():
    lines = open(SRC, encoding="utf-8").read().split("\n")
    assert lines[0].strip() == "---"
    end = lines.index("---", 1)
    lines = lines[end+1:]
    out = []
    i = 0
    cur_heading = ""
    chap = 0
    para = []
    def flush_para():
        if para:
            text = " ".join(p.strip() for p in para)
            if "设计源文件与 Logo" in text:
                out.append("#block(sticky: true)[" + inline(text) + "]\n")
            else:
                out.append(inline(text) + "\n")
            if "设计源文件与 Logo" in text:
                fig_no[0] += 1
                used.append((fig_no[0], "shipyard-logo-svg.png + shipyard-overview.png", "设计源文件与 Logo"))
                out.append("#logo-pair(%d)\n" % fig_no[0])
            para.clear()
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith(chr(96)*3):
            flush_para()
            lang = s[3:].strip()
            j = i + 1
            buf = []
            while j < len(lines) and not lines[j].strip().startswith(chr(96)*3):
                buf.append(lines[j]); j += 1
            if lang == "mermaid":
                out.append(figure(*MERMAID[cur_heading]))
            else:
                code = "\n".join(buf)
                if lang == "text":
                    out.append('#treeblock("' + code_escape(code) + '")\n')
                else:
                    out.append('#codeblock("' + code_escape(code) + '", "%s")\n' % lang)
            i = j + 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m:
            flush_para()
            level = len(m.group(1))
            title = m.group(2).strip()
            if level == 1:
                out.append("#heading(level: 1)[导读] <sec-intro>\n")
                cur_heading = title
                i += 1
                continue
            if title in BEFORE_HEADING:
                out.append(figure(*BEFORE_HEADING[title]))
            cur_heading = title
            lab = HEADING_LABELS.get(title)
            suffix = (" <%s>" % lab) if lab else ""
            if level == 2:
                chap += 1
                out.append("#chapter-head(%d, [%s])%s\n" % (chap, inline(title), suffix))
            else:
                out.append("#heading(level: %d)[%s]%s\n" % (level - 1, inline(title), suffix))
            if title in AFTER_HEADING:
                out.append(figure(*AFTER_HEADING[title]))
            i += 1
            continue
        mimg = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)", s)
        if mimg:
            flush_para()
            out.append(figure("target-architecture-layered.png", mimg.group(1)))
            i += 1
            continue
        if s.startswith("|"):
            flush_para()
            j = i
            tbl = []
            while j < len(lines) and lines[j].strip().startswith("|"):
                tbl.append(lines[j]); j += 1
            out.append(render_table(tbl))
            i = j
            continue
        if s.startswith(">"):
            flush_para()
            j = i
            q = []
            while j < len(lines) and lines[j].strip().startswith(">"):
                q.append(lines[j].strip()[1:].strip()); j += 1
            body = []
            for ql in q:
                if not ql:
                    continue
                if re.match(r"^\d+\.\s", ql):
                    body.append("#numitem(%s, 0)[%s]" % (ql.split(".", 1)[0], inline(re.sub(r"^\d+\.\s+", "", ql))))
                else:
                    body.append(inline(ql) + "#parbreak()")
            out.append("#quote-box[\n" + "\n".join(body) + "\n]\n")
            i = j
            continue
        ml = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", line)
        if ml and s:
            flush_para()
            indent = len(ml.group(1))
            marker = ml.group(2)
            text = ml.group(3)
            depth = 1 if indent >= 2 else 0
            if marker in "-*":
                out.append(("#sub-bullet[" if depth else "#bullet[") + inline(text) + "]\n")
            else:
                out.append("#numitem(%s, %d)[" % (marker[:-1], depth) + inline(text) + "]\n")
            i += 1
            continue
        if not s:
            flush_para()
            i += 1
            continue
        para.append(line)
        i += 1
    flush_para()
    open(OUT, "w", encoding="utf-8").write('#import "style.typ": *\n\n' + "\n".join(out))
    for u in used:
        print(u)
    print("chapters", chap)

main()
