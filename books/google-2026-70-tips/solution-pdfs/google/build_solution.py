#!/usr/bin/env python3
"""Build the Google AI illustrated solution PDF."""
import html, json, re, subprocess, sys
from pathlib import Path
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "solution-pdfs" / "google"
MD = ROOT / "Google-2026年70条实用AI技巧与提示词-中文版.md"
HTML = OUT / "solution.html"
PDF = ROOT / "solution-pdfs" / "2026年度-Google-AI实用技巧-图文解决方案.pdf"
TOC_JSON = OUT / "toc-pages.json"

SCENES = [
  dict(no="01", title="办公协作与文档效率", short="办公协作与文档", rng="1–9", card="02-办公协作.png",
       tag="简历、会议、表格、邮件",
       flow=[("零散笔记",["对齐目标岗位"]),("简历要点",["量化成果"]),("会议沟通",["63 语实时译","Quick notes"]),("表格与文档",["3000 单元格","Markdown 协作"]),("会后跟进",["起草邮件","同步 Tasks"])],
       tips=[("简历","先给原始成果记录和目标职位描述，再让 Gemini 强化动作动词、量化结果。"),
             ("会议","跨语言会议各自开启翻译语音和字幕；会后用 Quick notes 的一页纪要起草跟进邮件，并把行动项同步到 Google Tasks。"),
             ("表格","用 Fill with Gemini 和 =AI 函数填充、分类或调研，再按单元格附带的网页来源引用逐项核对。"),
             ("复用","把常用提示词存成 Chrome Skills，在 Docs 和 Drive 中直接协作 Markdown 提示词。")]),
  dict(no="02", title="个人助手、语音与多步代办", short="助手、语音与代办", rng="10–19", card="03-助手代办.png",
       tag="笔记本、语音、智能体",
       flow=[("集中上下文",["笔记本","导入记录"]),("看眼前再问",["Gemini Live","Search Live"]),("语音处理",["日程摘要","Rambler"]),("交给智能体",["Agent","auto browse"]),("持续关注",["AI Mode 提醒"])],
       tips=[("项目","为课程、求职或旅行建笔记本，把过往对话、PDF 和笔记放在一处，并设置自定义指令。"),
             ("语音","用 Gemini Live 听取当天邮件和日程摘要，或免手搜索、总结、归档邮件。"),
             ("代办","多步骤网页任务交给 auto browse，敏感步骤会先请你确认；重要操作也可以在 Agent 的 Activity 中查看进度并批准。"),
             ("提醒","告诉 AI Mode 要留意的开票、活动或降价，有新信息时在 Google 应用中收到提醒。")]),
  dict(no="03", title="学习、研究与语言练习", short="学习、研究与语言", rng="20–26", card="04-学习研究.png",
       tag="测验、笔记、3D、翻译",
       flow=[("收集材料",["Notebook","拍照与录音"]),("整理资料",["与资料放在一起"]),("变成练习",["Canvas 测验","抽认卡"]),("理解概念",["交互式 3D"]),("输出与练习",["幻灯片","视频概览","Translate"])],
       tips=[("材料","用 Gemini Notebook 上传手写笔记，或在移动端录音记录课堂，之后基于这些笔记对话和引用。"),
             ("练习","把课堂 PDF 变成抽认卡，或请 Canvas 把课堂笔记变成选择题测验；搜索也能生成带解释的交互式练习测验。"),
             ("理解","难懂的概念可以请 Gemini 可视化为聊天中可旋转的交互式模型，例如月相变化。"),
             ("语言","在 Translate 中按水平和目标做听力、口语练习，开口前先练发音。")]),
  dict(no="04", title="编程、应用构建与本地开源模型", short="编程与本地模型", rng="27–33", card="05-开发模型.png",
       tag="智能体、原型、离线模型",
       flow=[("从想法开始",["手绘草图","提示词"]),("生成原型",["Canvas","AI Studio"]),("智能体开发",["Antigravity","/swarm"]),("接入实时文档",["Docs MCP","Agent Skills"]),("本地运行",["Gemma 4","离线运行"])],
       tips=[("原型","纸上原型拍照上传到 Gemini 并选择 Canvas，得到可运行预览；需要数据库、登录或原生 Android 应用时用 AI Studio。"),
             ("协作","Antigravity 的 Remote Agents 在云端异步推进重构，回来再审阅待审 PR；大任务用 /swarm 在隔离工作区并行。"),
             ("准确","给编码智能体接入 Gemini Docs MCP 和 Agent Skills，评估中通过率 96.3%，每个正确答案少用 63% token。"),
             ("本地","需要离线时，Gemma 4 的 E2B / E4B 可在手机和 Raspberry Pi 上运行，12B 可在 16 GB 显存或统一内存的笔记本上运行。")]),
  dict(no="05", title="购物、理财、穿搭与居家生活", short="购物、理财与居家", rng="34–47", card="06-生活消费.png",
       tag="订阅、比价、穿搭、厨房",
       flow=[("连接个人资料",["Wallet · Drive","Photos"]),("看清支出",["订阅收据","个性化财务"]),("比价与收藏",["Price Insights","Universal Cart"]),("穿搭与居家",["造型师 · 衣橱","房间布置"]),("日常安排",["厨房 · 健康","YouTube"])],
       tips=[("理财","让 Gmail 侧边栏的 Gemini 列出近 6 个月周期性订阅的服务、月费和续订日期。"),
             ("购物","用 Price Insights 判断价格偏低、正常或偏高并跟踪降价；跨商店看中的商品放进 Universal Cart 接收降价和补货提醒。"),
             ("穿搭","Gemini 可在购买前预览整套穿搭；Photos 数字衣橱可按类别搭配，出门前点按 Try it on 预览。"),
             ("居家","上传房间照片到 AI Mode 获取布置建议；做饭时请 Gemini 给出食材替代方案或剩菜快手晚餐。")]),
  dict(no="06", title="旅行规划、导航与出行", short="旅行规划与导航", rng="48–55", card="07-旅行出行.png",
       tag="行程、机票、地图、导航",
       flow=[("描述想法",["同行人 · 预算","节奏"]),("生成行程",["AI Mode","Canvas"]),("比较方案",["预算内的","出行变体"]),("找票与盯价",["Flight Deals","票价跟踪"]),("路上使用",["Ask Maps","导航问答"])],
       tips=[("规划","在 AI Mode 的 Canvas 中说明同行人、预算和节奏，侧边栏会生成航班、酒店和每日停留点的草稿。"),
             ("取舍","给 Gemini 每日或总支出上限，并排比较不同出行方式的变体。"),
             ("机票","日期灵活时用 Flight Deals 找优惠；确定目的地和日期后，请 AI Mode 跟踪票价，变化时收到邮件。"),
             ("途中","用 Ask Maps 查询现实问题或列表中保存的地点；导航时免手询问沿途停靠点和附近餐厅。")]),
  dict(no="07", title="照片、视频与图像创作", short="照片、视频与图像", rng="56–61", card="08-影像创作.png",
       tag="视频重制、修图、局部修改",
       flow=[("打开素材",["Photos","Create 标签页"]),("视频重制",["Video Remix","节拍视频"]),("开口修图",["Ask Photos"]),("回顾一年",["2026 Recap"]),("图像创作",["Nano Banana","局部修改"])],
       tips=[("视频","在 Photos 的 Create 标签页用 Video Remix 做电影感重新布光或艺术效果，或用 video maker 让剪辑点对齐配乐节拍。"),
             ("修图","直接描述想要的效果，例如去掉反光、把眼睛睁开，由 Ask Photos 完成修饰或多步骤编辑。"),
             ("回顾","分享 2026 Recap 前，可以替换或隐藏照片并选择配乐。"),
             ("局部","Nano Banana 3 可只改外套、招牌或商品，其余保持不变，也可用十六进制色值重新上色。")]),
  dict(no="08", title="家庭守护、反诈与账号安全", short="家庭守护与账号安全", rng="62–70", card="09-安全守护.png",
       tag="家长控制、识别、账户保护",
       flow=[("家庭守护",["Ask Family Link","家长控制"]),("识别内容",["SynthID","广告来源"]),("防范诈骗",["广告诈骗","来电 · 短信"]),("账户检查",["安全检查","通行密钥"]),("找回账户",["恢复联系人"])],
       tips=[("家庭","Ask Family Link 可在对话中锁定设备或调整屏幕时间；Android 17 的家长控制受 PIN 保护，可设置停用时段和应用限制。"),
             ("识别","上传图片、视频或音频到 SynthID Detector 检查水印；查看广告三点菜单中的广告主验证信息和制作说明。"),
             ("防骗","警惕好得不像真的优惠并核对网址；短信拿不准时，先用 Circle to Search 或 Lens 查看判断建议，再决定是否点击链接。"),
             ("账户","花两分钟做安全检查，移除不用的第三方应用并设置通行密钥；最多添加 10 位恢复联系人。")]),
]

METRICS = ["63 种语言","3,000 个单元格","1080p","25 条","96.3%","63%","3 亿个地点","70 多种语言","99%","10 位","6 倍","16 GB","每月支出"]
METRICS = [m for m in METRICS if m != "每月支出"]

def inline(text):
    out = []
    pos = 0
    for m in re.finditer(r"\[([^\]]+)\]\((https?://[^)]+)\)", text):
        out.append(highlight(html.escape(text[pos:m.start()])))
        out.append(f'<a href="{html.escape(m.group(2), quote=True)}">{highlight(html.escape(m.group(1)))}</a>')
        pos = m.end()
    out.append(highlight(html.escape(text[pos:])))
    return "".join(out)

def highlight(s):
    for m in sorted(METRICS, key=len, reverse=True):
        s = s.replace(m, f'<span class="mk">{m}</span>')
    return s

def parse():
    lines = MD.read_text(encoding="utf-8").split("\n")
    intro = []
    sections = []
    cur = None
    item = None
    outro = ""
    for l in lines:
        if l.startswith("## "):
            cur = {"items": []}; sections.append(cur); item = None; continue
        if l.startswith("### "):
            m = re.match(r"### (\d+)\.\s+(.*)", l)
            item = {"n": int(m.group(1)), "title": m.group(2).strip(), "blocks": []}
            cur["items"].append(item); continue
        if not l.strip():
            continue
        if l.startswith("# "):
            continue
        if l.startswith("明年"):
            outro = l.strip(); continue
        if cur is None:
            intro.append(l); continue
        if item is None:
            continue
        if l.startswith("> "):
            t = l[2:].strip()
            if t.startswith("英文原文："):
                item["blocks"].append(("en", t[len("英文原文："):].strip()))
            elif t.startswith("中文参考："):
                item["blocks"].append(("zh", t[len("中文参考："):].strip()))
            else:
                item["blocks"].append(("p", t))
        else:
            item["blocks"].append(("p", l.strip()))
    return intro, sections, outro

def render_blocks(blocks):
    parts = []
    i = 0
    while i < len(blocks):
        kind, t = blocks[i]
        if kind == "en":
            zh = ""
            if i + 1 < len(blocks) and blocks[i+1][0] == "zh":
                zh = blocks[i+1][1]; i += 1
            parts.append(
                '<div class="prompt"><div class="prow"><span class="plab">英文原文</span><span class="ptext en">' + inline(t) + '</span></div>'
                + ('<div class="prow"><span class="plab zh">中文参考</span><span class="ptext">' + inline(zh) + '</span></div>' if zh else '')
                + '</div>')
        elif kind == "zh":
            parts.append('<div class="prompt"><div class="prow"><span class="plab zh">中文参考</span><span class="ptext">' + inline(t) + '</span></div></div>')
        else:
            parts.append("<p>" + inline(t) + "</p>")
        i += 1
    return "\n".join(parts)

def flow_svg(scene):
    steps = scene["flow"]
    n = len(steps)
    W, H = 640, 250
    gap = 14
    bw = (W - gap * (n - 1)) / n
    parts = [f'<svg class="flowsvg" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="场景核心流程">']
    parts.append('<defs><marker id="ah%s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#d9483b"/></marker></defs>' % scene["no"])
    parts.append(f'<text x="0" y="26" font-size="20" font-weight="800" fill="#d9483b">场景核心流程</text>')
    parts.append(f'<text x="{W}" y="26" font-size="16" fill="#8a8478" text-anchor="end">条目 {scene["rng"]} · {html.escape(scene["tag"])}</text>')
    y = 52
    bh = 150
    for k, (a, b) in enumerate(steps):
        x = k * (bw + gap)
        parts.append(f'<rect x="{x:.1f}" y="{y}" width="{bw:.1f}" height="{bh}" rx="14" fill="#fffdfa" stroke="#e3ddd0" stroke-width="1.6"/>')
        parts.append(f'<rect x="{x:.1f}" y="{y}" width="{bw:.1f}" height="8" rx="4" fill="#d9483b" opacity="{0.45 + 0.13*k:.2f}"/>')
        parts.append(f'<circle cx="{x + bw/2:.1f}" cy="{y + 44}" r="19" fill="#d9483b"/>')
        parts.append(f'<text x="{x + bw/2:.1f}" y="{y + 51}" font-size="19" font-weight="800" fill="#fff" text-anchor="middle">{k+1}</text>')
        # title wrap
        parts.append(f'<text x="{x + bw/2:.1f}" y="{y + 90}" font-size="{17 if len(a) > 5 else 19}" font-weight="800" fill="#1b1a18" text-anchor="middle">{html.escape(a)}</text>')
        # desc wrap by punctuation
        segs = list(b)
        for j, s in enumerate(segs[:3]):
            parts.append(f'<text x="{x + bw/2:.1f}" y="{y + 116 + j*22}" font-size="14.5" fill="#7d776c" text-anchor="middle">{html.escape(s)}</text>')
        if k < n - 1:
            x1 = x + bw + 1
            x2 = x + bw + gap - 2
            parts.append(f'<line x1="{x1:.1f}" y1="{y + bh/2}" x2="{x2:.1f}" y2="{y + bh/2}" stroke="#d9483b" stroke-width="2.2" marker-end="url(#ah{scene["no"]})"/>')
    parts.append(f'<text x="0" y="{H - 12}" font-size="15" fill="#8a8478">按原文技巧的先后关系整理，便于按步骤落地；每一步对应右侧速查卡中的条目。</text>')
    parts.append("</svg>")
    return "".join(parts)

def arch_svg():
    # products on left, scenes on right
    products = [
        ("Workspace", "Docs · Sheets · Gmail · Meet · Vids", [1]),
        ("Gemini App", "笔记本 · Live · Canvas · Nano Banana", [2, 3, 5, 7]),
        ("Chrome", "Skills · Gemini 侧边栏 · auto browse", [1, 2, 5]),
        ("Antigravity", "Remote Agents · /swarm · 编码智能体", [4]),
        ("Gemma 4", "开源模型 · 本地离线运行", [4]),
        ("Maps", "Ask Maps · 导航中的 Gemini", [6]),
        ("Photos", "Video Remix · Ask Photos · 衣橱", [5, 7]),
        ("安全工具", "Family Link · SynthID · 安全检查", [8]),
    ]
    scenes = [(s["no"], s["short"], s["rng"]) for s in SCENES]
    W, H = 1000, 372
    parts = [f'<svg class="archsvg" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Google AI 8 大场景协同链路图">']
    parts.append('<text x="8" y="22" font-size="18" font-weight="800" fill="#6f6a60">产品与工具</text>')
    parts.append(f'<text x="{W-8}" y="22" font-size="18" font-weight="800" fill="#6f6a60" text-anchor="end">8 大场景</text>')
    top = 32
    ph = 40
    pgap = 4
    lx, lw = 8, 300
    rx, rw = W - 8 - 300, 300
    ppos = {}
    for i, (name, desc, tg) in enumerate(products):
        y = top + i * (ph + pgap)
        ppos[i] = y + ph/2
        parts.append(f'<rect x="{lx}" y="{y}" width="{lw}" height="{ph}" rx="12" fill="#ffffff" stroke="#e3ddd0" stroke-width="1.5"/>')
        parts.append(f'<rect x="{lx}" y="{y}" width="7" height="{ph}" rx="3.5" fill="#1d1c1a"/>')
        parts.append(f'<text x="{lx+22}" y="{y+18}" font-size="17" font-weight="800" fill="#1b1a18">{html.escape(name)}</text>')
        parts.append(f'<text x="{lx+22}" y="{y+34}" font-size="13" fill="#8a8478">{html.escape(desc)}</text>')
    spos = {}
    sh = 40
    for i, (no, name, rng) in enumerate(scenes):
        y = top + i * (sh + pgap)
        spos[i+1] = y + sh/2
        parts.append(f'<rect x="{rx}" y="{y}" width="{rw}" height="{sh}" rx="12" fill="#fffdfa" stroke="#e3ddd0" stroke-width="1.5"/>')
        parts.append(f'<text x="{rx+18}" y="{y+26}" font-size="18" font-weight="900" fill="#d9483b">{no}</text>')
        parts.append(f'<text x="{rx+56}" y="{y+26}" font-size="17" font-weight="800" fill="#1b1a18">{html.escape(name)}</text>')
        parts.append(f'<text x="{rx+rw-16}" y="{y+26}" font-size="14" fill="#8a8478" text-anchor="end">{rng}</text>')
    x1 = lx + lw
    x2 = rx
    mx = (x1 + x2) / 2
    for i, (name, desc, tg) in enumerate(products):
        for s in tg:
            y1 = ppos[i]
            y2 = spos[s]
            c1 = x1 + (x2 - x1) * 0.45
            c2 = x1 + (x2 - x1) * 0.55
            parts.append(f'<path d="M{x1} {y1:.1f} C{c1:.1f} {y1:.1f} {c2:.1f} {y2:.1f} {x2} {y2:.1f}" fill="none" stroke="#d9483b" stroke-opacity="0.42" stroke-width="2"/>')
            parts.append(f'<circle cx="{x1}" cy="{y1:.1f}" r="3.2" fill="#d9483b"/>')
            parts.append(f'<circle cx="{x2}" cy="{y2:.1f}" r="3.2" fill="#d9483b"/>')
    
    parts.append("</svg>")
    return "".join(parts)

CSS = r"""
@page {
  size: A4;
  margin: 15mm 13mm 14mm 13mm;
  @top-left {
    content: "2026年度 Google AI 实用技巧｜图文并茂解决方案";
    font-family: "Noto Sans CJK SC", sans-serif;
    font-size: 8pt; color: #8a8478;
  }
  @top-right {
    content: "8 大场景 · 70 条方案";
    font-family: "Noto Sans CJK SC", sans-serif;
    font-size: 8pt; color: #b3ac9f;
  }
  @bottom-center {
    content: counter(page);
    font-family: "Noto Sans CJK SC", sans-serif;
    font-size: 8.5pt; color: #6f675f;
  }
  @bottom-right {
    content: "XWork";
    font-family: "Noto Sans CJK SC", sans-serif;
    font-size: 8pt; font-weight: 800; color: #b3ac9f;
  }
}
@page plain {
  margin: 0;
  @top-left { content: none; }
  @top-right { content: none; }
  @bottom-center { content: none; }
  @bottom-right { content: none; }
}
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: "Noto Sans CJK SC", sans-serif; color: #23211e; font-size: 9.6pt; line-height: 1.62; }
a { color: #2f5fa8; text-decoration: none; border-bottom: 0.6pt solid rgba(47,95,168,.35); }

/* cover */
.cover {
  page: plain; break-after: page;
  width: 210mm; height: 297mm; position: relative; overflow: hidden;
  background-color: #f6f4ef;
  background-image: linear-gradient(rgba(120,112,96,0.075) 1px, transparent 1px), linear-gradient(90deg, rgba(120,112,96,0.075) 1px, transparent 1px);
  background-size: 7mm 7mm;
  padding: 0 16mm;
}
.cover .bar { position: absolute; left: 0; right: 0; top: 0; height: 5mm; background: #1a1917; }
.cover .bar::after { content: ""; position: absolute; left: 0; right: 0; top: 5mm; height: 1.6mm; background: #d9483b; }
.cover .eyebrow { margin-top: 30mm; color: #d9483b; font-size: 12pt; font-weight: 700; display: flex; align-items: center; gap: 3mm; letter-spacing: .3pt; }
.cover .eyebrow i { width: 3.4mm; height: 3.4mm; background: #d9483b; border-radius: 0.8mm; display: inline-block; }
.cover h1 { margin: 6mm 0 0; font-size: 33pt; line-height: 1.2; font-weight: 900; letter-spacing: -0.4pt; color: #161513; }
.cover h1 span { display: block; }
.cover h1 .l2 { color: #161513; }
.cover h1 em { font-style: normal; color: #d9483b; }
.cover .sub { margin-top: 6mm; padding-bottom: 5mm; border-bottom: 0.5pt solid #d8d2c5; color: #7d776c; font-size: 12.5pt; line-height: 1.6; }
.cover .pills { display: flex; gap: 3.5mm; margin-top: 6mm; }
.cover .pill { border: 0.6pt solid #d3ccbe; background: rgba(255,255,255,0.6); border-radius: 999px; padding: 1.6mm 5mm; font-size: 10.5pt; font-weight: 700; color: #2a2824; }
.cover .pill.red { background: #d9483b; border-color: #d9483b; color: #fff; }
.scenes { margin-top: 9mm; display: grid; grid-template-columns: 1fr 1fr; gap: 3.6mm 4mm; }
.sc { background: rgba(255,255,255,0.86); border: 0.5pt solid #e3ded2; border-radius: 3.2mm; padding: 3.4mm 4.2mm 3.2mm; display: grid; grid-template-columns: 11mm 1fr auto; align-items: center; column-gap: 2mm; }
.sc b { color: #d9483b; font-size: 15pt; font-weight: 900; }
.sc .nm { font-size: 11.5pt; font-weight: 800; color: #1b1a18; }
.sc .ds { grid-column: 2 / 4; font-size: 8.8pt; color: #8a8478; margin-top: 0.4mm; }
.sc .rg { font-size: 9pt; color: #a39c90; font-weight: 700; }
.cover { display: flex; flex-direction: column; padding-bottom: 11mm; }
.cover .foot { position: static; margin-top: auto; }
.cover h1 .sep { display: inline; color: #d9483b; margin-right: 1mm; }
.cover .intro { margin-top: 6mm; background: rgba(255,252,246,0.82); border: 0.5pt solid #e3ded2; border-left: 1.4mm solid #d9483b; border-radius: 2.6mm; padding: 4mm 5mm; font-size: 9.6pt; line-height: 1.7; color: #3a3631; }
.cover .intro .src { margin-top: 1.5mm; color: #8a8478; font-size: 8.6pt; }
.cover .foot { position: static; margin-top: auto; display: flex; justify-content: space-between; align-items: flex-end; border-top: 0.5pt solid #d8d2c5; padding-top: 4mm; }
.cover .sig { font-size: 10.5pt; font-weight: 700; color: #2a2824; }
.cover .sig small { display: block; font-weight: 400; color: #8a8478; font-size: 8.6pt; margin-top: 1mm; }
.xwork { background: #1a1917; color: #fff; font-weight: 900; font-size: 12pt; padding: 1.6mm 4mm; border-radius: 1.6mm; letter-spacing: .3pt; }

/* panorama page */
.pano { page: plain; break-after: page; width: 210mm; height: 297mm; position: relative; overflow: hidden;
  background-color: #f6f4ef;
  background-image: linear-gradient(rgba(120,112,96,0.075) 1px, transparent 1px), linear-gradient(90deg, rgba(120,112,96,0.075) 1px, transparent 1px);
  background-size: 7mm 7mm; }
.pano .bar { position: absolute; left: 0; right: 0; top: 0; height: 2.2mm; background: #d9483b; }
.pano .hd { position: absolute; top: 6mm; left: 12mm; right: 12mm; display: flex; justify-content: space-between; align-items: baseline; }
.pano .hd .k { color: #d9483b; font-weight: 800; font-size: 11pt; display: flex; align-items: center; gap: 2.4mm; }
.pano .hd .k i { width: 3mm; height: 3mm; background: #d9483b; border-radius: .7mm; display: inline-block; }
.pano .hd .r { color: #8a8478; font-size: 9pt; }
.pano .frame { position: absolute; top: 15mm; left: 50%; transform: translateX(-50%); height: 270mm; width: 202.5mm;
  background: #fff; padding: 1.6mm; border: 0.5pt solid #ddd7ca; border-radius: 2mm; box-shadow: 0 1mm 3mm rgba(60,50,30,.10); }
.pano img { width: 100%; height: 100%; object-fit: contain; display: block; }
.pano .ft { position: absolute; bottom: 4.5mm; left: 12mm; right: 12mm; display: flex; justify-content: space-between; color: #8a8478; font-size: 8.5pt; }

/* toc */
.tocpage { break-after: page; }
.kicker { color: #d9483b; font-weight: 800; font-size: 10pt; display: flex; align-items: center; gap: 2.2mm; }
.kicker i { width: 2.8mm; height: 2.8mm; background: #d9483b; border-radius: .6mm; display: inline-block; }
h2.pt { margin: 1.5mm 0 1mm; font-size: 22pt; font-weight: 900; color: #161513; letter-spacing: -.2pt; }
.ptsub { color: #8a8478; font-size: 9.5pt; margin-bottom: 4mm; padding-bottom: 3mm; border-bottom: 0.5pt solid #ddd7ca; }
.toc { columns: 3; column-gap: 6mm; }
.tocpage h2.pt { font-size: 17pt; margin-top: 0.5mm; }
.tocpage .ptsub { margin-bottom: 2.5mm; padding-bottom: 2mm; }
.toc .chap { margin: 0 0 1.2mm; }
.toc .ch { break-after: avoid; }
.toc .ch { display: flex; align-items: baseline; gap: 1.6mm; font-weight: 800; font-size: 8pt; border-bottom: 0.4pt solid #e3ded2; padding-bottom: 0.6mm; margin-bottom: 0.8mm; }
.toc .ch b { color: #d9483b; font-weight: 900; }
.toc .ch .dots, .toc .it .dots { flex: 1; border-bottom: 0.4pt dotted #c9c2b4; transform: translateY(-1mm); min-width: 4mm; }
.toc .ch .pg, .toc .it .pg { font-variant-numeric: tabular-nums; color: #3a3631; font-weight: 700; }
.toc .it { display: block; position: relative; padding-left: 4.6mm; padding-right: 5.5mm; font-size: 6.5pt; line-height: 1.26; color: #4a463f; break-inside: avoid; page-break-inside: avoid; -webkit-column-break-inside: avoid; }
.toc .it .n { position: absolute; left: 0; top: 0; }
.toc .it .pg { position: absolute; right: 0; bottom: 0; }
.toc .it .dots { display: none; }
.toc .it .n { color: #d9483b; font-weight: 700; width: 4mm; flex: none; }
.toc .it .t { }
.toc a { color: inherit; border: 0; }
.toc .front { break-inside: avoid; margin-bottom: 1.2mm; }
.arch { margin-top: 3mm; break-inside: avoid; background: rgba(255,252,246,.7); border: 0.5pt solid #e3ded2; border-radius: 3mm; padding: 2.6mm 3.5mm 1.6mm; }
.arch h3 { margin: 0 0 0.6mm; font-size: 11pt; font-weight: 900; }
.arch h3 b { color: #d9483b; margin-right: 2mm; }
.arch .note { color: #8a8478; font-size: 8.6pt; margin: 0 0 1.5mm; }
.archsvg { width: 100%; height: auto; display: block; }

/* chapters */
.chapter { break-before: page; }
.chead { display: flex; align-items: flex-end; justify-content: space-between; border-bottom: 0.6pt solid #ddd7ca; padding-bottom: 2.5mm; margin-bottom: 4mm; break-after: avoid; }
.chead .no { font-size: 30pt; font-weight: 900; color: #d9483b; line-height: 1; margin-right: 4mm; }
.chead .tt { display: flex; align-items: flex-end; }
.chead h2 { margin: 0; font-size: 20pt; font-weight: 900; line-height: 1.15; color: #161513; }
.chead .kk { color: #d9483b; font-size: 9pt; font-weight: 800; margin-bottom: 0.6mm; }
.chead .rg { color: #8a8478; font-size: 9.5pt; font-weight: 700; white-space: nowrap; padding-bottom: 1mm; }
.opener { display: grid; grid-template-columns: 1fr 50mm; gap: 4.5mm; align-items: stretch; margin-bottom: 4.5mm; break-inside: avoid; }
.flowbox { background: #f6f4ef; border: 0.5pt solid #e3ded2; border-radius: 3mm; padding: 3mm 3.5mm 2mm; display: flex; align-items: center;
  background-image: linear-gradient(rgba(120,112,96,0.06) 1px, transparent 1px), linear-gradient(90deg, rgba(120,112,96,0.06) 1px, transparent 1px); background-size: 5mm 5mm; }
.flowsvg { width: 100%; height: auto; display: block; font-family: "Noto Sans CJK SC", sans-serif; }
.thumb { margin: 0; display: flex; flex-direction: column; align-items: center; }
.thumb .imgwrap { width: 50mm; aspect-ratio: 1242 / 1660; border: 0.5pt solid #ddd7ca; border-radius: 2mm; overflow: hidden; background: #fff; box-shadow: 0 0.6mm 1.8mm rgba(60,50,30,.10); }
.thumb img { width: 100%; height: 100%; object-fit: contain; display: block; }
.thumb figcaption { margin-top: 1.2mm; font-size: 7.6pt; color: #8a8478; text-align: center; line-height: 1.35; }

.item { break-inside: avoid; background: #fff; border: 0.5pt solid #e4dfd4; border-radius: 2.8mm; padding: 3mm 4mm 3mm; margin: 0 0 2.8mm; box-shadow: 0 0.3mm 0.8mm rgba(60,50,30,.04); }
.item h3 { margin: 0 0 1.2mm; font-size: 11.2pt; line-height: 1.4; font-weight: 800; color: #1b1a18; display: flex; gap: 2.4mm; align-items: flex-start; }
.item h3 .num { flex: none; background: #d9483b; color: #fff; font-size: 8.6pt; font-weight: 800; border-radius: 1.4mm; padding: 0.2mm 1.8mm; margin-top: 0.7mm; min-width: 7mm; text-align: center; }
.item p { margin: 0.6mm 0 0; color: #33302b; }
.mk { color: #c2402f; font-weight: 800; background: #fbeeea; border-radius: 1mm; padding: 0 0.8mm; white-space: nowrap; }
.prompt { margin-top: 2mm; background: #f8f6f1; border: 0.5pt solid #e6e0d4; border-left: 1.1mm solid #d9483b; border-radius: 1.8mm; padding: 1.8mm 3mm; break-inside: avoid; }
.prow { display: grid; grid-template-columns: 15mm 1fr; gap: 2mm; align-items: start; }
.prow + .prow { margin-top: 1.2mm; padding-top: 1.2mm; border-top: 0.4pt dashed #ddd6c8; }
.plab { font-size: 7.6pt; font-weight: 800; color: #fff; background: #3a3631; border-radius: 1mm; text-align: center; padding: 0.2mm 0; margin-top: 0.6mm; }
.plab.zh { background: #d9483b; }
.ptext { font-size: 9pt; line-height: 1.55; color: #2c2925; }
.ptext.en { font-family: "Noto Sans CJK SC", sans-serif; color: #3d3934; }

.advice { break-inside: avoid; margin-top: 3.5mm; background: #f3f6f1; border: 0.5pt solid #d9e2d3; border-radius: 3mm; padding: 3.2mm 4.5mm 3.4mm; }
.advice h4 { margin: 0 0 1.6mm; font-size: 11pt; font-weight: 900; color: #2f5d3a; }
.advice h4 span { color: #d9483b; margin-right: 2mm; }
.advice ul { margin: 0; padding-left: 4.5mm; }
.advice li { margin: 0.6mm 0; font-size: 9.2pt; line-height: 1.55; color: #33302b; }
.advice li b { color: #2f5d3a; }

/* last page */
.summary { break-before: page; }
table.wf { width: 100%; border-collapse: separate; border-spacing: 0; margin-top: 2mm; font-size: 9pt; }
table.wf th { background: #1d1c1a; color: #fff; font-weight: 800; text-align: left; padding: 2mm 2.6mm; }
table.wf th:first-child { border-radius: 2mm 0 0 0; }
table.wf th:last-child { border-radius: 0 2mm 0 0; }
table.wf td { padding: 2mm 2.6mm; border-bottom: 0.4pt solid #e3ded2; vertical-align: top; line-height: 1.5; }
table.wf tr:nth-child(even) td { background: #faf8f3; }
table.wf td.a { font-weight: 800; white-space: nowrap; }
table.wf td .arr { color: #d9483b; font-weight: 900; }
.usage { margin-top: 6mm; background: #f6f4ef; border: 0.5pt solid #e3ded2; border-radius: 3mm; padding: 4mm 5mm; break-inside: avoid; }
.usage h4 { margin: 0 0 1.5mm; font-size: 11pt; font-weight: 900; }
.usage p { margin: 0.8mm 0; font-size: 9pt; color: #3a3631; }
.usage .sig { margin-top: 2.5mm; font-weight: 800; }
"""

def toc_html(pages):
    def pg(key):
        return str(pages.get(key, "00"))
    front = '<div class="front">'
    for key, label in [("cover", "封面"), ("pano", "一图总览 · 全景速查"), ("toc", "目录与全景联动架构图")]:
        front += f'<div class="ch"><a href="#{key}">{label}</a><span class="dots"></span><span class="pg">{pg(key)}</span></div>'
    front += '</div>'
    blocks = [front]
    data = parse()[1]
    for idx, sc in enumerate(SCENES):
        items = data[idx]["items"]
        b = f'<div class="chap"><div class="ch"><b>{sc["no"]}</b><a href="#ch{sc["no"]}">{html.escape(sc["title"])}</a><span class="dots"></span><span class="pg">{pg("ch"+sc["no"])}</span></div>'
        for it in items:
            b += f'<div class="it"><span class="n">{it["n"]:02d}</span><a class="t" href="#it{it["n"]}">{html.escape(it["title"])}</a><span class="dots"></span><span class="pg">{pg("it"+str(it["n"]))}</span></div>'
        b += '</div>'
        blocks.append(b)
    blocks.append(f'<div class="front"><div class="ch"><a href="#summary">跨场景高频组合工作流 · 使用说明</a><span class="dots"></span><span class="pg">{pg("summary")}</span></div></div>')
    return '<div class="toc">' + "".join(blocks) + "</div>"

def build(pages):
    intro, sections, outro = parse()
    assert len(sections) == 8, len(sections)
    nums = [it["n"] for s in sections for it in s["items"]]
    assert nums == list(range(1, 71)), nums
    intro_txt = [l for l in intro if not l.startswith(">")]
    src_line = [l[2:].strip() for l in intro if l.startswith(">")]

    cover_scenes = "".join(
        f'<div class="sc"><b>{s["no"]}</b><span class="nm">{html.escape(s["short"])}</span><span class="rg">{s["rng"]}</span><span class="ds">{html.escape(s["tag"])}</span></div>'
        for s in SCENES)

    parts = [f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>2026年度 Google AI 实用技巧｜图文并茂解决方案</title><style>{CSS}</style></head><body>']
    parts.append(f'''<section class="cover" id="cover">
<div class="bar"></div>
<div class="eyebrow"><i></i>图解 Google AI · 2026 年度解决方案</div>
<h1><span>2026年度 Google AI 实用技巧</span><span class="l2"><span class="sep">｜</span>图文并茂解决方案</span></h1>
<div class="sub">8 大场景 · 70 条实操方案：从办公协作、助手代办、学习研究、编程开发，到居家消费、旅行导航、影像创作与安全守护，配全景总图、场景流程图与速查卡。</div>
<div class="pills"><span class="pill red">8 大场景 · 70 条方案</span><span class="pill">2026 年度完整版</span></div>
<div class="scenes">{cover_scenes}</div>
<div class="intro">{inline(intro_txt[0]) if intro_txt else ""}<div class="src">{inline(src_line[0]) if src_line else ""}　{inline(src_line[1]) if len(src_line)>1 else ""}</div></div>
<div class="foot"><div class="sig">Haitao Pan · XWork Technologies LLC 解决方案支持<small>基于 Google 2026 年度公开技巧整理 · 中文整理版</small></div><div class="xwork">XWork</div></div>
</section>''')

    parts.append('''<section class="pano" id="pano">
<div class="bar"></div>
<div class="hd"><div class="k"><i></i>一图总览 · 全景速查</div><div class="r">8 大场景 · 70 条技巧 · 场景联动与落地建议</div></div>
<div class="frame"><img src="panorama.png" alt="2026年度 Google AI 实用技巧全景图"></div>
<div class="ft"><span>2026年度 Google AI 实用技巧全景图</span><span>后页按 01–08 场景展开全部 70 条方案</span></div>
</section>''')

    parts.append(f'''<section class="tocpage" id="toc">
<div class="kicker"><i></i>目录 · CONTENTS</div>
<h2 class="pt">目录</h2>
<div class="ptsub">8 大场景、70 条方案与跨场景组合工作流，页码对应本 PDF。</div>
{toc_html(pages)}
<div class="arch"><h3><b>◆</b>Google AI 8 大场景协同链路图</h3><p class="note">左侧是原文技巧涉及的产品与工具，右侧是 8 大场景；同一工具可服务多个场景，同一场景也会串联多个工具。</p>{arch_svg()}<p class="note" style="margin:0.6mm 0 0; text-align:center;">连线表示该产品或工具在对应场景的原文技巧中被直接使用</p></div>
</section>''')

    for idx, sc in enumerate(SCENES):
        items = sections[idx]["items"]
        parts.append(f'''<section class="chapter" id="ch{sc["no"]}">
<div class="chead"><div class="tt"><span class="no">{sc["no"]}</span><div><div class="kk">场景 {sc["no"]} · 图文解决方案</div><h2>{html.escape(sc["title"])}</h2></div></div><div class="rg">条目 {sc["rng"]} · 共 {len(items)} 条</div></div>
<div class="opener"><div class="flowbox">{flow_svg(sc)}</div>
<figure class="thumb"><div class="imgwrap"><img src="{sc["card"]}" alt="{html.escape(sc["title"])}速查卡"></div><figcaption>场景速查卡 · {sc["rng"]}</figcaption></figure></div>''')
        for it in items:
            parts.append(f'<article class="item" id="it{it["n"]}"><h3><span class="num">{it["n"]:02d}</span><span>{inline(it["title"])}</span></h3>{render_blocks(it["blocks"])}</article>')
        lis = "".join(f'<li><b>{html.escape(a)}</b>：{html.escape(b)}</li>' for a, b in sc["tips"])
        parts.append(f'<div class="advice"><h4><span>▸</span>场景落地建议与组合用法</h4><ul>{lis}</ul></div></section>')

    rows = [
        ("零散笔记", "简历要点", "01", "提供原始成果记录和目标职位描述，强化动作动词、量化结果，并与目标岗位对齐。"),
        ("Meet 纪要", "会后跟进", "01", "Quick notes 默认生成一页纪要；会后一键起草跟进邮件，并把行动项同步到 Google Tasks。"),
        ("Sheets 填充", "引用核对", "01", "一次最多填充 3,000 个单元格，每个单元格附网页来源引用，便于复查事实。"),
        ("笔记本资料", "Canvas 测验", "02 → 03", "笔记本集中保存资料后，用 Canvas 把课堂材料变成抽认卡或选择题测验。"),
        ("Gemini Live 查看", "整理成文档", "02", "对准说明书或比较中的商品，请它整理成 Google Doc 或 Sheet，准备好后通知你。"),
        ("手绘草图", "可运行应用", "04", "拍照上传到 Gemini 并选择 Canvas，生成应用预览，再实时调整颜色或功能。"),
        ("Docs MCP", "编码智能体", "04", "接入实时 Gemini API 文档与 Agent Skills，评估通过率 96.3%。"),
        ("订阅收据", "支出梳理", "05", "让 Gmail 中的 Gemini 列出近 6 个月订阅的服务、月费和续订日期，再用 Price Insights 跟踪价格。"),
        ("AI Mode Canvas", "定制行程", "06", "说明同行人、预算和节奏，生成航班、酒店和每日停留点，再用 Ask Maps 处理途中问题。"),
        ("Photos 素材", "视频与回顾", "07", "用 Video Remix 或节拍视频处理片段，年底用 2026 Recap 回顾并在分享前调整。"),
        ("可疑短信", "先看建议", "08", "用 Circle to Search 或 Lens 查看判断建议，再决定是否点击链接或分享个人信息。"),
        ("安全检查", "账户保护", "08", "移除不用的第三方应用、设置通行密钥，并添加恢复联系人。"),
    ]
    trs = "".join(f'<tr><td class="a">{a} <span class="arr">→</span> {b}</td><td>{s}</td><td>{html.escape(d)}</td></tr>' for a, b, s, d in rows)
    parts.append(f'''<section class="summary" id="summary">
<div class="kicker"><i></i>总结 · 跨场景组合</div>
<h2 class="pt">跨场景高频组合工作流</h2>
<div class="ptsub">把单个技巧串成可以照着做的顺序。组合关系来自原文技巧本身及全景图底部的场景联动建议。</div>
<table class="wf"><thead><tr><th style="width:30%">组合工作流</th><th style="width:12%">场景</th><th>怎么接着用</th></tr></thead><tbody>{trs}</tbody></table>
<div class="usage"><h4>版权与使用说明</h4>
<p>本方案整理自 Google 于 2026 年 12 月 21 日发布的《70 of our most helpful tips and prompts of 2026》（作者 Molly McHugh-Johnson），70 条内容全部译自原文，未补充原文之外的数据或案例。</p>
<p>正文中的链接指向原文引用的 Google 官方页面与产品入口，可在 PDF 中直接点击。功能的可用范围、语言、设备和订阅条件以各条原文说明为准。</p>
<p>提示词框同时保留英文原文与中文参考，可直接复制使用；其中的下划线和方括号为需要替换的内容。</p>
<p>{html.escape(outro)}</p>
<p class="sig">Haitao Pan · XWork Technologies LLC 解决方案支持</p></div>
</section>''')
    parts.append("</body></html>")
    HTML.write_text("\n".join(parts), encoding="utf-8")

def render():
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    "--generate-pdf-document-outline", "--run-all-compositor-stages-before-draw",
                    f"--print-to-pdf={PDF}", HTML.as_uri()], check=True, capture_output=True)

def locate():
    r = PdfReader(str(PDF))
    pages = {}
    texts = [p.extract_text() or "" for p in r.pages]
    # outline
    def walk(items):
        for it in items:
            if isinstance(it, list):
                walk(it)
            else:
                try:
                    pg = r.get_destination_page_number(it) + 1
                except Exception:
                    continue
                yield it.title, pg
    outline = list(walk(r.outline))
    return r, texts, outline

def locate_pages():
    import pymupdf, unicodedata
    doc = pymupdf.open(str(PDF))
    def norm(t):
        t = unicodedata.normalize("NFKC", t)
        return "".join(t.split()).replace("‒", "–").replace("-", "–")
    texts = [norm(p.get_text()) for p in doc]
    toc_idx = [i for i, t in enumerate(texts) if "CONTENTS" in t]
    found = {"cover": 1, "pano": 2, "toc": (toc_idx[0] + 1) if toc_idx else 3}
    start = 0
    for i, t in enumerate(texts):
        if norm("场景 01 · 图文解决方案") in t:
            start = i
            break
    sections = parse()[1]
    for idx, sc in enumerate(SCENES):
        prev = found.get("ch" + SCENES[idx-1]["no"], start + 1) - 1 if idx else start
        marker = norm(f"场景 {sc['no']} · 图文解决方案")
        hits = [i for i in range(start, len(texts)) if marker in texts[i]]
        if hits:
            found["ch" + sc["no"]] = hits[0] + 1
        for it in sections[idx]["items"]:
            key = norm(it["title"])[:14]
            key = norm(it["title"])
            hits = [i for i in range(max(start, prev), len(texts)) if key in texts[i]]
            if hits:
                found["it" + str(it["n"])] = hits[0] + 1
                prev = hits[0]
            else:
                print("not found", it["n"], key)
    hits = [i for i in range(start, len(texts)) if "跨场景高频组合工作流" in texts[i] and "总结" in texts[i]]
    if hits:
        found["summary"] = hits[-1] + 1
    return found, len(doc), [t + 1 for t in toc_idx]

def main():
    pages = {}
    for rnd in range(5):
        build(pages)
        render()
        found, n, toc_pages = locate_pages()
        print("round", rnd + 1, "pages", n, "toc", toc_pages, "summary", found.get("summary"))
        if found == pages:
            print("converged")
            break
        pages = found
    TOC_JSON.write_text(json.dumps(pages, ensure_ascii=False, indent=1))
    missing = [k for k, v in pages.items() if not v]
    print("missing", missing)
    print(json.dumps(pages, ensure_ascii=False))

if __name__ == "__main__":
    main()
