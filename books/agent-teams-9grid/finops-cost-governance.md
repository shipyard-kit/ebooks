# 8. finops-cost-governance（finops · FinOps 多云成本归因与协作闭环）多平台解决方案文案包

封面：assets/finops-cost-governance-xhs-cover.png

## 一、封面视觉呼应诊断
封面钩子：米白纸纹底配红色点缀，「别让云账单偷跑！ / 多云FinOps成本归因闭环」（浅黄高亮条），副标「AWS CUR2+OpenCost｜闲置资源盘点｜审批下线止血」，中部大字「FinOps」+「多云 + 本地磁盘一体化盘点，先拿证据再缩容」，流程：Collector 成本盘点 → Analyst 归因异常 → Advisor 节省方案 → Gatekeeper 审批，底部黑条「只读盘点默认开启 · 删停动作强制人工确认」。
承接方式：用户点进来担心账单悄悄上涨、又怕 AI 擅自删资源，首句接住封面标题「别让云账单偷跑」，随后用「先只读盘点、删停要人确认」给出答案，对应底部黑条。

## 二、小红书精修终稿

主标题：别让云账单偷跑！4个Bot先盘点

「别让云账单偷跑！」封面上这句话，月底看账单的人都有共鸣。
难点往往不是拉一张总账单，而是把金额拆到具体的命名空间、工作负载和废弃快照上。
XWorkmate 的「FinOps 多云成本归因与协作闭环」用 4 个 Bot 先只读盘点、拿证据，删停动作强制人工确认。

🧩 4-Bot 成本闭环

1️⃣ @finops-guance 观测云账单/告警｜云端严格只读
7×24 监听观测云预算/账单超限告警，通过 obsyAgentTeams MCP 与 Owl 做云端只读排查；本地工作站离线时兜底提供云侧分析，并标注本地执行缺口。

2️⃣ @finops-agy OpenCost / Athena / 对账｜只读采数 + 账单对账
调用 OpenCost MCP 与本地 vault、aws（Athena CUR 2.0）、kubectl、owl 命令，核对 K8s 成本、CUR 2.0 账单与实机快照状态。

3️⃣ @finops-gpt 多云成本归因与决策｜只读分析 + 决策建议
结合成本分摊规范与 /deja 历史优化记录，完成多云成本分摊归因、闲置资源识别与节省 ROI 排序。

4️⃣ @finops-grok-build IaC / Lifecycle 草案｜隔离 worktree 草案 + 人工闸门
在 iac_modules 隔离 worktree 与 gitops 中生成 Terraform / Lifecycle 回收与缩容草案，停在人工审批闸门，等人确认后再改配置或合入 PR。

🔓 开源免费插件栈（MIT）
@nanmicoder/dsh-agent-teams、dsh-connectors、dsh-subagent-antigravity、dsh-connector-owl 为核心必选；dsh-subagent-claude-code、dsh-connector-otel-prom、dsh-slack 为推荐或可选，均为 MIT。

🚦 hasHumanGate: true
删除快照、缩容实例、修改 S3/EBS Lifecycle 或合入 IaC PR，都必须由人在 XWorkmate 确认放行。CLI 采集保持只读，凭据零明文回显。

📌 评论区置顶
完整成本闭环、插件与技能清单见 A4 方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/download/xworkmate-scenarios-v1.2.5/finops-cost-governance-solution.pdf
全部 9 套场景的封面与方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
你的云账单里，最难查清的是哪一类资源？评论区聊聊 👇

#AI工作流 #AgentTeams #XWorkmate #FinOps #多云成本 #OpenCost #云原生 #AWS #开源工具 #成本优化

## 三、公众号 / 技术社群短图文版

别让云账单偷跑：4 个 Bot 先盘点，再谈下线

成本治理难在归因
多云与混合集群里，K8s 成本在 OpenCost，云账单明细在 AWS CUR 2.0 / Athena，预算告警在观测云。finops-cost-governance 围绕 MCP 数据面、本地 CLI 工具面与 ACP 多智能体协同，把成本拆到具体资源。

4 个 Bot，只读先行
@finops-guance 云端严格只读；@finops-agy 只读采数并做账单对账；@finops-gpt 只读分析并给出 ROI 排序；@finops-grok-build 只在隔离 worktree 中生成 IaC / Lifecycle 草案。

零密钥泄露
所有 CLI 采集命令保持只读与零凭据回显，凭据经 Vault 或 AWS OIDC 注入，不在日志、报告或会话中打印明文。

可控生产交付
hasHumanGate 为 true。删除快照、缩容、修改 Lifecycle 或合入 IaC PR，都要人工确认。本地离线时云端仍保留只读分析并标注缺口。插件栈为 MIT 开源。

金句卡片
「先拿证据再缩容，删停动作必须人来确认。」

## 四、X 英文 Hook Thread（3 条串推）

1/3 🖼️ Cover: finops-cost-governance-xhs-cover.png

Don't let your cloud bill creep up unnoticed. 4 bots attribute multi-cloud cost — read-only by default, with every delete or scale-down confirmed by a human.

XWorkmate AgentTeams scenario "FinOps Multi-Cloud Cost Attribution & Agent Loop".

2/3 Four bots, evidence before action:

1️⃣ @finops-guance (cloud, strictly read-only): watches budget/billing alerts; keeps read-only cloud analysis when the local workstation is offline and flags the gap
2️⃣ @finops-agy (read-only collection + reconciliation): OpenCost MCP plus local vault / aws (Athena CUR 2.0) / kubectl / owl to reconcile K8s cost, CUR 2.0 bills and snapshots
3️⃣ @finops-gpt (read-only analysis): cost attribution, idle resource detection, savings ROI ranking
4️⃣ @finops-grok-build (isolated worktree drafts): Terraform / Lifecycle drafts, then stops at the human gate

Built on MCP data sources, local CLI tools and ACP multi-agent calls. Plugins are MIT, incl. @nanmicoder/dsh-agent-teams, dsh-connectors, dsh-subagent-antigravity, dsh-connector-owl.

3/3 hasHumanGate: true. Deleting snapshots, scaling down, changing S3/EBS lifecycle rules or merging IaC PRs requires human confirmation. Collection stays read-only with no plaintext credentials.

📄 Whitepaper: https://github.com/ai-workspace-services/knowledge/blob/main/docs/reference/xworkmate-dsh-distro/agent-teams-scenarios/finops/finops-cost-governance.md
📦 A4 solution PDF + cover: https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
💻 XWorkmate: https://github.com/ai-workspace-lab/xworkmate-app
