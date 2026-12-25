#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from figlib import *
from figs_extra import numbered

# ---------- F09 同一用户在三个租户中 ----------
def f09():
    f = Fig(1240, 640, "同一用户在三个租户中如何使用产品", "登录确定用户身份，域名只帮助选择产品入口；服务端依据已验证的成员关系确定当前租户")
    f.box(440, 120, 360, 80, "同一位用户", ["登录确定用户身份"], tone="navy", tsize=20, bsize=14.5)
    cols = [
        ("个人", "自费订阅 XConnect", ["查看个人连接额度、续费", "和下载配置。"], ["个人购买不会授予团队网络管理权，", "团队用量不计入个人账单。"], "teal"),
        ("甲团队", "Zero 管理员", ["按网络角色发布", "Zero 策略。"], ["即使知道乙团队的任务 ID，也不能", "读取其资料或调用其工具。"], "amber"),
        ("乙团队", "工作区成员", ["用乙团队授权的模型和", "资料生成周报。"], ["退出团队后，排队任务在执行前重新", "核验委托；已发生的费用仍归原计费主体。"], "violet"),
    ]
    w = 370
    for i, (h, role, can, deny, tone) in enumerate(cols):
        x = 40 + i * (w + 25)
        fill, stroke, tcol = PAL[tone]
        cx = x + w / 2
        f.arrow([(620, 200), (620, 222), (cx, 222), (cx, 246)] if i != 0 else [(620, 200), (620, 222), (cx, 222), (cx, 246)], stroke)
        f.rect(x, 248, w, 330, "#FFFFFF", stroke, 1.8, 14)
        f.parts.append(f'<path d="M{x} 262 a14 14 0 0 1 14 -14 h{w-28} a14 14 0 0 1 14 14 v66 h-{w} z" fill="{stroke}"/>')
        f.text(cx, 286, "当前范围 · " + h, 21, "#FFFFFF", "bold", "middle")
        f.text(cx, 314, role, 14.5, "#FFFFFF", "normal", "middle")
        f.text(x + 24, 362, "可以做什么", 16, tcol, "bold")
        f.lines(x + 24, 394, can, 15.5, INK, lh=26)
        f.text(x + 24, 470, "应拒绝或隔离什么", 16, "#B5432F", "bold")
        f.lines(x + 24, 502, deny, 15.5, INK, lh=26)
    # remove duplicate horizontal connector line segments drawn thrice: redraw clean bus
    f.parts.append(f'<rect x="200" y="214" width="840" height="16" fill="{PAPER}"/>')
    f.parts.append(f'<path d="M225 222 H1015" stroke="{NAVY}" stroke-width="2.2"/>')
    f.parts.append(f'<path d="M620 200 V222" stroke="{NAVY}" stroke-width="2.2"/>')
    for i, tone in enumerate(["teal", "amber", "violet"]):
        x = 40 + i * (w + 25)
        f.arrow([(x + w / 2, 222), (x + w / 2, 246)], PAL[tone][1])
    f.text(40, 612, "客户端传入的租户 ID 只表达选择意图。租户代表资源边界，计费账户代表付款责任，两者通过订阅项关联。", 14, MUTED)
    return f.save("f09-one-user-three-tenants")

# ---------- F10 开通、变更和撤销如何收敛 ----------
def f10():
    f = Fig(1240, 800, "开通、变更和撤销如何收敛", "一次开通可能涉及支付渠道、控制面和产品服务；付款状态、期望权益和资源就绪状态分别记录")
    steps = [
        ("确认来源", ["支付通知、试用或管理员分配", "带有唯一来源标识。", "重复通知返回已有处理结果，", "迟到事件不能覆盖更新的撤销决定。"], "navy"),
        ("分配资源", ["在同一事务中保存期望状态", "和待投递事件。", "产品按租户、产品、资源和操作 ID", "幂等执行，回报已应用的版本。", "失败后从未完成步骤重试。"], "teal"),
        ("核对差异", ["对比期望版本和已应用版本。", "持续失败时保留原订单，转人工", "处理或按政策补偿，避免提示", "用户再次付款。", "取消单项产品只回收对应资源。"], "amber"),
        ("处理离线", ["既有会话仅在已验证授权的", "有效期内继续运行。", "新增授权及敏感写入无法确认时", "拒绝或暂缓；恢复后先同步撤销，", "再恢复任务。"], "coral"),
    ]
    w = 275
    for i, (t, ls, tone) in enumerate(steps):
        x = 40 + i * (w + 20)
        fill, stroke, tcol = PAL[tone]
        f.rect(x, 150, w, 330, "#FFFFFF", stroke, 1.8, 14)
        numbered(f, x + 36, 188, i + 1, tone, 18)
        f.text(x + 66, 195, t, 20, tcol, "bold")
        f.lines(x + 20, 244, ls, 14.5, INK, lh=27)
        if i < 3:
            f.arrow([(x + w + 2, 315), (x + w + 18, 315)])
    # states
    f.text(40, 530, "分别记录的三类状态", 18, NAVY, "bold")
    states = [("付款状态", "支付渠道确认的收款事实", "coral"), ("期望权益", "控制面记录的应有授权", "navy"), ("资源就绪状态", "产品服务回报的开通结果", "teal")]
    for i, (t, b, tone) in enumerate(states):
        x = 40 + i * 300
        f.box(x, 550, 280, 90, t, [b], tone=tone, tsize=18, bsize=14)
    f.box(940, 550, 260, 90, "Portal 显示", ["「已付款，正在开通」", "并提供查询入口"], tone="amber", tsize=18, bsize=14)
    f.text(40, 690, "用户付款成功但网络尚未就绪时，Portal 显示「已付款，正在开通」，并提供查询入口。", 15, INK)
    f.text(40, 722, "各产品明确最长离线期限与撤销生效目标。", 15, INK)
    return f.save("f10-provisioning-convergence")

for fn in (f09, f10):
    print(fn())
