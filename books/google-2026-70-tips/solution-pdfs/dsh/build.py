from pathlib import Path
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import html, json, os, shutil, subprocess
from pypdf import PdfReader
from svg import flow_svg, arch_svg

E = html.escape
BASE = str(Path(__file__).resolve().parent.parent)
WORK = os.path.join(BASE, "dsh")
PANO = str(Path(__file__).resolve().parent.parent.parent / "panoramas/2026年度-DSH-AI实用技巧全景图.png")
OUT = os.path.join(BASE, "2026年度-DSH-AI实用技巧-图文解决方案.pdf")
HTML = os.path.join(WORK, "book.html")

CH = json.load(open(os.path.join(WORK, "content-a.json"), encoding="utf-8")) + json.load(open(os.path.join(WORK, "content-b.json"), encoding="utf-8"))
CSS = open(os.path.join(WORK, "style.css"), encoding="utf-8").read()

LINKS = [
 ("工作区说明", "重复办公格式", "把周报格式、对外邮件语气和禁止编造数字写进模板，01 的整理结果格式稳定，05 的对账汇总也能沿用同一套栏目。"),
 ("DeepSeek 对话", "导入后改文件", "在 DeepSeek 网页里讨论过的文案，从数据管理导入 DSH，成为所选工作区里的会话，接着写成 out/ 下的定稿。"),
 ("定时提醒", "固定节奏整理", "02 的晨间待办和 06 的出发前检查共用同一种提醒：指定时区、重复规则和送达位置，指令里写明不修改文件。"),
 ("子智能体摘录", "另一路出题", "03 把摘录和出题拆给两个子智能体；同样的拆分方式可用于 04 的调用方、测试与变更说明，以及 06 的交通与预算核对。"),
 ("dsh plugin", "核对插件来源", "04 需要扩展工具时再装插件，08 提醒插件索引和社区市场是第三方内容，安装前核对来源。"),
 ("ACP", "程序调用会话", "需要让程序创建、恢复会话、挂载 MCP、选择模型并处理权限提示时，通过 ACP 接入，权限提示仍由人处理。"),
 ("脱敏规则", "只读分析", "05 的账单、06 的订单号、08 的日志都先脱敏，原始文件只读，结果写入新文件。"),
 ("行程分文件", "核对后合并", "06 把行程、预算和确认单分开保存，子智能体分别核对，冲突回到 trip/review.md 一份文件。"),
]

def card_html(i, c, ch_no=""):
    return f'''<article class="card" id="c{ch_no}-{i}">
<div class="chead"><span class="cnum">{i}</span><h3>{E(c["t"])}</h3></div>
<div class="crow"><span class="lbl">适用场景</span><p>{E(c["use"])}</p></div>
<div class="crow"><span class="lbl">具体做法</span><p>{E(c["how"])}</p></div>
<div class="prompt"><div class="plabel">可直接复制的 Prompt / 工作流约定</div><p>{E(c["prompt"])}</p></div>
<div class="guard"><span class="glabel">安全护栏与边界提醒</span><span>{E(c["guard"])}</span></div>
</article>'''

def chapter_html(ch):
    cards = "".join(card_html(i + 1, c, ch["no"]) for i, c in enumerate(ch["cards"]))
    check = ""
    if "check" in ch:
        title, rows = ch["check"]
        trs = "".join(f'<tr><td class="k">{E(k)}</td><td>{E(v)}</td></tr>' for k, v in rows)
        check = f'<div class="check" id="k{ch["no"]}"><div class="checktitle"><i></i>{E(title)}</div><table><thead><tr><th>检查项</th><th>要求与说明</th></tr></thead><tbody>{trs}</tbody></table></div>'
    return f'''<section class="chapter" id="ch{ch["no"]}">
<div class="chblock"><div class="chhead"><span class="chno">{ch["no"]}</span><div><h2>{E(ch["title"])}</h2><div class="chref">{E(ch["ref"])} · DeepSeek / DSH 实操 {len(ch["cards"])} 套</div></div></div>
<div class="divbox"><span>分工建议</span>{E(ch["div"])}</div>
<div class="fig">{flow_svg(ch["flow"])}</div></div>
{cards}
{check}
</section>'''

SHORT = {
 "01": ["先选工作区，再改文件", "重复提示写成固定说明", "从 DeepSeek 对话接着干"],
 "02": ["定时提醒做固定整理", "桌面浏览器先授权", "跨会话交接"],
 "03": ["资料目录当学习仓库", "子智能体分开摘录和出题", "语言材料留在本地"],
 "04": ["读代码、改代码、跑命令", "子智能体与共享任务板", "插件、MCP、ACP 与模型"],
 "05": ["本地目录对账", "订阅按固定规则检查", "居家清单可以做"],
 "06": ["行程预算确认单分开", "提醒做出发前检查", "多段行程拆开核对"],
 "07": ["先盘点素材再决定", "批量改名先出方案", "先确认模型能否看图"],
 "08": ["先脱敏，再分析", "只读、限定目录、先看命令", "留意日志上传和第三方插件"],
}

def toc_html(pages):
    def pg(k):
        v = pages.get(k)
        return str(v) if v else "00"
    rows = [f'<div class="tocrow top"><span class="tn">总览</span><span class="tt">一图总览 · 全景速查</span><span class="dots"></span><span class="tp">{pg("pano")}</span></div>',
            f'<div class="tocrow top"><span class="tn">导读</span><span class="tt">目录与 DSH 运行时架构</span><span class="dots"></span><span class="tp">{pg("toc")}</span></div>']
    for ch in CH:
        rows.append(f'<div class="tocrow chap"><span class="tn">{ch["no"]}</span><span class="tt">{E(ch["title"])}<em>{E(ch["ref"])}</em></span><span class="dots"></span><span class="tp">{pg("ch"+ch["no"])}</span></div>')
        chips = []
        for i, nm in enumerate(SHORT[ch["no"]]):
            chips.append(f'<span class="chip"><b>{ch["no"]}.{i+1}</b>{E(nm)}<i>{pg(f"s{ch["no"]}-{i+1}")}</i></span>')
        if "check" in ch:
            chips.append(f'<span class="chip ck"><b>附</b>{E(ch["check"][0])}<i>{pg("k"+ch["no"])}</i></span>')
        rows.append(f'<div class="chips">{ "".join(chips) }</div>')
    rows.append(f'<div class="tocrow chap"><span class="tn">09</span><span class="tt">跨场景插件与工作流联动<em>8 条串联闭环 · 版权与使用说明</em></span><span class="dots"></span><span class="tp">{pg("links")}</span></div>')
    groups = [rows[0] + rows[1]]
    rest = rows[2:]
    i = 0
    while i < len(rest):
        if 'class="chips"' in rest[i+1] if i + 1 < len(rest) else False:
            groups.append(rest[i] + rest[i+1]); i += 2
        else:
            groups.append(rest[i]); i += 1
    left = "".join(f'<div class="grp">{g}</div>' for g in groups[:5])
    right = "".join(f'<div class="grp">{g}</div>' for g in groups[5:])
    return f'<div class="tocgrid"><div class="col">{left}</div><div class="col">{right}</div></div>'

def build(pages):
    scenes = [("01", "办公协作与文档", "Google 1–9"), ("02", "助手、语音与代办", "Google 10–19"),
              ("03", "学习、研究与语言", "Google 20–26"), ("04", "编程与本地运行时", "Google 27–33"),
              ("05", "购物、理财与居家", "Google 34–47"), ("06", "旅行规划与出行", "Google 48–55"),
              ("07", "照片、视频与图像", "Google 56–61"), ("08", "家庭守护与账号安全", "Google 62–70")]
    sc = "".join(f'<div class="sc"><b>{n}</b><span>{E(t)}</span><em>对应 {E(r)}</em></div>' for n, t, r in scenes)
    cover = f'''<section class="cover gridbg"><div class="bar"></div><div class="bar2"></div>
<div class="inner">
<div class="eyebrow"><i></i>图解 DSH · 2026 年度解决方案</div>
<h1><span>2026年度 DSH AI 实用技巧</span><span class="accent">｜图文并茂解决方案</span></h1>
<div class="sub">基于 DeepSeek Harness · 本地工作区、插件生态、子智能体与隐私优先实战方案</div>
<div class="pills"><span class="pill red">8 大场景 · 24 套方案</span><span class="pill">DeepSeek + DSH 实战版</span><span class="pill">开发者预览 · 2026 年度整理</span></div>
<div class="scenes">{sc}</div>
<div class="note">DeepSeek 负责对话与推理；DSH（DeepSeek Harness，命令名 dsh）是 DeepSeek 官方开源的智能体运行时，采用「一切皆插件」架构，负责读写文件、运行命令、委派工作和维护计划。本方案按 8 大场景整理 24 套本地优先的实操做法，每套包含适用场景、具体做法、可直接复制的 Prompt 和安全护栏。DSH 仍处于开发者预览阶段，命令和插件接口可能变化，权限、备份、插件来源和会话日志上传都需要自己把关。</div>
</div>
<div class="foot"><span>Haitao Pan · XWork Technologies LLC 解决方案支持</span><span class="xwork">XWork</span></div>
</section>'''
    pano = f'''<section class="pano" id="pano"><div class="ph"><div class="eyebrow"><i></i>一图总览 · 全景速查</div><div class="r">8 大场景 · 24 条实操 · 插件与场景联动</div></div>
<img src="file://{PANO}" alt="2026年度 DSH AI 实用技巧全景图"></section>'''
    toc = f'''<section class="tocpage" id="toc"><div class="eyebrow"><i></i>目录 · 架构导读</div><h2 class="sec">目录</h2>
<div class="toc">{toc_html(pages)}</div>
<div class="archwrap">{arch_svg()}</div>
<div class="tocnote">阅读方式：每章先看分工建议和本章工作流图，再按方案卡操作。方案卡依次给出适用场景、具体目录 / 插件 / 命令做法、可直接复制的 Prompt，以及安全护栏。提示词中的目录名可换成你自己的工作区结构。</div>
</section>'''
    chapters = "".join(chapter_html(c) for c in CH)
    items = "".join(f'<div class="item"><div class="h"><b>{i+1:02d}</b>{E(a)}<span class="arr">→</span>{E(b)}</div><p>{E(d)}</p></div>' for i, (a, b, d) in enumerate(LINKS))
    links = f'''<section class="links" id="links"><div class="eyebrow"><i></i>09 · 插件与场景联动</div><h2 class="sec">跨场景插件与工作流联动</h2>
<div class="lk">{items}</div>
<div class="copy"><h3>版权与使用说明</h3>
<p>本方案依据 DeepSeek / DSH 的公开说明和已核实的 8 大场景补充手册整理，只写公开通用能力与可复用工作流。DSH 仍处于开发者预览阶段，没有经过安全审计，命令、设置路径和插件接口可能随版本变化，请以当前版本的官方说明为准。</p>
<p>文中提示词可直接复制，并替换为你自己的目录和材料。涉及付款、发送、删除、覆盖文件和修改权限的步骤，应停在确认前，由你本人决定。沙箱和审批能降低风险，但不能保证不出错；给 DSH 的目录和凭据请按最小权限准备，并保留备份。</p>
<p>Google、Gemini、ChatGPT、Codex、DeepSeek 等名称归各自权利人所有，本文仅用于对照说明。</p>
<div class="sig"><span>Haitao Pan · XWork Technologies LLC 解决方案支持</span><span class="xwork">XWork</span></div>
</div></section>'''
    return f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>2026年度 DSH AI 实用技巧｜图文并茂解决方案</title><style>{CSS}</style></head><body>{cover}{pano}{toc}{chapters}{links}</body></html>'

def render(pages, pdf):
    open(HTML, "w", encoding="utf-8").write(build(pages))
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--generate-pdf-document-outline", "--run-all-compositor-stages-before-draw",
                    f"--print-to-pdf={pdf}", "file://" + HTML], check=True, capture_output=True)

def locate(pdf):
    r = PdfReader(pdf)
    found = {"pano": 2}
    def walk(items, out):
        for it in items:
            if isinstance(it, list):
                walk(it, out)
            else:
                out.append((it.title, r.get_destination_page_number(it) + 1))
    flat = []
    walk(r.outline, flat)
    for title, pg in flat:
        if title == "目录":
            found["toc"] = pg
        if title == "跨场景插件与工作流联动":
            found["links"] = pg
        for ch in CH:
            if title.replace(" ", "").startswith(ch["title"]) and not title.startswith(("0", "1", "2", "3")) and "ch" + ch["no"] not in found:
                found["ch" + ch["no"]] = pg
            for i, c in enumerate(ch["cards"]):
                if title == c["t"]:
                    found[f"s{ch['no']}-{i+1}"] = pg
            if "check" in ch and title.replace(" ", "") == ch["check"][0].replace(" ", ""):
                found["k" + ch["no"]] = pg
    for i, p in enumerate(r.pages):
        t = (p.extract_text() or "").replace(" ", "").replace(chr(10), "")
        if i + 1 == found.get("toc"):
            continue
        for ch in CH:
            if "check" in ch and ("检查项要求与说明" in t) and ch["check"][0].replace(" ", "") in t:
                found["k" + ch["no"]] = i + 1
    return found, len(r.pages), flat

if __name__ == "__main__":
    pages = {}
    for rnd in (1, 2, 3):
        tmp = os.path.join(WORK, f"round{rnd}.pdf")
        render(pages, tmp)
        found, n, texts = locate(tmp)
        print("round", rnd, "pages", n, json.dumps(found, ensure_ascii=False), "toc=", json.dumps(pages, ensure_ascii=False))
        if found == pages:
            shutil.copy(tmp, OUT)
            print("converged", OUT)
            break
        pages = found
