#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from figlib import *
from figs_extra import numbered

def card(f, x, y, w, h, head, lines, tone="white", hsize=18, lsize=14.5, lh=None, head_h=46):
    fill, stroke, tcol = PAL[tone]
    f.rect(x, y, w, h, "#FFFFFF", stroke, 1.8, 12)
    f.parts.append(f'<path d="M{x} {y+12} a12 12 0 0 1 12 -12 h{w-24} a12 12 0 0 1 12 12 v{head_h-12} h-{w} z" fill="{stroke}"/>')
    f.text(x + w / 2, y + head_h / 2 + hsize * 0.36, head, hsize, "#FFFFFF", "bold", "middle")
    lh = lh or lsize * 1.55
    yy = y + head_h + lsize + 12
    for ln in lines:
        if isinstance(ln, tuple):
            f.text(x + 16, yy, ln[0], lsize, tcol, "bold")
            yy += lh
            for s in ln[1]:
                f.text(x + 16, yy, s, lsize, INK)
                yy += lh
            yy += 4
        else:
            f.text(x + 16, yy, ln, lsize, INK)
            yy += lh

# ---------- F05 内核四类契约 ----------
def f05():
    f = Fig(1240, 760, "内核只固定四类契约", "左侧为内核保证的行为，右侧为由外部模块决定的部分；新能力进入内核前先用两个产品验证语义")
    cards = [
        ("身份与租户", ["确定调用主体、当前租户、成员身份、", "委托范围和有效期；租户切换后重新授权。"], ["登录适配器验证外部身份；产品定义", "网络管理员、工作区编辑者等资源角色。"]),
        ("产品与能力目录", ["用稳定 ID 注册产品、能力、依赖和接口", "版本；启用前检查依赖与冲突，按版本回退。"], ["Profile 选择页面和能力，环境选择域名", "与提供方；Open Platform 维护方案说明。"]),
        ("开通与权益", ["记录租户对某个产品的开通状态，返回允许", "的动作、额度、期限、来源和决策版本。"], ["计费模块确认支付事实，产品负责资源准备", "和资源级授权；免费、自托管或管理员分配也能提供权益。"]),
        ("用量与审计", ["保留租户、产品、来源、事件 ID、时间、", "单位和关联请求，支持去重、追溯与更正。"], ["产品定义流量、设备或模型用量，计费模块", "定价，遥测适配器输出指标与追踪。"]),
    ]
    tones = ["navy", "teal", "amber", "violet"]
    y = 150
    f.text(300, 136, "内核要保证的行为", 16, NAVY, "bold", "middle")
    f.text(880, 136, "由外部模块决定的部分", 16, MUTED, "bold", "middle")
    for i, (t, a, b) in enumerate(cards):
        fill, stroke, tcol = PAL[tones[i]]
        f.rect(40, y, 220, 130, fill, stroke, 1.8, 12)
        numbered(f, 72, y + 34, i + 1, tones[i], 15)
        f.text(150, y + 76, t, 20, tcol, "bold", "middle")
        f.rect(280, y, 440, 130, "#FFFFFF", stroke, 1.6, 12)
        f.lines(300, y + 56, a, 15.5, INK, lh=30)
        f.rect(740, y, 460, 130, "#FFFFFF", "#8AA0AE", 1.6, 12, dash="7 5")
        f.lines(760, y + 56, b, 15.5, INK, lh=30)
        y += 146
    f.text(40, 742, "若必须识别 Stripe 价格 ID、网络协议或模型名称才能作出决定，就把具体规则留在对应模块。", 14, MUTED)
    return f.save("f05-four-contracts")

# ---------- F06 Core API v1 四组端点 ----------
def f06():
    f = Fig(1400, 800, "Core API v1：严格四组端点", "4 组 16 端点，OpenAPI 3.1.0 权威规范；不属于四组契约的能力留在产品应用面或商业结算适配器")
    groups = [
        ("1 · Identity & Tenant", "写入归属：shipyard-kit/accounts", [
            "GET /.well-known/jwks.json",
            "GET /v1/principal",
            "GET /v1/tenants",
            "POST /v1/tenants/{id}/switch",
            "GET /v1/tenants/{id}/members",
            "POST /v1/introspect"], "navy"),
        ("2 · Catalog", "控制面产品与能力目录", [
            "GET /v1/catalog/products",
            "GET /v1/catalog/products/{product_id}",
            "GET /v1/catalog/capabilities",
            "",
            "纯能力目录：不含价格金额、",
            "计费周期、stripe_price_id 或渠道 SKU"], "teal"),
        ("3 · Provisioning & Entitlements", "过渡写入 accounts → 目标 billing-service", [
            "GET /v1/tenants/{tid}/entitlements",
            "POST /v1/tenants/{tid}/entitlements:check",
            "POST /v1/internal/entitlements/grants",
            "POST /v1/internal/entitlements/revocations",
            "",
            "decision_version 严格单调递增"], "amber"),
        ("4 · Usage & Audit", "计量入账与审计追溯", [
            "POST /v1/internal/usage/events",
            "POST /v1/internal/audit/events",
            "GET /v1/tenants/{tid}/audit-events",
            "",
            "按 (tenant_id, product_id, event_id)",
            "幂等去重"], "violet"),
    ]
    w = 320
    for i, (h, sub, eps, tone) in enumerate(groups):
        x = 40 + i * (w + 13)
        fill, stroke, tcol = PAL[tone]
        f.rect(x, 120, w, 560, "#FFFFFF", stroke, 1.8, 14)
        f.parts.append(f'<path d="M{x} 134 a14 14 0 0 1 14 -14 h{w-28} a14 14 0 0 1 14 14 v52 h-{w} z" fill="{stroke}"/>')
        f.text(x + w / 2, 153, h, 16.5 if len(h) < 22 else 15, "#FFFFFF", "bold", "middle")
        f.text(x + w / 2, 176, sub, 12.5, "#FFFFFF", "normal", "middle")
        yy = 222
        for e in eps:
            if e == "":
                yy += 14
                f.parts.append(f'<path d="M{x+16} {yy-12} H{x+w-16}" stroke="{LINE}" stroke-width="1.2"/>')
                yy += 8
                continue
            mono = e.startswith(("GET", "POST"))
            f.text(x + 16, yy, e, 14 if mono else 14.5, NAVY if mono else INK, "normal", family=MONO if mono else None)
            yy += 40 if mono else 26
    # cross-cutting
    f.rect(40, 700, 1320, 76, "#EEF2F5", "#8AA0AE", 1.6, 12)
    f.text(60, 730, "跨契约横切规范", 16, NAVY, "bold")
    f.text(60, 758, "三层调用面隔离 · 统一错误信封 · 写端点强制 Idempotency-Key · 列表端点统一 cursor + limit 游标分页 · 禁止依赖渠道、协议或模型字段", 14.5, INK)
    return f.save("f06-core-api-v1-groups")

for fn in (f05, f06):
    print(fn())
