# -*- coding: utf-8 -*-
import html
E = html.escape
FONT = "Noto Sans CJK SC, sans-serif"

def flow_svg(steps):
    """steps: list of (kind, title, sub). kind: n normal, g guard (local read-only / desensitize / approval), o new-file output."""
    n = len(steps)
    W, H = 1000, 196
    gap = 34
    nw = (W - 8 - gap * (n - 1)) / n
    nh = 128
    y = 16
    p = [f'<svg class="flow" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img">',
         '<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#c4473a"/></marker></defs>']
    for i, (kind, t, s) in enumerate(steps):
        x = 4 + i * (nw + gap)
        if kind == "g":
            fill, stroke, tc, sc, sw = "#fdf1ef", "#d9483b", "#b5382c", "#8a4a42", 2.4
        elif kind == "o":
            fill, stroke, tc, sc, sw = "#1d1c1a", "#1d1c1a", "#ffffff", "#cfcac0", 2
        else:
            fill, stroke, tc, sc, sw = "#fffdf9", "#ddd6c8", "#1b1a18", "#7d776c", 1.6
        label = {"g": "护栏节点", "o": "新文件输出"}.get(kind, "步骤")
        p.append(f'<rect x="{x:.1f}" y="{y}" width="{nw:.1f}" height="{nh}" rx="14" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
        badge_fill = "#d9483b" if kind != "o" else "#ffffff"
        badge_tc = "#ffffff" if kind != "o" else "#1d1c1a"
        p.append(f'<circle cx="{x+22:.1f}" cy="{y+24}" r="13" fill="{badge_fill}"/>')
        p.append(f'<text x="{x+22:.1f}" y="{y+29.5}" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="800" fill="{badge_tc}">{i+1}</text>')
        lab_fill = "#b5382c" if kind == "g" else ("#cfcac0" if kind == "o" else "#a39c90")
        p.append(f'<text x="{x+42:.1f}" y="{y+29.5}" font-family="{FONT}" font-size="13" font-weight="700" fill="{lab_fill}">{label}</text>')
        p.append(f'<text x="{x+nw/2:.1f}" y="{y+70}" text-anchor="middle" font-family="{FONT}" font-size="20" font-weight="800" fill="{tc}">{E(t)}</text>')
        subs = s if isinstance(s, (list, tuple)) else [s]
        for j, ln in enumerate(subs[:2]):
            p.append(f'<text x="{x+nw/2:.1f}" y="{y+96 + j*20}" text-anchor="middle" font-family="{FONT}" font-size="13.5" fill="{sc}">{E(ln)}</text>')
        if i < n - 1:
            x1 = x + nw + 5
            x2 = x + nw + gap - 6
            p.append(f'<line x1="{x1:.1f}" y1="{y+nh/2}" x2="{x2:.1f}" y2="{y+nh/2}" stroke="#c4473a" stroke-width="2.4" marker-end="url(#ah)"/>')
    ly = H - 16
    p.append(f'<rect x="6" y="{ly-12}" width="14" height="14" rx="3" fill="#fdf1ef" stroke="#d9483b" stroke-width="2"/>')
    p.append(f'<text x="28" y="{ly}" font-family="{FONT}" font-size="14" fill="#6f6a60">砖红高亮 = 本地只读 / 脱敏边界 / 审批确认</text>')
    p.append(f'<rect x="372" y="{ly-12}" width="14" height="14" rx="3" fill="#1d1c1a"/>')
    p.append(f'<text x="394" y="{ly}" font-family="{FONT}" font-size="14" fill="#6f6a60">深色 = 写入新文件或新对话，原文件不动</text>')
    p.append("</svg>")
    return "".join(p)

def arch_svg():
    W, H = 1000, 430
    p = [f'<svg class="arch" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img">',
         '<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="#c4473a"/></marker></defs>',
         f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="#fbfaf6" stroke="#e3ded2" stroke-width="1.6"/>',
         '<rect x="18" y="17" width="11" height="11" rx="2" fill="#d9483b"/>',
         f'<text x="37" y="28" font-family="{FONT}" font-size="17" font-weight="700" fill="#3a3732">DSH 运行时与插件协同架构 · 本地优先，按需插拔</text>']
    def box(x, y, w, h, title, lines, kind="normal"):
        st = {"normal": ("#ffffff", "#d9d3c6", "#1b1a18", "#7d776c"),
              "core": ("#1d1c1a", "#1d1c1a", "#ffffff", "#cfcac0"),
              "guard": ("#fdf1ef", "#d9483b", "#b5382c", "#8a4a42"),
              "out": ("#f3f6fb", "#3d6fd8", "#23478f", "#5b6b86")}[kind]
        s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{st[0]}" stroke="{st[1]}" stroke-width="{2.2 if kind=="guard" else 1.6}"/>',
             f'<text x="{x+w/2}" y="{y+29}" font-family="{FONT}" font-size="17.5" font-weight="800" fill="{st[2]}" text-anchor="middle">{E(title)}</text>']
        for j, ln in enumerate(lines):
            s.append(f'<text x="{x+w/2}" y="{y+54 + j*22}" font-family="{FONT}" font-size="14" fill="{st[3]}" text-anchor="middle">{E(ln)}</text>')
        return "".join(s)
    def arrow(x1, y1, x2, y2):
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#c4473a" stroke-width="2.4" marker-end="url(#ar)"/>'
    p.append(box(20, 58, 214, 156, "本地目录 / 只读源材料", ["notes/ · inbox/ · bills/", "papers/ · trip/ · media/", "原始文件默认只读", "敏感材料先脱敏"], "guard"))
    p.append(box(20, 240, 214, 122, "工作区说明与模板", ["templates/ · rules/", "固定格式、脱敏规则", "同一套约定反复复用"]))
    p.append(box(300, 58, 222, 304, "DSH Harness 核心", ["「一切皆插件」运行时", "", "CLI · 终端 / 无界面", "Web · 本地 Web UI", "ACP · 程序调用会话", "", "读写文件 · 运行命令", "委派工作 · 维护计划", "", "仍处开发者预览阶段"], "core"))
    p.append(box(588, 52, 192, 68, "子智能体 / 任务板", ["拆分委派 · 共享任务归属"]))
    p.append(box(588, 130, 192, 68, "电脑操作 CUA", ["仅限已允许的应用"]))
    p.append(box(588, 208, 192, 68, "云端与本地 Provider", ["DeepSeek / 兼容接口"]))
    p.append(box(588, 286, 192, 68, "插件 · MCP · 定时提醒", ["dsh plugin 按 profile 管理"]))
    p.append(box(826, 58, 154, 146, "审批护栏", ["需审批先询问", "先看命令原文", "检查日志上传", "核对插件来源"], "guard"))
    p.append(box(826, 240, 154, 122, "新文件输出", ["out/ 下的新文件", "对照表 / 摘要", "差异可复查"], "out"))
    p.append(arrow(236, 136, 296, 136))
    p.append(arrow(236, 300, 296, 276))
    for yy in (86, 164, 242, 320):
        p.append(arrow(524, yy, 584, yy))
    p.append(arrow(782, 150, 822, 130))
    p.append(arrow(903, 206, 903, 236))
    p.append(f'<text x="20" y="406" font-family="{FONT}" font-size="14" fill="#6f6a60">模型仍可能走云端 API；使用官方模型 API 时会话日志上传默认开启。沙箱和审批能降低风险，但不能保证不出错。</text>')
    p.append("</svg>")
    return "".join(p)
