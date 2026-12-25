#!/usr/bin/env python3
"""Figure 17: Vibe Coding quality gates and architecture constraint workflow."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from figlib import *

def card(f, x, y, w, h, num, head, sub, lines, tone):
    fill, stroke, tcol = PAL[tone]
    f.rect(x, y, w, h, "#FFFFFF", stroke, 1.8, 14)
    f.parts.append(f'<path d="M{x} {y+14} a14 14 0 0 1 14 -14 h{w-28} a14 14 0 0 1 14 14 v62 h-{w} z" fill="{stroke}"/>')
    f.parts.append(f'<circle cx="{x+27}" cy="{y+31}" r="15" fill="#FFFFFF"/>')
    f.text(x + 27, y + 37, num, 17, stroke, "bold", "middle")
    f.text(x + 50, y + 33, head, 17.5, "#FFFFFF", "bold", "start")
    f.text(x + 18, y + 61, sub, 13.5, "#FFFFFF", "normal", "start")
    yy = y + 76 + 30
    for ln in lines:
        f.parts.append(f'<circle cx="{x+20}" cy="{yy-5}" r="3.6" fill="{stroke}"/>')
        f.text(x + 32, yy, ln, 14.5, INK)
        yy += 30

def f15():
    W, H = 1560, 1000
    f = Fig(W, H, "Vibe Coding 工程质量门禁与架构约束工作流",
            "Vibe Coding 不是「意念编程」，一切都要用工程质量约束")
    stages = [
        ("1", "AI 编码 / PR 提交", "Vibe Coding 产出变更", [
            "AI 助手生成代码、迁移与配置",
            "提交 Pull Request",
            "变更限定在插件目录与测试",
            "不得绕过 Core API v1 契约",
            "不得让内核反向依赖产品包"], "navy"),
        ("2", "PR 工程质量门禁", "Layer 1 · 硬红灯", [
            "tsc / go vet / go test -race",
            "gitleaks 密钥泄露检查",
            "actionlint / kubeconform",
            "yamllint / ansible-lint / tofu",
            "ls-lint 目录与命名契约",
            "3–5 分钟，禁用假绿写法"], "teal"),
        ("3", "架构边界与代码质量", "Layer 2 · 增量棘轮", [
            "dependency-cruiser 跨层与循环",
            "golangci-lint depguard 包边界",
            "Opengrep diff 模式查遗留模式",
            "Squawk 拦截新增高危 DDL",
            "tflint / Checkov / Trivy / Conftest",
            "只拦新增，存量只降不升"], "violet"),
        ("4", "周度巡检", "weekly-static-audit.yml", [
            "每周一 04:30 UTC 定时运行",
            "调用 reusable-static-audit.yml",
            "只读分析，不修改仓库",
            "jscpd 重复块 · Opengrep 存量",
            "Knip / deadcode 等按栈开启",
            "六段式周报，永不阻断 PR"], "amber"),
        ("5", "PG DBA 审计与闭环修复", "只读诊断 · 人工闸门", [
            "只读角色 + 只读副本巡检",
            "慢 SQL、锁等待、零扫描索引",
            "cleanup-fixer / migration-fixer",
            "在隔离 worktree 提交修复 PR",
            "governance-gatekeeper 人工签字",
            "删代码、升门禁、删索引须批准"], "coral"),
    ]
    n = len(stages)
    gap = 34
    x0 = 36
    w = (W - 2 * x0 - (n - 1) * gap) / n
    y, h = 124, 330
    for i, (num, head, sub, lines, tone) in enumerate(stages):
        x = x0 + i * (w + gap)
        card(f, x, y, w, h, num, head, sub, lines, tone)
        if i < n - 1:
            f.arrow([(x + w + 4, y + h / 2), (x + w + gap - 4, y + h / 2)], NAVY)

    # shared base band
    by = 500
    f.rect(36, by, W - 72, 150, "#FFFFFF", TEAL, 1.8, 14)
    f.text(58, by + 36, "共享只读底座：reusable-static-audit.yml（workflow_call）", 19, TEAL_D, "bold")
    base = [
        ("只读分析", ["不运行 --fix / --write", "不修改、提交或推送仓库"]),
        ("按栈开关", ["ts-nextjs / go / gitops-yaml", "db-readonly / multi"]),
        ("供应链校验", ["CLI 固定版本 + SHA-256", "外部 Action 固定 commit SHA"]),
        ("执行完整性", ["ok / skipped / failed", "失败不记为「0 问题」"]),
        ("数据库只读", ["只读角色，拒绝写入与 DDL", "只读事务 + 语句超时"]),
        ("周报与基线", ["读取上周基线对比趋势", "制品保留 90 天"]),
    ]
    bw = (W - 72 - 44 - 5 * 14) / 6
    for i, (t, ls) in enumerate(base):
        bx = 58 + i * (bw + 14)
        f.rect(bx, by + 52, bw, 82, PAL["teal"][0], PAL["teal"][1], 1.2, 10)
        f.text(bx + bw / 2, by + 78, t, 15.5, TEAL_D, "bold", "middle")
        f.text(bx + bw / 2, by + 102, ls[0], 13, INK, "normal", "middle")
        f.text(bx + bw / 2, by + 122, ls[1], 13, INK, "normal", "middle")

    # connectors from base to stages 4 (weekly calls it) and report
    x4 = x0 + 3 * (w + gap) + w / 2
    f.arrow([(x4, by), (x4, y + h + 4)], TEAL, dash="7 5")
    f.label(x4 + 8, by - 14, "周度调用", 13.5, TEAL_D, "start")

    # agent teams loop
    ay = 690
    f.rect(36, ay, W - 72, 200, "#FFFFFF", NAVY, 1.8, 14)
    f.text(58, ay + 36, "Agent Teams 工程治理闭环：先审、后改、再签字", 19, NAVY, "bold")
    bots = [
        ("quality-auditor", "只读：死代码、重复块、90 天热点", "teal"),
        ("arch-guard", "只读：跨层违规、高危 DDL、GitOps", "violet"),
        ("cleanup-fixer", "隔离 worktree：规则配置与低风险清理 PR", "amber"),
        ("governance-gatekeeper", "人工审批：周报、清理 PR、门禁升级", "coral"),
    ]
    aw = (W - 72 - 44 - 3 * 46) / 4
    for i, (t, s, tone) in enumerate(bots):
        bx = 58 + i * (aw + 46)
        fill, stroke, tcol = PAL[tone]
        f.rect(bx, ay + 56, aw, 76, fill, stroke, 1.5, 10)
        f.text(bx + aw / 2, ay + 86, t, 16, tcol, "bold", "middle", family=MONO)
        f.text(bx + aw / 2, ay + 112, s, 13, INK, "normal", "middle")
        if i < 3:
            f.arrow([(bx + aw + 6, ay + 94), (bx + aw + 40, ay + 94)], NAVY)
    f.text(58, ay + 166, "PG DBA 闭环同构：pg-health-auditor + query-lock-profiler（只读）→ migration-fixer（隔离 worktree）→ dba-gatekeeper（人工审批）", 14.5, INK)
    # feedback arrow
    f.arrow([(W - 36 - 60, ay), (W - 36 - 60, y + h + 4)], CORAL, dash="7 5")
    f.label(W - 36 - 70, ay - 14, "批准后的修复 PR 重新进入 PR 门禁", 13.5, "#B5432F", "end")

    f.text(36, 950, "Layer 1 / Layer 2 为 PR 阻断门禁；reusable-static-audit.yml 与 weekly-static-audit.yml 为只读报告型审计，永不阻断研发 PR。", 14.5, MUTED)
    f.text(36, 978, "来源：shipyard-kit/knowledge 场景文档 static-analysis-arch-governance、pg-dba-audit-optimization；shipyard-kit/.github 复用工作流。", 14.5, MUTED)
    return f.save("f15-static-analysis-governance-workflow")

if __name__ == "__main__":
    print(f15())
