# 7. multi-platform-release-loop（engineering · 五端协同构建 & 合规发版闭环）多平台解决方案文案包

封面：assets/multi-platform-release-loop-xhs-cover.png

## 一、封面视觉呼应诊断
封面钩子：深蓝到紫色渐变底，「5端打包+3大商店 / 合规发版全自动闭环」（黄色高亮条），副标「macOS/Win/Linux/iOS/Android｜隐私合规预检｜人工按开关」，中部大字「5端」+「本地 Mac + 远程构建联动，彻底告别漏签/拒审」，流程：Preflight 版本预检 → Builder 五端构建 → QA-Compliance 合规 → Publisher 审批，底部渐变条「Apple / Google Play / MS Store 合规门禁」。
承接方式：用户点进来关心五端发版漏签、被商店拒审，以及最后谁来按开关，首句直接复述封面标题「5端打包+3大商店」，再用「人工按开关」引出人工审批闸门。

## 二、小红书精修终稿

主标题：5端打包+3大商店，谁来按开关？

「5端打包+3大商店」，封面上这几个字，基本就是跨端发版的全部焦虑：版本号对不上、签名漏掉、商店合规没审到。
XWorkmate 的「五端协同构建 & 合规发版闭环」用 4 个 Bot 串起预检、构建、合规核验和分发，最后停下来等人按开关。
封面副标写的「人工按开关」，就是这条流水线的最后一道门。

🧩 4-Bot 发版闭环

1️⃣ Preflight 版本与环境预检｜严格只读
核对 pubspec.yaml 版本号与 Build ID 在 macOS、iOS、Android、Windows、Linux 五端原生配置的一致性，检查 Fastforge / Flutter / Signing 工具链，阻断重复 Tag 冲突。

2️⃣ Builder 五端构建与测试｜隔离 worktree + 混合节点
并行调度本地 Mac（macOS dmg/pkg/zip 与 iOS ipa）、远程 Linux（appimage/deb/rpm 与 Android apk/aab）、远程 Windows（exe/msix/zip），跑通 flutter analyze、flutter test、go test，并记录 64 位 SHA256 摘要。

3️⃣ QA-Compliance 合规与摘要核验｜严格只读
审查 Apple App Store、Google Play Data Safety 与 Windows MSIX 身份清单，核验全量产物的 SHA256 台账。

4️⃣ Publisher 人工闸门与分发｜人工审批前置
停在 awaiting_human_approval 等人放行；获批后才提交 distribution 目录 PR，抽检公开下载链接并核对 SHA256，生成脱敏发版报告。

🔓 开源免费插件栈（MIT）
@nanmicoder/dsh-agent-teams 负责 4-Bot 编排；配套插件 dsh-release-agent-loop，推荐 dsh-subagent-acp、dsh-connectors，可选 dsh-slack，均为 MIT。技能 app-store-release-playbook 为必选（MIT）。

🚦 hasHumanGate: true
未经人工显式放行，严禁创建正式 Release、合入 distribution 目录 PR 或推送商店提审；对已发布版本的覆盖尝试会在预检阶段被拒绝。

📌 评论区置顶
完整发版流程、插件与技能清单见 A4 方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/download/xworkmate-scenarios-v1.2.5/multi-platform-release-loop-solution.pdf
全部 9 套场景的封面与方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
你发版时最怕漏掉哪一步？评论区说说 👇

#AI工作流 #AgentTeams #XWorkmate #跨端开发 #Flutter #应用上架 #独立开发 #DevOps #开源工具 #软件工程

## 三、公众号 / 技术社群短图文版

5 端打包 + 3 大商店，最后的开关谁来按？

发版的摩擦，不只是打包
五端应用发版常见四类问题：版本号与签名状态割裂、混合构建节点调度复杂、三端商店合规门槛高、产物摘要与分发目录对账易出错。XWorkmate 的 multi-platform-release-loop 把它们固化为 4-Bot 闭环。

架构严谨：先预检，再构建，再合规
Preflight 严格只读，核对五端版本一致性并阻断重复 Tag；Builder 在隔离 worktree 中调度本地 Mac 与远程 Linux、Windows 节点；QA-Compliance 严格只读，审查三端商店合规并核验 64 位 SHA256 台账。

零密钥泄露
获批后生成的是脱敏发版报告，签名密钥与访问凭据不随报告外露。

可控交付：人工按开关
hasHumanGate 为 true。Publisher 停在 awaiting_human_approval，获批后才提交 distribution 目录 PR 并抽检公开链接。插件与技能为 MIT 开源。

金句卡片
「构建可以自动，发布必须有人按下开关。」

## 四、X 英文 Hook Thread（3 条串推）

1/3 🖼️ Cover: multi-platform-release-loop-xhs-cover.png

5 platform builds + 3 app stores, one release loop — with a human flipping the final switch.

XWorkmate AgentTeams scenario "5-Platform Build, Test & Release Loop" (macOS, iOS, Android, Windows, Linux).
Deliverables: 5-platform artifacts + SHA256 ledger + store compliance report + Distribution PR.

2/3 The 4-bot release DAG:

1️⃣ Preflight (strictly read-only): checks pubspec.yaml version/build parity across all five native configs, verifies Fastforge/Flutter/signing toolchains, blocks duplicate tags
2️⃣ Builder (isolated worktree + hybrid nodes): local Mac (dmg/pkg/zip, iOS ipa), remote Linux (appimage/deb/rpm, Android apk/aab), remote Windows (exe/msix/zip); runs flutter analyze, flutter test, go test and records SHA256 digests
3️⃣ QA-Compliance (strictly read-only): Apple App Store, Google Play Data Safety and Windows MSIX checks, plus the SHA256 ledger
4️⃣ Publisher (human gate): waits at awaiting_human_approval

Plugins (MIT): @nanmicoder/dsh-agent-teams, dsh-release-agent-loop, dsh-subagent-acp, dsh-connectors. Skill app-store-release-playbook (MIT).

3/3 hasHumanGate: true. Without explicit approval, no formal Release is created, no Distribution PR is merged, and nothing is submitted to a store.

📄 Whitepaper: https://github.com/ai-workspace-services/knowledge/blob/main/docs/reference/xworkmate-dsh-distro/agent-teams-scenarios/engineering/multi-platform-release-loop.md
📦 A4 solution PDF + cover: https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
💻 XWorkmate: https://github.com/ai-workspace-lab/xworkmate-app
