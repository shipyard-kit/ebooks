#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from figlib import *
from figs_extra import numbered

# ---------- F11 部署形态与 Cloud Run Mode A ----------
def f11():
    f = Fig(1240, 900, "部署形态与 Cloud Run Mode A", "本地或单机开发、VPS / K3s 自托管、VPS + 云边缘混合，以及晋级前的弹性灰度卸载")
    rows = [
        ("本地或单机开发", "Workshop", ["用本地进程或容器启动 Portal、Go API 与 PostgreSQL，", "按需启用已验证的适配器。"], ["真实页面、API 契约和数据库迁移", "可以独立验证。"], "slate"),
        ("VPS / K3s 自托管", "Dock / Fleet", ["Traefik 接入，VPS 常驻全功能 Portal，Go 服务与", "PostgreSQL 走私有连接；镜像按 digest 固定。"], ["检查容器就绪、优雅退出、", "数据库恢复和灰度回退。"], "navy"),
        ("VPS + 云边缘混合", "Horizon", ["公开无状态流量可按路径经 VPS Fluxgate 导向 Pages", "或按需 SSR Worker；账户、订阅、支付和业务 API 继续走自托管。"], ["页面与资源同版、两级回退和", "写入路径分别验收。"], "teal"),
    ]
    y = 120
    f.text(330, 112, "运行方式", 15, MUTED, "bold")
    f.text(880, 112, "验收重点", 15, MUTED, "bold")
    y = 124
    for t, preset, run, acc, tone in rows:
        fill, stroke, tcol = PAL[tone]
        f.rect(40, y, 250, 110, fill, stroke, 1.8, 12)
        f.text(165, y + 50, t, 18, tcol, "bold", "middle")
        f.text(165, y + 78, preset, 14, MUTED, "normal", "middle")
        f.rect(306, y, 540, 110, "#FFFFFF", LINE, 1.5, 12)
        f.lines(324, y + 46, run, 14.5, INK, lh=26)
        f.rect(862, y, 338, 110, "#FFFFFF", LINE, 1.5, 12)
        f.lines(880, y + 46, acc, 14.5, INK, lh=26)
        y += 124
    # Mode A flow
    f.group(40, y + 6, 1160, 360, "弹性灰度卸载（Cloud Run Mode A）· prod-k3s-v6（2 vCPU / 3.8Gi RAM）晋级前", "coral", lsize=17)
    gy = y + 60
    steps = [
        ("不可变镜像", ["GHCR OCI Digest"], "slate"),
        ("distribution 同步", ["GCP Artifact Registry"], "amber"),
        ("临时 Cloud Run 实例", ["canary-<svc>-<sha>", "minScale=0 · maxScale=1", "DB_MAX_OPEN_CONNS=2"], "coral"),
        ("六大链路", ["无副作用探针"], "teal"),
        ("自动回收", ["默认 30m（15–60m）", "*/15 孤儿收割", "90m 硬上限"], "navy"),
    ]
    w = 206
    for i, (t, b, tone) in enumerate(steps):
        x = 60 + i * (w + 22)
        f.box(x, gy, w, 120, t, b, tone=tone, tsize=16.5, bsize=13)
        if i < 4:
            f.arrow([(x + w + 2, gy + 60), (x + w + 20, gy + 60)])
    f.rect(60, gy + 146, 1120, 130, "#FFFFFF", "#E0604F", 1.5, 12)
    f.text(80, gy + 176, "验收重点", 16, "#B5432F", "bold")
    f.lines(80, gy + 206, ["零生产 DB 双写风险、消除集群内试错 Surge Pod 内存峰值、", "无 :latest 引用与零孤儿实例残留。"], 15, INK, lh=28)
    f.text(40, 886, "部署形态共用产品 Profile 和应用契约；环境配置选择入口、服务地址、凭据引用和运行组件。", 14, MUTED)
    return f.save("f11-deployment-modes-cloudrun")

print(f11())
