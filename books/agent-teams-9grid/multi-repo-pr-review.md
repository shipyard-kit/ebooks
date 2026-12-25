# 3. multi-repo-pr-review（engineering · 多仓 PR 联合评审 & 安全门禁）多平台解决方案文案包

封面：assets/multi-repo-pr-review-xhs-cover.png

## 一、封面视觉呼应诊断
封面钩子：黑底带墨绿渐变、荧光绿点缀，「跨仓改接口再不怕漏 / 4-Bot联合安全门禁」（荧光绿高亮条），副标「契约一致性检查｜安全与密钥扫描｜人工终审合入」，中部大字「4-Gate」+「前端 / 后端 / GitOps 多仓联动一次性审清」，流程：Diff 契约校验 → Security 安全扫描 → Test 测试补充 → Gatekeeper 审批，底部荧光绿条「隔离 Worktree · 零破坏性自动合入」。
承接方式：点进来的人担心跨仓改接口漏审、AI 自动合入，首句直接接住「跨仓改接口」这个场景，随后说明三路只读评审加人工终审；合并由人放行，对应副标「人工终审合入」。

## 二、小红书精修终稿

主标题：跨仓改接口，4个Bot怎么审？

封面第一句「跨仓改接口再不怕漏」，戳中的是多仓协作里最常见的坑：单仓看着没问题，一联调接口就对不上。
XWorkmate 的「多仓 PR 联合评审 & 安全门禁」让 4 个 Bot 一起审：契约、安全、测试三路并行，最后由人终审合入。
评审全程只读，合并这一步不交给 AI。

🧩 4-Bot 分工：三路并行评审 → 人工放行

1️⃣ Diff-Reviewer 架构评审｜严格只读
核查主仓及关联参考仓变更的模块边界、RPC/API 契约兼容性、向后兼容情况，以及死代码或重复逻辑。

2️⃣ Sec-Auditor 安全审计｜严格只读
审计密钥/Token 注入边界、静态配置默认值、认证鉴权链路、最小权限原则与潜在越权风险。

3️⃣ Test-Verifier 测试回归｜只读代码 + 运行测试
执行 typecheck / lint 静态分析和关键单元测试、集成验证，记录真实命令输出并标出覆盖率缺口。

4️⃣ Release-Gate 人工放行｜人工审批闸门
汇总前三路结果，按 P0（阻塞合入）/ P1（建议修复）/ P2（优化项）输出安全基线检查单与可合并结论。没有人工明确签字，严禁执行 Merge。

🔒 权限边界
绑定的 xworkmate-app、xworkmate-bridge、dsh-connectors 三个工作区全部 readOnly，3 个前置审核 Bot 不得私自修改源码或向远端推送提交。

🔓 开源免费插件栈（MIT）
@nanmicoder/dsh-agent-teams 负责 4-Bot 编排与并行协作面板；dsh-connectors、dsh-deja 为推荐插件。技能 project-development-standard、ai-agent-collaboration-standard 为必选，均为 MIT。

🚦 hasHumanGate: true
存在未关闭的 P0 阻塞项、测试失败或未验证变更时，Release-Gate 必须输出「不予合并」。

📌 评论区置顶
完整评审拓扑、插件与技能清单见 A4 方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/download/xworkmate-scenarios-v1.2.5/multi-repo-pr-review-solution.pdf
全部 9 套场景的封面与方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
你遇到过单仓全绿、联调才发现问题的情况吗？评论区说说 👇

#AI工作流 #AgentTeams #XWorkmate #代码评审 #多仓库协同 #DevSecOps #软件工程 #开源工具 #独立开发 #程序员日常

## 三、公众号 / 技术社群短图文版

跨仓改接口，4 个 Bot 怎么审才不漏？

契约、安全、测试，三路并行
前端、网关、连接器分散在不同仓库时，单仓检查很难发现跨仓接口契约漂移。XWorkmate 的 multi-repo-pr-review 由 Diff-Reviewer、Sec-Auditor、Test-Verifier 三路并行只读评审，再交给 Release-Gate 汇总。

架构严谨：评审不改代码
三个绑定工作区全部 readOnly，前置审核 Bot 不得私自修改源码或推送提交。Test-Verifier 运行静态分析与关键测试，记录真实命令输出。

零密钥泄露
Sec-Auditor 专门审计密钥与 Token 的注入边界、配置默认值和越权风险，把凭据处理当作评审项而不是事后补救。

可控交付：人工终审合入
hasHumanGate 为 true。Release-Gate 按 P0 / P1 / P2 分级输出检查单，未获人工签字前严禁合并；有未关闭的 P0 时必须输出「不予合并」。插件与技能均为 MIT 开源。

金句卡片
「AI 审全量，人来签最后一笔。」

## 四、X 英文 Hook Thread（3 条串推）

1/3 🖼️ Cover: multi-repo-pr-review-xhs-cover.png

Changing an API across repos? Let 4 bots review it — and let a human press merge.

XWorkmate AgentTeams scenario "Multi-Repo PR Review & Security Gate":
contract review + secret/permission audit + test verification → human approval before merge.

2/3 Three read-only reviewers in parallel, one gate:

1️⃣ Diff-Reviewer (strictly read-only): module boundaries, RPC/API contract compatibility, dead or duplicate code across the main repo and reference repos
2️⃣ Sec-Auditor (strictly read-only): secret/token injection boundaries, config defaults, auth flows, least privilege
3️⃣ Test-Verifier (read-only code + runs tests): typecheck, lint, unit and integration suites, with real command output and coverage gaps
4️⃣ Release-Gate (human gate): P0 / P1 / P2 checklist and a merge verdict

All three bound workspaces are readOnly. Plugins: @nanmicoder/dsh-agent-teams, dsh-connectors, dsh-deja (MIT).

3/3 hasHumanGate: true. With any open P0 blocker, failing test or unverified change, Release-Gate must output "Block Merge". No merge without explicit human sign-off.

📄 Whitepaper: https://github.com/ai-workspace-services/knowledge/blob/main/docs/reference/xworkmate-dsh-distro/agent-teams-scenarios/engineering/multi-repo-pr-review.md
📦 A4 solution PDF + cover: https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
💻 XWorkmate: https://github.com/ai-workspace-lab/xworkmate-app
