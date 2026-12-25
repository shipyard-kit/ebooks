#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from figlib import *
from figs_extra import numbered

def step_card(f, x, y, w, h, n, title, lines, tone, lsize=14, lh=23):
    fill, stroke, tcol = PAL[tone]
    f.rect(x, y, w, h, "#FFFFFF", stroke, 1.8, 12)
    numbered(f, x + 30, y + 32, n, tone, 16)
    f.text(x + 56, y + 39, title, 18, tcol, "bold")
    f.lines(x + 18, y + 76, lines, lsize, INK, lh=lh)

# ---------- F12 从推广到收款 ----------
def f12():
    f = Fig(1240, 760, "从推广到收款的示范旅程", "以 XConnect 为样板，把一个产品从推广、注册、激活、订阅、收款到续费所需的配置、页面和验收用例一起交付")
    steps = [
        ("发现", ["公众号、小红书和 X 使用不同", "活动标识指向同一产品页。", "公开缓存只放通用页面，个性化", "归因动作走私有接口。"], "teal"),
        ("注册", ["产品站把注册交给 Console。", "短期、一次性的随机引用恢复", "产品、活动与允许的返回路径。", "邀请加入团队与广告归因分别保存。"], "navy"),
        ("选择范围", ["Accounts 返回可用个人与", "团队空间。Portal 显示付款", "主体和受益空间。切换空间时", "重新取价和授权。"], "amber"),
        ("激活与订阅", ["试用用户可先使用再升级。", "XConnect 取首次成功连接，", "Zero 取首台设备按策略接入，", "XWorkmate 取首次任务成功完成。"], "violet"),
        ("收款与开通", ["服务端按租户、产品和价格", "版本建立订单。渠道通知验签", "并核对商户、金额、币种及订单。", "回跳页分别展示待确认、", "已付款待开通、已生效。"], "coral"),
        ("续费与再推广", ["渠道结算报表逐笔核对收款、", "手续费、退款和净到账。", "续费单独统计。自愿分享时", "生成新推荐标识，保留原获客来源。"], "slate"),
    ]
    w = 370
    h = 250
    for i, (t, ls, tone) in enumerate(steps):
        col, row = i % 3, i // 3
        x = 40 + col * (w + 25)
        y = 125 + row * (h + 50)
        step_card(f, x, y, w, h, i + 1, t, ls, tone, 15, 27)
    # arrows row 1
    for col in range(2):
        x = 40 + col * (w + 25) + w
        f.arrow([(x + 3, 125 + h / 2), (x + 22, 125 + h / 2)])
    # connector from 3 to 4
    x3 = 40 + 2 * (w + 25) + w / 2
    x4 = 40 + w / 2
    yb = 125 + h
    f.arrow([(x3, yb + 2), (x3, yb + 25), (x4, yb + 25), (x4, yb + 48)])
    for col in range(2):
        x = 40 + col * (w + 25) + w
        f.arrow([(x + 3, 125 + h + 50 + h / 2), (x + 22, 125 + h + 50 + h / 2)])
    f.text(40, 740, "推广服务故障时允许完成购买，恢复后按事件 ID 补算。下载点击只计下载意图。", 14, MUTED)
    return f.save("f12-promotion-to-payment")

# ---------- F13 P0–P2 与渐进实施 ----------
def f13():
    f = Fig(1240, 900, "Core API v1 P0–P2 与渐进实施顺序", "上：Core API v1 分阶段收敛与 2026-12-25 状态；下：平台渐进实施阶段 0–6")
    p = [
        ("P0 · 契约冻结与类型生成", ["core-v1.yaml 冻结 OpenAPI 3.1.0", "权威规范（4 组 16 端点）；", "零依赖生成器 cmd/corev1gen", "输出 Go / TS 类型。"], "已完成", "teal"),
        ("P1 · 契约测试与影子校验", ["递归 OpenAPI 3.1 校验、幂等", "409 Conflict、207 部分批量失败", "与 decision_version 单调递增测试。"], "已完成", "teal"),
        ("P2 · 持久化、门控与旧路由割接", ["持久表、CoreV1Store、handler", "与特性门控；旧路由按开关与", "EdgeRoutingConfig 逐个切流退役。"], "基础设施与代码就绪，待切流", "amber"),
    ]
    w = 370
    for i, (t, ls, st, tone) in enumerate(p):
        x = 40 + i * (w + 25)
        fill, stroke, tcol = PAL[tone]
        f.rect(x, 120, w, 250, "#FFFFFF", stroke, 1.8, 14)
        f.text(x + 20, 158, t, 18, tcol, "bold")
        f.lines(x + 20, 196, ls, 14.5, INK, lh=26)
        f.pill(x + 20, 316, st, tone, 14)
        if i < 2:
            f.arrow([(x + w + 3, 245), (x + w + 22, 245)])
    f.text(40, 420, "平台渐进实施顺序", 20, NAVY, "bold")
    stages = [
        ("0", "建立现状清单"), ("1", "XConnect 依赖清单"), ("2", "身份契约收敛"), ("3", "计费、内容与下载"),
        ("4", "基础设施适配器"), ("5a", "XConnect-Zero"), ("5b", "XWorkMate / AI Workspace"), ("6", "按需扩展"),
    ]
    w2 = 270
    for i, (n, t) in enumerate(stages):
        col, row = i % 4, i // 4
        x = 40 + col * (w2 + 23)
        y = 450 + row * 150
        tone = "navy" if row == 0 else "teal"
        f.rect(x, y, w2, 110, "#FFFFFF", PAL[tone][1], 1.8, 12)
        numbered(f, x + 34, y + 36, n, tone, 19 if len(n) == 1 else 17)
        f.text(x + 64, y + 43, t, 16.5, PAL[tone][2], "bold")
        if col < 3:
            f.arrow([(x + w2 + 3, y + 55), (x + w2 + 20, y + 55)])
    # connector 3 -> 4
    xr = 40 + 3 * (w2 + 23) + w2 / 2
    xl = 40 + w2 / 2
    f.arrow([(xr, 560), (xr, 585), (xl, 585), (xl, 598)])
    f.text(40, 790, "先完成 XConnect 个人首次订阅与开通，随后验证跨租户路径，再扩大到工作区和第三方扩展。", 15, INK)
    f.text(40, 820, "若发现订单归属不明、重复入账或撤销延迟超过约定期限，暂停扩大试点，保留差异清单和原写入路径。", 15, INK)
    f.text(40, 872, "P2 待开启 CORE_V1_POSTGRES_ENABLED 完成影子对账与 Stripe/IAP 重放核验后再关闭旧路由开关。", 14, MUTED)
    return f.save("f13-p0-p2-rollout")

# ---------- F14 三个产品验证共享边界 ----------
def f14():
    f = Fig(1240, 800, "三个产品如何验证共享边界", "XConnect 先验证独立产品站，XConnect-Zero 验证同一产品家族内的权限和故障隔离，XWorkMate / AI Workspace 再验证跨业务复用")
    f.box(340, 116, 560, 60, "console.svc.plus · 平台聚合与管理入口", tone="navy", tsize=18)
    cols = [
        ("XConnect", "xconnect", "先验证独立产品站", ["获取客户端、订阅、查看剩余", "流量、完成连接设置"], ["套餐与连接资格的映射、连接", "配置和使用量展示规则"], ["公开分流故障回到 VPS。目录", "不可用时保留账户与订阅，标明", "下载信息暂不可用。"], "teal"),
        ("XConnect-Zero", "xconnect-zero", "验证权限和故障隔离", ["创建私有网络、邀请成员、", "接入设备、发布访问策略"], ["网络、成员关系、设备、", "策略版本及撤销记录"], ["控制面中断时，已授权连接按上次", "有效策略及其期限运行。暂停新增", "授权，恢复后先同步撤销。"], "amber"),
        ("XWorkMate / AI Workspace", "xworkmate", "验证跨业务复用", ["网页或客户端进入工作区、", "选择模型、发起任务并查看结果"], ["工作区成员、配置、凭据引用、", "会话、运行记录与用量归属"], ["模型提供方不可用时保留可访问的", "历史记录。运行结果未知时先查", "状态，避免重复执行或重复计费。"], "violet"),
    ]
    w = 370
    f.parts.append(f'<path d="M620 176 V200" stroke="{NAVY}" stroke-width="2.2"/>')
    f.parts.append(f'<path d="M{40+w/2} 200 H{40+2*(w+25)+w/2}" stroke="{NAVY}" stroke-width="2.2"/>')
    for i, (t, pid, role, work, state, fail, tone) in enumerate(cols):
        x = 40 + i * (w + 25)
        fill, stroke, tcol = PAL[tone]
        f.arrow([(x + w / 2, 200), (x + w / 2, 226)], stroke)
        f.rect(x, 228, w, 530, "#FFFFFF", stroke, 1.8, 14)
        f.parts.append(f'<path d="M{x} 242 a14 14 0 0 1 14 -14 h{w-28} a14 14 0 0 1 14 14 v66 h-{w} z" fill="{stroke}"/>')
        f.text(x + w / 2, 266, t, 20, "#FFFFFF", "bold", "middle")
        f.text(x + w / 2, 294, pid + " · " + role, 14, "#FFFFFF", "normal", "middle")
        yy = 336
        for title, ls in [("用户要完成的工作", work), ("产品拥有的状态", state), ("可选能力失效时的体验", fail)]:
            f.text(x + 22, yy, title, 15.5, tcol, "bold")
            yy += 30
            for ln in ls:
                f.text(x + 22, yy, ln, 14.5, INK)
                yy += 25
            yy += 18
    f.text(40, 786, "后两者先复用已有入口，独立域名和部署时机按用户入口、发布节奏和容量决定。表中的产品 ID 为规划用名。", 14, MUTED)
    return f.save("f14-three-products-boundary")

for fn in (f12, f13, f14):
    print(fn())
