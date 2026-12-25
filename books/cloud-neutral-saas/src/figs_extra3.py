#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from figlib import *
from figs_extra import numbered

def header_card(f, x, y, w, h, head, sub, lines, tone, hsize=18, lsize=14.5, lh=25):
    fill, stroke, tcol = PAL[tone]
    f.rect(x, y, w, h, "#FFFFFF", stroke, 1.8, 14)
    hh = 64 if sub else 48
    f.parts.append(f'<path d="M{x} {y+14} a14 14 0 0 1 14 -14 h{w-28} a14 14 0 0 1 14 14 v{hh-14} h-{w} z" fill="{stroke}"/>')
    f.text(x + w / 2, y + (30 if sub else hh / 2 + hsize * 0.36), head, hsize, "#FFFFFF", "bold", "middle")
    if sub:
        f.text(x + w / 2, y + 53, sub, 13, "#FFFFFF", "normal", "middle")
    yy = y + hh + lsize + 16
    for ln in lines:
        f.text(x + 18, yy, ln, lsize, INK)
        yy += lh

# ---------- F07 三层调用面隔离 ----------
def f07():
    f = Fig(1240, 720, "三层调用面隔离", "Core API v1 按调用方划分三层入口，各层使用不同的认证方式，内部调用面不向外部浏览器开放")
    cols = [
        ("Layer 1 · Browser / BFF", "/api/*", [
            "仅面向浏览器同源请求",
            "HttpOnly 会话 Cookie + CSRF 校验",
            ["Portal 同源 BFF 将 Cookie 转换为", "服务端上下文"],
            "禁止把 S2S 凭据下发至浏览器"], "teal"),
        ("Layer 2 · Client / Product", "/v1/*", [
            "面向桌面 / 移动端与第一方产品后端",
            "统一使用 OIDC Bearer JWT",
            "经 GET /.well-known/jwks.json 验签",
            "按需调用 POST /v1/introspect",
            ""], "navy"),
        ("Layer 3 · Internal S2S", "/v1/internal/*", [
            "仅限集群内或受控服务间调用",
            "强制 Service Token / mTLS 认证",
            "显式 tenant_id 上下文",
            "强制 Idempotency-Key",
            ["边缘网关与 frontend-router 层阻断", "外部浏览器直连"]], "coral"),
    ]
    w = 370
    for i, (h, path, lines, tone) in enumerate(cols):
        x = 40 + i * (w + 25)
        fill, stroke, tcol = PAL[tone]
        f.rect(x, 130, w, 420, "#FFFFFF", stroke, 1.8, 14)
        f.parts.append(f'<path d="M{x} 144 a14 14 0 0 1 14 -14 h{w-28} a14 14 0 0 1 14 14 v76 h-{w} z" fill="{stroke}"/>')
        f.text(x + w / 2, 172, h, 19, "#FFFFFF", "bold", "middle")
        f.text(x + w / 2, 204, path, 18, "#FFFFFF", "bold", "middle", family=MONO)
        yy = 262
        for ln in lines:
            if ln:
                f.parts.append(f'<circle cx="{x+28}" cy="{yy-5}" r="4" fill="{stroke}"/>')
                for k, sub in enumerate(ln if isinstance(ln, list) else [ln]):
                    f.text(x + 44, yy + k * 26, sub, 15.5, INK)
                if isinstance(ln, list):
                    yy += 26 * (len(ln) - 1)
            yy += 46
    # callers row
    callers = [("浏览器", "teal"), ("桌面 / 移动端 App · 第一方产品后端", "navy"), ("集群内服务", "coral")]
    for i, (t, tone) in enumerate(callers):
        x = 40 + i * (w + 25)
        f.box(x + 40, 590, w - 80, 60, t, tone=tone, tsize=16)
        f.arrow([(x + w / 2, 590), (x + w / 2, 552)], PAL[tone][1])
    f.text(40, 700, "调用方自下而上进入对应调用层；Layer 3 在边缘被阻断外部浏览器直连。", 14, MUTED)
    return f.save("f07-three-layer-call-surface")

# ---------- F08 Pool / Bridge / Silo ----------
def f08():
    f = Fig(1240, 800, "共享优先，按能力选择隔离强度", "按共享 Pool、混合 Bridge 与独享 Silo 三种模式选择隔离强度；隔离决策按租户和能力分别做")
    cols = [
        ("共享 Pool", "小团队的默认方案", [
            ("用法", ["共用 Portal、Go 服务和 PostgreSQL。", "查询、唯一约束、对象路径、缓存和", "队列消费均校验租户范围。"]),
            ("选择依据", ["先证明跨租户拒绝、单租户导出", "和按租户限流有效。"])], "teal"),
        ("混合 Bridge", "部分能力专用", [
            ("用法", ["保留统一身份与运营入口，为特定", "工作区分配专用执行队列，或将某个", "租户的数据迁入独立数据库。"]),
            ("选择依据", ["共享池经限流后仍影响其他用户，", "或某类数据需要独立恢复和保留策略。"])], "amber"),
        ("独享 Silo", "特定租户独立部署", [
            ("用法", ["为特定租户独立部署应用与存储，", "复用同一制品、控制契约和升级流程。"]),
            ("选择依据", ["明确的隔离需求足以覆盖额外成本，", "且团队能演练升级、恢复和迁出。"])], "coral"),
    ]
    w = 370
    for i, (h, sub, secs, tone) in enumerate(cols):
        x = 40 + i * (w + 25)
        fill, stroke, tcol = PAL[tone]
        f.rect(x, 130, w, 440, "#FFFFFF", stroke, 1.8, 14)
        f.parts.append(f'<path d="M{x} 144 a14 14 0 0 1 14 -14 h{w-28} a14 14 0 0 1 14 14 v66 h-{w} z" fill="{stroke}"/>')
        f.text(x + w / 2, 168, h, 22, "#FFFFFF", "bold", "middle")
        f.text(x + w / 2, 196, sub, 14, "#FFFFFF", "normal", "middle")
        # mini tenant diagram
        dy = 232
        if i == 0:
            f.rect(x + 30, dy, w - 60, 70, fill, stroke, 1.4, 8)
            for k, t in enumerate(["租户 A", "租户 B", "租户 C"]):
                f.rect(x + 46 + k * 96, dy + 16, 84, 38, "#FFFFFF", stroke, 1.2, 6)
                f.text(x + 88 + k * 96, dy + 41, t, 14, tcol, "bold", "middle")
            f.text(x + w / 2, dy + 92, "共享应用与共享存储", 13.5, MUTED, "normal", "middle")
        elif i == 1:
            f.rect(x + 30, dy, 200, 70, fill, stroke, 1.4, 8)
            for k, t in enumerate(["租户 A", "租户 B"]):
                f.rect(x + 42 + k * 92, dy + 16, 84, 38, "#FFFFFF", stroke, 1.2, 6)
                f.text(x + 84 + k * 92, dy + 41, t, 14, tcol, "bold", "middle")
            f.rect(x + 246, dy, 94, 70, "#FFFFFF", stroke, 1.6, 8, dash="6 4")
            f.text(x + 293, dy + 41, "租户 C", 14, tcol, "bold", "middle")
            f.text(x + w / 2, dy + 92, "统一入口，专用队列或独立数据库", 13.5, MUTED, "normal", "middle")
        else:
            for k, t in enumerate(["租户 A", "租户 B", "租户 C"]):
                f.rect(x + 30 + k * 106, dy, 96, 70, fill, stroke, 1.4, 8)
                f.text(x + 78 + k * 106, dy + 41, t, 14, tcol, "bold", "middle")
            f.text(x + w / 2, dy + 92, "各自独立的应用与存储，同一制品", 13.5, MUTED, "normal", "middle")
        yy = dy + 130
        for title, ls in secs:
            f.text(x + 24, yy, title, 15.5, tcol, "bold")
            yy += 26
            for ln in ls:
                f.text(x + 24, yy, ln, 14.5, INK)
                yy += 24
            yy += 10
    f.rect(40, 596, 1160, 170, "#EEF2F5", "#8AA0AE", 1.6, 12)
    f.text(60, 628, "隔离覆盖请求离开 API 后的每一步", 17, NAVY, "bold")
    notes = [
        "· 独立域名、独立前端镜像、独立数据存储是三个可分别选择的部署条件。",
        "· 共享表以租户和资源联合定位，必要时叠加数据库行级策略；后台任务从可信任务记录恢复租户范围。",
        "· 对外分享、索引检索和缓存命中执行同一归属检查；跨租户运维使用单独授权并记录操作范围和原因。",
        "· 共享资源争用：先给登录、付款确认与撤销处理保留连接和并发预算，再限制每个租户的 AI 并行任务、网络轮询与重试次数。",
    ]
    f.lines(60, 660, notes, 14.5, INK, lh=26)
    return f.save("f08-pool-bridge-silo")

for fn in (f07, f08):
    print(fn())
