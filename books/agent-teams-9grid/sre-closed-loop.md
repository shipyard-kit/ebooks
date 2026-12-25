# 1. sre-closed-loop（sre · 观测驱动 SRE 自动闭环）多平台解决方案文案包

封面：assets/sre-closed-loop-xhs-cover.png

## 一、封面视觉呼应诊断
封面钩子：深蓝到紫色渐变底，「4个AI机器人搞定 / SRE全自动排障闭环」（黄色高亮条），副标「秒级告警定位｜隔离Worktree修复｜人工审批上线」，中部 4-Bot 流程卡：Watcher 告警 → Investigator 根因 → Fixer 修PR → Verifier 审批，底部条「MIT 开源插件栈 · 拒绝线上误写」。
承接方式：点开封面的人最在意「AI 排障会不会误改线上」，首句直接接封面底部「拒绝线上误写」背后的焦虑，后两句给出「只读取证 → 隔离 worktree → 人工审批」三段答案，与副标一一对应。

## 二、小红书精修终稿

主标题：4个AI机器人排障，谁来兜底？

封面底部那句「拒绝线上误写」，说的就是 SRE 最怕的事：线上告警一响，既要赶紧修，又怕 AI 顺手改坏生产配置。
XWorkmate 的「观测驱动 SRE 自动闭环」把排障交给 4 个 AI 机器人，每一步都先划清权限，最后停在人工审批上线。
封面上的排障闭环，第一步靠的是只读拉回来的证据，不是猜。

🧩 4-Bot 分工：只读取证 → 隔离修复 → 人工放行

1️⃣ Inspector 观测采集｜严格只读
通过 dsh-connector-owl 和 dsh-connector-otel-prom 拉取最近 30 分钟错误率、P99 延迟与异常日志，结合 dsh-workbench-analytics 输出基线偏差报告。

2️⃣ Triage 根因归因｜严格只读
交叉关联 Inspector 的证据、SLO 运行手册、gitops 配置基线和 /deja 历史变更，定位根因文件、依赖回归与影响面，给出可验证的假设清单。

3️⃣ Fixer 最小修复｜隔离 worktree 读写
只在独立的 playbooks worktree 里打最小补丁，补齐单元测试与本地回归校验，输出完整 diff 和测试命令证据。observability 与 gitops 两个参考仓全程 readOnly。

4️⃣ Gatekeeper 人工闸门｜审批放行
汇总根因报告、测试输出、回滚步骤与风险等级，在任何主干合入或生产发布前暂停，等人确认。放行后衔接发布后 15 分钟只读回归巡检，确认错误率与 P99 回到基线。

🔓 开源免费插件栈（MIT）
@nanmicoder/dsh-agent-teams 负责 4-Bot 编排；dsh-sre-agent-loop、dsh-workbench-analytics、dsh-connector-owl、dsh-connector-otel-prom、dsh-deja、dsh-slack 均为 MIT 开源免费。配套技能 owl-diagnostics、observability-slo-and-alerting 等同样是 MIT。

🚦 hasHumanGate: true
PR 合并、生产 Playbook 执行或集群变更，必须由人在 Gatekeeper 明确放行后执行；凭据只经 Vault 注入，报告里不回显密钥。

📌 评论区置顶
想看完整的 4-Bot 拓扑、插件清单和 7 维配置？A4 方案 PDF 在这里：
https://github.com/ai-workspace-services/knowledge/releases/download/xworkmate-scenarios-v1.2.5/sre-closed-loop-solution.pdf
全部 9 套场景的封面与方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
在评论区说说你最怕 AI 在排障时动到哪一步 👇

#AI工作流 #AgentTeams #XWorkmate #SRE运维 #可观测性 #故障排查 #Prometheus #DevOps #开源工具 #自动化运维

## 三、公众号 / 技术社群短图文版

4 个 AI 机器人排障，最后一步为什么必须人来点？

先只读，再隔离，最后人工放行
线上故障响应要在监控、日志、变更、修复、回滚之间来回切换。sre-closed-loop 把这条链路拆成 4 个 Bot：Inspector 与 Triage 严格只读，先拉最近 30 分钟的错误率、P99 延迟和异常日志，再结合 SLO 手册与 /deja 历史变更定位根因；Fixer 只在隔离的 playbooks worktree 里做最小修复。

架构严谨：每个 Bot 只管一段
observability 与 gitops 参考仓全程只读，Fixer 的产物限定在隔离 worktree 内，接力深度与线程隔离都有上限。

零密钥泄露
Vault KV v2 凭据由 Host 托管注入，严禁在会话输出、根因报告或提交记录中回显密钥。

可控生产交付
hasHumanGate 为 true。Gatekeeper 汇总报告、测试输出、回滚步骤与风险等级，未获人工确认前不自动合入 PR、不推送生产 Tag。放行后再做 15 分钟只读回归巡检。整套插件栈为 MIT 开源。

金句卡片
「AI 可以先查、先修，但上线这一下，必须由人来点。」

## 四、X 英文 Hook Thread（3 条串推）

1/3 🖼️ Cover: sre-closed-loop-xhs-cover.png

4 AI bots for incident response — and none of them can touch production on their own.

XWorkmate AgentTeams scenario "Observability-Driven SRE Closed-Loop":
read-only evidence → isolated worktree fix → human approval before rollout.

Deliverables: root cause report + minimal fix PR + regression evidence.

2/3 The 4-bot DAG and its permission boundaries:

1️⃣ Inspector (strictly read-only): pulls the last 30 min of error rate, P99 latency and error logs via dsh-connector-owl and dsh-connector-otel-prom
2️⃣ Triage (strictly read-only): correlates evidence, SLO runbooks, GitOps baselines and /deja history into a testable hypothesis list
3️⃣ Fixer (isolated worktree): minimal patch + unit/regression tests in a separate playbooks worktree
4️⃣ Gatekeeper (human gate): collects report, test output, rollback steps and risk level, then waits for a human

Orchestration: @nanmicoder/dsh-agent-teams (MIT). Skills such as owl-diagnostics come from xworkspace-core-skills, the production-grade engineering standards & skills library for XWorkmate / OpenClaw / Codex and AI Workspace (MIT).

3/3 hasHumanGate: true. Merges, production playbook runs and cluster changes only happen after explicit human approval, followed by a 15-minute read-only post-deploy check.

📄 Whitepaper: https://github.com/ai-workspace-services/knowledge/blob/main/docs/reference/xworkmate-dsh-distro/agent-teams-scenarios/sre/sre-closed-loop.md
📦 A4 solution PDF + cover: https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
💻 XWorkmate: https://github.com/ai-workspace-lab/xworkmate-app
