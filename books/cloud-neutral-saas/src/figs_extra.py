#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from figlib import *

def numbered(f, x, y, n, tone="navy", r=17):
    fill, stroke, tcol = PAL[tone]
    f.parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{stroke}"/>')
    f.text(x, y + r * 0.38, str(n), r * 1.05, "#FFFFFF", "bold", "middle")

# ---------- F04 共享控制面与产品应用面 ----------
def f04():
    f = Fig(1240, 850, "一个控制面，多种产品运行方式", "共享控制面管理能力、付费、开通与撤销；产品应用面完成连接、网络管理和 AI 任务")
    f.box(330, 118, 280, 66, "平台运营 / 租户管理员", tone="slate", tsize=18)
    f.box(40, 118, 260, 66, "产品 Profile 与部署绑定", tone="amber", tsize=17)
    f.box(930, 118, 270, 66, "计费模块 · 订单与支付事实", tone="coral", tsize=17)
    # control plane
    f.group(40, 236, 1160, 250, "共享控制面", "navy")
    f.box(70, 282, 300, 80, "产品与能力目录", tone="white", tsize=18)
    f.box(70, 382, 300, 80, "身份、租户与成员关系", tone="white", tsize=18)
    f.box(470, 322, 300, 100, "开通、变更、暂停与退出", tone="white", tsize=18)
    f.box(880, 322, 290, 100, "权益版本与用量规则", tone="white", tsize=18)
    f.arrow([(370, 322), (420, 322), (420, 352), (468, 352)])
    f.arrow([(370, 422), (420, 422), (420, 392), (468, 392)])
    f.arrow([(770, 372), (878, 372)])
    # profile -> registry (down left gutter)
    f.arrow([(170, 184), (170, 280)], TEAL)
    # admin -> lifecycle
    f.arrow([(470, 184), (470, 320)])
    # commerce -> rights
    f.arrow([(1065, 184), (1065, 320)], CORAL)
    f.label(1065, 222, "确认或撤销", 13.5, "#B5432F")
    # middle
    f.box(40, 530, 280, 76, "Portal / 多端 App", tone="teal", tsize=18)
    # apps
    f.group(40, 640, 800, 180, "产品应用面", "teal")
    f.box(64, 684, 752, 52, "各服务校验主体、租户与资源权限", tone="white", tsize=17)
    for i, t in enumerate(["XConnect · 连接", "Zero · 网络与策略", "工作区 · 任务与工具"]):
        x = 64 + i * 254
        f.box(x, 752, 240, 50, t, tone="white", tsize=16)
        f.arrow([(x + 120, 736), (x + 120, 750)], TEAL)
    # rights -> guard
    f.arrow([(1025, 422), (1025, 660), (818, 660), (818, 684)])
    f.label(1025, 560, "带版本和期限的授权范围", 13.5)
    # portal -> guard
    f.arrow([(180, 606), (180, 638)])
    f.label(232, 630, "业务请求", 13.5, TEAL_D, anchor="start")
    # events
    f.box(880, 684, 320, 80, "按租户归属的用量与执行记录", tone="amber", tsize=17)
    f.arrow([(840, 777), (878, 777)], "#6B8290")
    # events -> commerce
    f.arrow([(1200, 724), (1222, 724), (1222, 151), (1202, 151)], CORAL)
    f.label(1150, 640, "计量与对账", 13.5, "#B5432F")
    # events -> lifecycle : up through gap between lifecycle and rights, into lifecycle right edge
    f.arrow([(940, 684), (940, 512), (620, 512), (620, 424)], "#6B8290")
    f.label(780, 500, "开通结果", 13, MUTED)
    f.text(40, 842, "边界是职责划分：授权校验在各服务执行；连接转发、模型推理和大文件下载不必逐次请求中央控制面。", 13.5, MUTED)
    return f.save("f04-control-application-plane")

for fn in (f04,):
    print(fn())
