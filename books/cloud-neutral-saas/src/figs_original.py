#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from figlib import *

# ---------- F01 Shipyard 架构逻辑图 ----------
def f01():
    f = Fig(1200, 880, "Shipyard 架构逻辑图", "产品入口、Blueprint 组合、Deck / Keel / 业务插件 / 产品服务、Rigging 适配器与 Voyage 部署配置")
    f.box(290, 118, 620, 64, "产品入口 · XConnect / XConnect Zero / XWorkmate / 自定义", tone="navy", tsize=19)
    f.box(40, 214, 250, 84, "Blueprint", ["产品 Profile 与组合"], tone="amber", tsize=20)
    f.box(330, 214, 540, 84, "Deck · Portal / 页面 / 导航 / BFF", tone="teal", tsize=20)
    f.arrow([(600, 182), (600, 212)])
    f.arrow([(290, 256), (328, 256)], TEAL, dash="7 5")
    f.label(309, 244, "选择", 13, TEAL_D)
    # keel band
    f.group(40, 340, 1120, 150, "", "navy")
    f.text(600, 372, "Keel · 共享 SaaS Core", 21, NAVY, "bold", "middle")
    items = ["身份与租户", "产品与能力目录", "开通与权益", "用量与审计"]
    for i, it in enumerate(items):
        f.box(70 + i * 270, 392, 250, 76, it, tone="white", tsize=18)
    f.arrow([(600, 298), (600, 338)])
    # plugins and product services
    f.box(90, 540, 470, 96, "业务插件", ["Crew · Ledger · Passbook · Logbook · Cargo · Beacon"], tone="violet", tsize=20, bsize=15.5)
    f.box(640, 540, 470, 96, "产品服务", ["XConnect / Zero / AI Workspace"], tone="violet", tsize=20, bsize=15.5)
    f.arrow([(325, 540), (325, 492)], NAVY)
    f.label(325, 524, "遵循契约", 13)
    f.arrow([(875, 540), (875, 492)], NAVY)
    f.label(875, 524, "遵循契约", 13)
    # blueprint selects app: route down the outer left margin, clear of the Keel band
    f.arrow([(40, 256), (18, 256), (18, 588), (88, 588)], TEAL, dash="7 5")
    f.label(30, 322, "选择", 13, TEAL_D)
    # rigging
    f.box(200, 690, 760, 92, "Rigging · 基础设施适配器", ["Fluxgate · Breakwater · Hold · Signal · Remit · Lookout"], tone="slate", tsize=20, bsize=15.5)
    f.arrow([(325, 636), (325, 688)])
    f.arrow([(875, 636), (875, 688)])
    f.box(985, 690, 190, 92, "Voyage", ["部署配置", "Workshop · Dock", "Fleet · Horizon"], tone="amber", tsize=19, bsize=14)
    f.arrow([(985, 736), (962, 736)], TEAL, dash="7 5")
    f.label(985 - 0, 676, "", 12)
    f.label(1090, 812, "Voyage 绑定环境 → Rigging", 13.5, TEAL_D)
    f.text(40, 850, "实线：调用或依赖方向；虚线：选择 / 绑定。图中边界为职责划分，多个模块可由同一进程提供。", 14, MUTED)
    return f.save("f01-shipyard-architecture")

# ---------- F02 技术选型层次图 ----------
def f02():
    f = Fig(1200, 860, "Shipyard 技术选型层次图", "入口与边缘、产品体验、共享契约与业务、产品插件、数据与交付，以及运行发布和可观测性")
    f.box(60, 120, 520, 90, "入口与边缘 · Traefik / Caddy / HAProxy", ["VPS Fluxgate · Rust / Pingora"], tone="navy", tsize=19)
    f.box(660, 120, 480, 90, "可选公开能力 · Cloudflare Pages / Worker", ["公开匿名请求"], tone="slate", tsize=19, dash="7 5")
    f.arrow([(580, 165), (658, 165)], TEAL, dash="7 5")
    f.label(619, 150, "公开分流", 13, TEAL_D)
    f.arrow([(900, 210), (900, 262), (560, 262), (560, 214)], "#6B8290", dash="4 4")
    f.label(730, 256, "故障回源", 13, MUTED)
    f.box(200, 290, 800, 92, "产品体验 · Next.js / TypeScript / Node.js", ["产品页 · 用户中心 · 同源 BFF"], tone="teal", tsize=20)
    f.arrow([(320, 210), (320, 288)])
    f.box(60, 450, 520, 96, "共享契约与业务 · Go API", ["身份与租户 · 权益 · 审计 · 计费"], tone="navy", tsize=20)
    f.box(660, 450, 480, 96, "产品插件 · XConnect / Zero / XWorkmate", ["业务 API · AI 工具与任务"], tone="violet", tsize=19)
    f.arrow([(400, 382), (400, 448)])
    f.arrow([(800, 382), (800, 448)])
    f.arrow([(660, 498), (582, 498)])
    f.box(200, 610, 800, 92, "数据与交付 · PostgreSQL / 缓存 / 队列", ["Vault / ESO · 备份与恢复"], tone="amber", tsize=20)
    f.arrow([(320, 546), (320, 608)])
    f.arrow([(880, 546), (880, 608)])
    f.box(60, 740, 520, 84, "运行与发布 · Docker Compose / K3s / Kubernetes", ["GitOps / FluxCD / Flagger"], tone="slate", tsize=18)
    f.box(660, 740, 480, 84, "可观测性 · OpenTelemetry / OTLP", ["Grafana / VictoriaMetrics"], tone="slate", tsize=18)
    # source: Deploy -.交付.-> Experience, Deploy -.交付.-> Core, Observe -.观测.-> Core
    f.arrow([(60, 782), (28, 782), (28, 336), (198, 336)], TEAL, dash="7 5")
    f.arrow([(28, 498), (58, 498)], TEAL, dash="7 5")
    f.label(28, 300, "交付", 13, TEAL_D)
    # route through the gap between the core/plugin row and the data layer, then up into Core's right edge
    f.arrow([(1140, 782), (1174, 782), (1174, 578), (612, 578), (612, 524), (582, 524)], "#6B8290", dash="5 4")
    f.label(1174, 730, "观测", 13, MUTED)
    return f.save("f02-technology-layers")

# ---------- F03 产品入口与服务调用关系 ----------
def f03():
    f = Fig(1240, 1000, "产品入口与服务调用关系", "产品域名、DNS 与 TLS 代理入口、VPS 全功能 Portal 与 Fluxgate 公开分流、共享与产品服务 API")
    xs = [40, 450, 860]
    labels = [("console.svc.plus · 平台聚合与管理", "navy"), ("xconnect.svc.plus · 产品站", "teal"), ("后续产品入口 · XConnect-Zero / XWorkMate", "slate")]
    for x, (t, tone) in zip(xs, labels):
        f.box(x, 118, 340, 64, t, tone=tone, tsize=16.5)
        f.arrow([(x + 170, 182), (x + 170, 214)])
    f.box(40, 216, 1160, 60, "DNS · 记录、目标、TTL", tone="white", tsize=18)
    f.arrow([(620, 276), (620, 304)])
    f.box(40, 306, 1160, 60, "TLS 与代理入口 · K3s Traefik / 独立部署可选 Caddy 或 HAProxy", tone="navy", tsize=18)
    f.arrow([(300, 366), (300, 410)])
    f.label(300, 396, "应用路径，含账户与支付", 13.5)
    f.arrow([(940, 366), (940, 410)], TEAL)
    f.label(940, 396, "可选的匿名公开路径", 13.5, TEAL_D)
    f.box(60, 412, 480, 84, "VPS 全功能 Portal", ["页面、导航、同源 BFF"], tone="navy", tsize=20)
    f.box(700, 412, 480, 84, "VPS Fluxgate · 路由、上游与观测", tone="teal", tsize=19)
    f.arrow([(540, 440), (698, 440)], "#6B8290", dash="4 4")
    f.label(619, 430, "云上游故障回退", 12.5, MUTED)
    f.arrow([(698, 474), (542, 474)], "#6B8290", dash="4 4")
    f.label(619, 494, "Fluxgate 故障时直达", 12.5, MUTED)
    f.box(700, 540, 230, 70, "Cloudflare Pages", ["预渲染与静态资源"], tone="slate", tsize=16, bsize=13)
    f.box(950, 540, 230, 70, "公开 SSR Worker", ["按需"], tone="slate", tsize=16, bsize=13)
    f.arrow([(815, 496), (815, 538)], TEAL)
    f.arrow([(1065, 496), (1065, 538)], TEAL)
    # native apps
    f.box(40, 640, 220, 80, "移动端与桌面端 App", tone="slate", tsize=16.5)
    f.box(300, 630, 900, 80, "产品和共享服务 API", tone="teal", tsize=20)
    f.arrow([(260, 680), (298, 680)])
    f.arrow([(300, 496), (300, 628)])
    svcs = [("Accounts", "账户、身份绑定、会话、权限"), ("Billing", "计费支付与权益目标边界"), ("Content Service", "内容读取、索引与渲染"),
            ("Distribution", "版本目录与下载渠道"), ("XConnect / XConnect-Zero", "连接与私有网络"), ("AI Workspace", "会话与任务")]
    widths = [170, 170, 180, 170, 236, 160]
    xs2 = []
    xx = 40
    for w_ in widths:
        xs2.append(xx); xx += w_ + 14
    for i, (t, b) in enumerate(svcs):
        x = xs2[i]
        f.box(x, 770, widths[i], 84, t, [b], tone="white", tsize=15.5, bsize=12.5)
        f.arrow([(x + widths[i] / 2, 740), (x + widths[i] / 2, 768)])
    f.parts.append(f'<path d="M {xs2[0] + widths[0]/2} 740 H {xs2[5] + widths[5]/2}" stroke="{NAVY}" stroke-width="2.2" fill="none"/>')
    f.arrow([(750, 710), (750, 738)])
    base = [("Knowledge · 内容源", "→ Content Service", 40 + 2 * 197), ("客户端发布 CI", "签名制品与发布矩阵 → Distribution", 40 + 3 * 197)]
    f.box(xs2[2], 890, widths[2], 76, "Knowledge · 内容源", tone="amber", tsize=15)
    f.arrow([(xs2[2] + widths[2] / 2, 890), (xs2[2] + widths[2] / 2, 856)], "#6B8290")
    f.box(xs2[3], 890, widths[3], 76, ["客户端发布 CI"], ["签名制品与发布矩阵"], tone="amber", tsize=15, bsize=12.5)
    f.arrow([(xs2[3] + widths[3] / 2, 890), (xs2[3] + widths[3] / 2, 856)], "#6B8290")
    f.box(xs2[5] - 40, 890, widths[5] + 40, 76, "模型、Agent、工具与数据源", ["按方案接入"], tone="amber", tsize=15, bsize=12.5)
    f.arrow([(xs2[5] + widths[5] / 2, 890), (xs2[5] + widths[5] / 2, 856)], "#6B8290")
    # AI Workspace -.->|按需访问私有资源| XConnect / XConnect-Zero : draw below the row, bold dashed
    xa = xs2[5] + widths[5] / 2
    xp = xs2[4] + widths[4] / 2
    f.arrow([(xa, 854), (xa, 876), (xp, 876), (xp, 856)], TEAL_D, dash="8 5", sw=3.2)
    f.label((xa + xp) / 2 + 30, 872, "按需访问私有资源", 13.5, TEAL_D, weight="bold")
    f.label(40 + 5 * 197 - 8, 800, "", 12)
    f.text(40, 985, "虚线：回退或按需路径。AI Workspace 按需访问私有资源（XConnect / XConnect-Zero）。PostgreSQL、SQLite（受限范围）、缓存、队列、OAuth/OIDC 与 OpenTelemetry 为相应服务提供基础能力。", 13.5, MUTED)
    return f.save("f03-entry-and-services")

for fn in (f01, f02, f03):
    print(fn())
