#!/usr/bin/env python3
"""Render clean architecture diagrams (Graphviz + PIL). No captions, dates, or signatures in-figure."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "diagrams" / "src"
PNG = ROOT / "diagrams" / "png"
SVG = ROOT / "diagrams" / "svg"
GIF = ROOT / "diagrams" / "gif"
FONT_TTC = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SC = 2  # Noto Sans CJK SC

# Shared palette (aligned with existing 图解 series)
WHITE = "#FFFFFF"
INK = "#1F2933"
MUTED = "#52606D"
LINE = "#9AA5B1"
FILL = "#F5F7FA"
BLUE_FILL = "#EAF2FF"
BLUE = "#4C7BD9"
GREEN_FILL = "#EEF8F0"
GREEN = "#3E8E5A"
AMBER_FILL = "#FFFBEA"
AMBER = "#C99A06"
SIDE_FILL = "#F3F0FF"
SIDE = "#6B5CA5"

GV_HEAD = """
graph [bgcolor="white", fontname="Noto Sans CJK SC", fontsize=16, pad=0.35, nodesep=0.42, ranksep=0.55];
node [shape=box, style="rounded,filled", fillcolor="#F5F7FA", color="#9AA5B1", fontname="Noto Sans CJK SC", fontsize=16, margin="0.22,0.12", penwidth=1.4];
edge [color="#52606D", fontname="Noto Sans CJK SC", fontsize=14, penwidth=1.4, arrowsize=0.8];
"""


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    path = FONT_BOLD if bold else FONT_TTC
    return ImageFont.truetype(path, size, index=SC)


def write_dot(name: str, body: str) -> Path:
    SRC.mkdir(parents=True, exist_ok=True)
    path = SRC / f"{name}.dot"
    path.write_text(f"digraph G {{\n{GV_HEAD}\n{body}\n}}\n", encoding="utf-8")
    return path


def render_dot(name: str, dpi: int = 160) -> Path:
    SRC.mkdir(parents=True, exist_ok=True)
    PNG.mkdir(parents=True, exist_ok=True)
    SVG.mkdir(parents=True, exist_ok=True)
    dot = SRC / f"{name}.dot"
    png = PNG / f"{name}.png"
    svg = SVG / f"{name}.svg"
    r = subprocess.run(
        ["dot", f"-Gdpi={dpi}", "-Tpng", str(dot), "-o", str(png)],
        capture_output=True,
    )
    if r.returncode != 0:
        raise RuntimeError(r.stderr.decode() or r.stdout.decode())
    subprocess.run(["dot", "-Tsvg", str(dot), "-o", str(svg)], check=True)
    return png


def text_size(draw: ImageDraw.ImageDraw, text: str, f: ImageFont.FreeTypeFont) -> tuple[int, int]:
    box = draw.textbbox((0, 0), text, font=f)
    return box[2] - box[0], box[3] - box[1]


def center_text(draw, xy, text, f, fill=INK):
    x0, y0, x1, y1 = xy
    w, h = text_size(draw, text, f)
    draw.text(((x0 + x1 - w) / 2, (y0 + y1 - h) / 2 - 1), text, font=f, fill=fill)


def draw_round(draw, xy, r, fill, outline, width=2):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)


def draw_multiline_center(draw, xy, lines, f, fill=INK, gap=4):
    x0, y0, x1, y1 = xy
    heights = [text_size(draw, line, f)[1] for line in lines]
    total = sum(heights) + gap * (len(lines) - 1)
    y = (y0 + y1 - total) / 2
    for line, h in zip(lines, heights):
        w, _ = text_size(draw, line, f)
        draw.text(((x0 + x1 - w) / 2, y), line, font=f, fill=fill)
        y += h + gap


def arrow(draw, start, end, color=MUTED, width=3, head=12):
    x0, y0 = start
    x1, y1 = end
    draw.line([start, end], fill=color, width=width)
    # simple downward or left/right arrow head
    from math import atan2, cos, sin

    ang = atan2(y1 - y0, x1 - x0)
    left = (x1 - head * cos(ang - 0.4), y1 - head * sin(ang - 0.4))
    right = (x1 - head * cos(ang + 0.4), y1 - head * sin(ang + 0.4))
    draw.polygon([end, left, right], fill=color)


def render_hero() -> Path:
    """Two-layer architecture: forms above, bus below, capabilities on the side, Workflow orchestrates."""
    W, H = 1400, 900
    im = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(im)
    title_f = font(17, True)
    lab_f = font(16, True)
    body_f = font(15)
    small_f = font(13)
    pad = 28

    # --- Workflow bar (full width) ---
    wf = (pad, pad, W - pad, 200)
    draw_round(d, wf, 16, AMBER_FILL, AMBER, 2)
    d.text((wf[0] + 22, wf[1] + 16), "Harness Workflow", font=title_f, fill=INK)
    d.text((wf[0] + 22, wf[1] + 42), "编排总线", font=small_f, fill=MUTED)
    steps = ["开会话", "按需装配", "步进", "路由", "闸门", "执行与观察", "验证", "回退"]
    sx0, sy0 = wf[0] + 22, wf[1] + 80
    sx1, sy1 = wf[2] - 22, wf[3] - 20
    gap = 10
    n = len(steps)
    box_w = ((sx1 - sx0) - gap * (n - 1)) / n
    box_h = 52
    y = sy0 + 8
    centers = []
    for i, name in enumerate(steps):
        x = sx0 + i * (box_w + gap)
        box = (x, y, x + box_w, y + box_h)
        draw_round(d, box, 10, WHITE, AMBER, 2)
        center_text(d, box, name, body_f, INK)
        centers.append(((x + x + box_w) / 2, y + box_h))
        if i < n - 1:
            x_from = x + box_w + 1
            x_to = x + box_w + gap - 1
            midy = y + box_h / 2
            arrow(d, (x_from, midy), (x_to, midy), AMBER, 3, 8)

    # Arrow from workflow down to bus area (orchestration)
    main_top = 228
    cap_w = 250
    cap_x0 = W - pad - cap_w
    main_x1 = cap_x0 - 28

    # --- Left: two layers ---
    forms_box = (pad, main_top, main_x1, 470)
    draw_round(d, forms_box, 16, WHITE, LINE, 2)
    d.text((forms_box[0] + 20, forms_box[1] + 16), "挂载形态", font=lab_f, fill=INK)
    d.text((forms_box[0] + 20, forms_box[1] + 42), "看起来像四类产品，对 Harness 都是挂载", font=small_f, fill=MUTED)
    forms = ["MCP", "Skills", "运行时 plugin", "Computer-Use 工具"]
    fx0, fy0 = forms_box[0] + 20, forms_box[1] + 80
    fx1, fy1 = forms_box[2] - 20, forms_box[3] - 20
    fg = 14
    fw = ((fx1 - fx0) - fg * 3) / 4
    fh = 88
    form_centers = []
    for i, name in enumerate(forms):
        x = fx0 + i * (fw + fg)
        box = (x, fy0, x + fw, fy0 + fh)
        draw_round(d, box, 12, BLUE_FILL, BLUE, 2)
        if " " in name or "-" in name or "plugin" in name or "工具" in name:
            # split long labels
            if name == "运行时 plugin":
                draw_multiline_center(d, box, ["运行时", "plugin"], body_f, INK)
            elif name == "Computer-Use 工具":
                draw_multiline_center(d, box, ["Computer-Use", "工具"], body_f, INK)
            else:
                center_text(d, box, name, body_f, INK)
        else:
            center_text(d, box, name, body_f, INK)
        form_centers.append(((x + x + fw) / 2, fy0 + fh))

    bus_box = (pad, 560, main_x1, H - pad)
    draw_round(d, bus_box, 16, WHITE, BLUE, 3)
    d.text((bus_box[0] + 20, bus_box[1] + 16), "插件总线", font=lab_f, fill=INK)
    d.text((bus_box[0] + 20, bus_box[1] + 42), "统一契约：登记、调用、权限、取消、回传", font=small_f, fill=MUTED)
    stages = ["登记", "调用", "权限", "取消", "回传"]
    bx0, by0 = bus_box[0] + 20, bus_box[1] + 84
    bx1 = bus_box[2] - 20
    bgap = 12
    bw = ((bx1 - bx0) - bgap * 4) / 5
    bh = 86
    bus_centers_top = []
    bus_right_mid = None
    for i, name in enumerate(stages):
        x = bx0 + i * (bw + bgap)
        box = (x, by0, x + bw, by0 + bh)
        draw_round(d, box, 12, BLUE_FILL, BLUE, 2)
        center_text(d, box, name, lab_f, INK)
        bus_centers_top.append(((x + x + bw) / 2, by0))
        if i == 4:
            bus_right_mid = (x + bw, by0 + bh / 2)
        if i < 4:
            arrow(d, (x + bw + 1, by0 + bh / 2), (x + bw + bgap - 1, by0 + bh / 2), BLUE, 3, 8)

    # Forms down to bus
    for (cx, cy) in form_centers:
        arrow(d, (cx, cy + 4), (cx, bus_box[1] - 2), MUTED, 3, 10)
    mid_x = (forms_box[0] + forms_box[2]) / 2
    tag = "都是挂载，共用一份契约"
    tw, th = text_size(d, tag, body_f)
    tag_y = (forms_box[3] + bus_box[1]) / 2 - th / 2
    # white label behind the four arrows
    d.rounded_rectangle(
        (mid_x - tw / 2 - 10, tag_y - 4, mid_x + tw / 2 + 10, tag_y + th + 4),
        radius=6,
        fill=WHITE,
        outline=LINE,
        width=1,
    )
    d.text((mid_x - tw / 2, tag_y), tag, font=body_f, fill=MUTED)

    # Arrow from workflow to main (orchestration)
    arrow(d, ((pad + main_x1) / 2, wf[3]), ((pad + main_x1) / 2, forms_box[1] - 2), AMBER, 3, 10)

    # --- Right: capabilities, aligned to the bus so hooks stay horizontal ---
    cap_box = (cap_x0, bus_box[1], W - pad, bus_box[3])
    draw_round(d, cap_box, 16, WHITE, SIDE, 2)
    d.text((cap_box[0] + 16, cap_box[1] + 14), "总线上的能力", font=lab_f, fill=INK)
    d.text((cap_box[0] + 16, cap_box[1] + 38), "挂上去，而不是另起系统", font=small_f, fill=MUTED)
    caps = ["桌面操作", "浏览器", "API", "记忆", "审批", "Teams 调度"]
    cy0 = cap_box[1] + 64
    cy1 = cap_box[3] - 16
    cgap = 8
    ch = ((cy1 - cy0) - cgap * (len(caps) - 1)) / len(caps)
    cx0, cx1 = cap_box[0] + 16, cap_box[2] - 16
    for i, name in enumerate(caps):
        y = cy0 + i * (ch + cgap)
        box = (cx0, y, cx1, y + ch)
        fill = BLUE_FILL if name == "桌面操作" else SIDE_FILL
        outline = BLUE if name == "桌面操作" else SIDE
        draw_round(d, box, 10, fill, outline, 2)
        center_text(d, box, name, body_f, INK)
        midy = y + ch / 2
        arrow(d, (cx0 - 2, midy), (bus_box[2] + 2, midy), SIDE, 2, 8)

    PNG.mkdir(parents=True, exist_ok=True)
    out = PNG / "00-01-two-layer-architecture.png"
    im.save(out, "PNG")
    return out


def dots() -> list[str]:
    names = []

    write_dot(
        "00-02-four-forms-one-bus",
        """
        rankdir=TB;
        mcp [label="MCP", fillcolor="#EAF2FF", color="#4C7BD9"];
        skill [label="Skills", fillcolor="#EAF2FF", color="#4C7BD9"];
        plug [label="运行时 plugin", fillcolor="#EAF2FF", color="#4C7BD9"];
        cu [label="Computer-Use 工具", fillcolor="#EAF2FF", color="#4C7BD9"];
        {rank=same; mcp; skill; plug; cu;}
        bus [label="插件总线\\n登记 · 调用 · 权限 · 取消 · 回传", fillcolor="#EAF2FF", color="#4C7BD9", width=5.6, height=0.9];
        mcp -> bus;
        skill -> bus;
        plug -> bus;
        cu -> bus;
        """,
    )
    names.append("00-02-four-forms-one-bus")

    write_dot(
        "00-03-capabilities-on-bus",
        """
        rankdir=LR;
        bus [label="插件总线", fillcolor="#EAF2FF", color="#4C7BD9"];
        subgraph cluster_caps {
          label="";
          color="#CBD2D9";
          style="rounded,dashed";
          desk [label="桌面操作", fillcolor="#EAF2FF", color="#4C7BD9"];
          br   [label="浏览器", fillcolor="#F3F0FF", color="#6B5CA5"];
          api  [label="API", fillcolor="#F3F0FF", color="#6B5CA5"];
          mem  [label="记忆", fillcolor="#F3F0FF", color="#6B5CA5"];
          appr [label="审批", fillcolor="#F3F0FF", color="#6B5CA5"];
          team [label="Teams 调度", fillcolor="#F3F0FF", color="#6B5CA5"];
        }
        desk -> bus;
        br -> bus;
        api -> bus;
        mem -> bus;
        appr -> bus;
        team -> bus;
        """,
    )
    names.append("00-03-capabilities-on-bus")

    write_dot(
        "00-04-workflow-orchestrates",
        """
        rankdir=TB;
        wf [label="Harness Workflow", fillcolor="#FFFBEA", color="#C99A06"];
        start [label="开会话 / 开 turn", fillcolor="#FFFBEA", color="#C99A06"];
        load [label="按需装配 Skills / 记忆", fillcolor="#FFFBEA", color="#C99A06"];
        step [label="模型步进", fillcolor="#FFFBEA", color="#C99A06"];
        route [label="总线路由", fillcolor="#FFFBEA", color="#C99A06"];
        gate [label="权限闸门", fillcolor="#FFFBEA", color="#C99A06"];
        run [label="执行与观察", fillcolor="#FFFBEA", color="#C99A06"];
        ver [label="验证", fillcolor="#FFFBEA", color="#C99A06"];
        back [label="调度或回退", fillcolor="#FFFBEA", color="#C99A06"];
        bus [label="插件总线\\n登记 · 调用 · 权限 · 取消 · 回传", fillcolor="#EAF2FF", color="#4C7BD9"];
        wf -> start -> load -> step -> route -> gate -> run -> ver -> back;
        route -> bus [label="经总线派出"];
        gate -> bus [label="调用前过闸"];
        run -> bus [label="执行并回传"];
        """,
    )
    names.append("00-04-workflow-orchestrates")

    write_dot(
        "00-05-call-through-contract",
        """
        rankdir=LR;
        wf [label="Workflow 某一步", fillcolor="#FFFBEA", color="#C99A06"];
        r [label="登记", fillcolor="#EAF2FF", color="#4C7BD9"];
        c [label="调用", fillcolor="#EAF2FF", color="#4C7BD9"];
        p [label="权限", fillcolor="#EAF2FF", color="#4C7BD9"];
        x [label="执行", fillcolor="#EEF8F0", color="#3E8E5A"];
        ret [label="回传", fillcolor="#EAF2FF", color="#4C7BD9"];
        cancel [label="取消", fillcolor="#FFF4F4", color="#D64545"];
        wf -> r -> c -> p;
        p -> x [label="允许"];
        p -> cancel [label="拒绝或中断", style=dashed, color="#D64545"];
        x -> ret;
        cancel -> ret [style=dashed, color="#D64545"];
        ret -> wf;
        """,
    )
    names.append("00-05-call-through-contract")

    write_dot(
        "01-01-desktop-on-bus",
        """
        rankdir=LR;
        bus [label="插件总线", fillcolor="#EAF2FF", color="#4C7BD9"];
        desk [label="桌面操作\\nComputer-Use 挂载", fillcolor="#EAF2FF", color="#4C7BD9"];
        others [label="浏览器 / API / 记忆\\n审批 / Teams 调度", fillcolor="#F3F0FF", color="#6B5CA5", style="rounded,filled,dashed"];
        wf [label="Workflow\\n路由到桌面步骤", fillcolor="#FFFBEA", color="#C99A06"];
        wf -> bus [label="编排"];
        desk -> bus [label="挂载"];
        others -> bus [style=dashed];
        """,
    )
    names.append("01-01-desktop-on-bus")

    write_dot(
        "01-02-observe-act-loop",
        """
        rankdir=LR;
        shot [label="截屏", fillcolor="#EAF2FF", color="#4C7BD9"];
        think [label="模型看图决策", fillcolor="#EAF2FF", color="#4C7BD9"];
        act [label="点击 / 输入", fillcolor="#EAF2FF", color="#4C7BD9"];
        shot2 [label="再截屏", fillcolor="#EAF2FF", color="#4C7BD9"];
        shot -> think -> act -> shot2;
        shot2 -> think [style=dashed, label="继续观察"];
        """,
    )
    names.append("01-02-observe-act-loop")

    write_dot(
        "01-03-bus-contract-desktop",
        """
        rankdir=TB;
        reg [label="登记\\n截屏、点击、拖拽、滚动、按键、输入", fillcolor="#EAF2FF", color="#4C7BD9"];
        call [label="调用\\n经总线发出，而不是直连桌面", fillcolor="#EAF2FF", color="#4C7BD9"];
        perm [label="权限\\n截屏、键入、作用域在执行前过闸", fillcolor="#EAF2FF", color="#4C7BD9"];
        cancel [label="取消\\n中断后不再继续动作", fillcolor="#FFF4F4", color="#D64545"];
        ret [label="回传\\n截屏与结果回到总线", fillcolor="#EEF8F0", color="#3E8E5A"];
        reg -> call -> perm;
        perm -> ret [label="允许并执行"];
        perm -> cancel [style=dashed];
        cancel -> ret [style=dashed];
        """,
    )
    names.append("01-03-bus-contract-desktop")

    write_dot(
        "01-04-workflow-orchestrates-desktop",
        """
        rankdir=TB;
        step [label="Workflow 步进", fillcolor="#FFFBEA", color="#C99A06"];
        route [label="总线路由", fillcolor="#FFFBEA", color="#C99A06"];
        q [label="这一步必须看见 GUI，\\n且没有更合适的 API / 浏览器接口？", fillcolor="#FFFBEA", color="#C99A06", width=3.8];
        desk [label="桌面挂载\\n执行与观察", fillcolor="#EAF2FF", color="#4C7BD9"];
        other [label="改走 API 或浏览器挂载", fillcolor="#F3F0FF", color="#6B5CA5"];
        gate [label="权限闸门", fillcolor="#EAF2FF", color="#4C7BD9"];
        run [label="动作执行 + 截屏回传", fillcolor="#EEF8F0", color="#3E8E5A"];
        ver [label="验证后进入下一步", fillcolor="#FFFBEA", color="#C99A06"];
        step -> route -> q;
        q -> desk [label="是"];
        q -> other [label="否"];
        desk -> gate -> run -> ver;
        """,
    )
    names.append("01-04-workflow-orchestrates-desktop")

    write_dot(
        "01-05-private-loop-vs-mount",
        """
        rankdir=LR;
        subgraph cluster_a {
          label="";
          color="#D64545";
          style="rounded,dashed";
          p1 [label="私有循环", fillcolor="#FFF4F4", color="#D64545"];
          p2 [label="直连桌面", fillcolor="#FFF4F4", color="#D64545"];
          p3 [label="权限与取消不在总线", fillcolor="#FFF4F4", color="#D64545"];
          p1 -> p2 -> p3;
        }
        subgraph cluster_b {
          label="";
          color="#3E8E5A";
          style="rounded,dashed";
          b1 [label="桌面作为挂载", fillcolor="#EEF8F0", color="#3E8E5A"];
          b2 [label="经总线调用", fillcolor="#EEF8F0", color="#3E8E5A"];
          b3 [label="闸门、取消、回传可编排", fillcolor="#EEF8F0", color="#3E8E5A"];
          b1 -> b2 -> b3;
        }
        """,
    )
    names.append("01-05-private-loop-vs-mount")
    return names


def flow_gif(dot_name: str, gif_name: str) -> Path:
    """Simple moving-dot GIF along Graphviz edges."""
    from PIL import ImageDraw as _ID  # noqa

    GIF.mkdir(parents=True, exist_ok=True)
    dot = SRC / f"{dot_name}.dot"
    png = subprocess.run(["dot", "-Tpng", "-Gdpi=144", str(dot)], capture_output=True, check=True).stdout
    js = json.loads(
        subprocess.run(["dot", "-Tjson", str(dot)], capture_output=True, check=True).stdout.decode("utf-8", "replace"),
        strict=False,
    )
    base = Image.open(__import__("io").BytesIO(png)).convert("RGB")
    bb = [float(x) for x in js["bb"].split(",")]
    DPI = 144
    sx = sy = DPI / 72
    ox = (base.width - (bb[2] - bb[0]) * sx) / 2
    oy = (base.height - (bb[3] - bb[1]) * sy) / 2

    def bez(p):
        pts = []
        for i in range(0, len(p) - 1, 3):
            P = p[i : i + 4]
            if len(P) < 4:
                break
            for k in range(16):
                u = k / 16
                a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u**3
                pts.append((a * P[0][0] + b * P[1][0] + c * P[2][0] + d * P[3][0], a * P[0][1] + b * P[1][1] + c * P[2][1] + d * P[3][1]))
        if p:
            pts.append(tuple(p[-1]))
        return pts

    paths = []
    for e in js.get("edges", []):
        if "invis" in e.get("style", ""):
            continue
        for op in e.get("_draw_", []):
            if op["op"] in "bB":
                pts = [(ox + x * sx, base.height - oy - y * sy) for x, y in op["points"]]
                paths.append(bez(pts))
    frames = []
    N = 18
    for f in range(N):
        im = base.copy()
        dr = ImageDraw.Draw(im)
        for pts in paths:
            if not pts:
                continue
            L = len(pts)
            q = pts[min(L - 1, int((f / N) * (L - 1)))]
            r = 7
            dr.ellipse([q[0] - r, q[1] - r, q[0] + r, q[1] + r], fill="#2F80ED")
        frames.append(im.convert("P", palette=Image.ADAPTIVE, colors=128))
    out = GIF / f"{gif_name}.gif"
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=90, loop=0, optimize=True)
    return out


def main():
    hero = render_hero()
    print("hero", hero, hero.stat().st_size)
    for name in dots():
        png = render_dot(name)
        print("png", png, png.stat().st_size)
    g1 = flow_gif("00-05-call-through-contract", "00-05-call-through-contract")
    print("gif", g1, g1.stat().st_size)
    g2 = flow_gif("01-02-observe-act-loop", "01-02-observe-act-loop")
    print("gif", g2, g2.stat().st_size)


if __name__ == "__main__":
    main()
