# 6. ecosystem-competitor-research（research · 竞品与开源生态深度调研）多平台解决方案文案包

封面：assets/ecosystem-competitor-research-xhs-cover.png

## 一、封面视觉呼应诊断
封面钩子：黑底带墨绿渐变、荧光绿点缀，「拒绝拍脑袋选型！ / 开源生态与竞品深调研」（荧光绿高亮条），副标「源码协议核查｜能力矩阵对比｜带引用ADR报告」，中部大字「3-Bot」+「开源许可证 + 架构边界 + TCO 一次性摸清」，流程：Crawler 源码采样 → Comparer 矩阵对比 → Synthesizer 输出ADR，底部荧光绿条「100% 开源免费工具链 · 零幻觉出处引用」。
承接方式：用户点进来是认同「拒绝拍脑袋选型」，想看调研怎样做到有出处，首句接住「拍脑袋选型」这个痛点，再引出产品体验与技术插件双路并行的 3-Bot 调研。

## 二、小红书精修终稿

主标题：拒绝拍脑袋选型：3个Bot怎么调研

「拒绝拍脑袋选型！」封面上这句话，说的是只看官网截图就下结论的调研方式。
抄到了界面，却落不了架构，是因为没看底层的扩展机制和开源协议。
XWorkmate 的「竞品与开源生态深度调研」用 3 个 Bot 并行调研，一次产出对标矩阵和落地路线图。

🧩 3-Bot 分工：双路并行采编 → 矩阵综合

1️⃣ Scout-Product 产品体验｜外部只读采集
调研目标竞品的首屏引导流程、场景模板广场、移动端/远程协同体验及真实用户高频吐槽点，提取交互范式与转化漏斗特征。

2️⃣ Scout-Tech 技术与插件｜外部只读采集
拆解竞品与开源项目的插件开放性：Skills 规范、MCP 接入方式、插件市场安装机制、JSON 声明式扩展与开源许可证。

3️⃣ Synthesizer 矩阵综合｜只读代码 + 写入 docs
对照当前参考仓 xworkmate-app 的既有插槽与能力边界，综合双路结果，输出《多维对标矩阵 + 架构优缺点拆解 + 最小插件化改造路线图》。

🔒 权限边界
参考代码仓 xworkmate-app 严格锁定 readOnly，只在 docs 文档目录输出分析报告与路线图草案，不修改任何业务源码或生产配置。

🔓 开源免费插件栈（MIT）
@nanmicoder/dsh-agent-teams 负责 3-Bot 编排；dsh-browser-use-bundle 封装 Playwright MCP 与 Chrome DevTools MCP，用于抓取文档和页面；dsh-deja 检索过往调研结论与选型记录。三者均为 MIT。

🚦 hasHumanGate: false，为什么可以没有人工闸门？
因为全程是外部只读采编加文档产出，不涉及生产变更。

📌 评论区置顶
完整调研拓扑、插件与技能清单见 A4 方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/download/xworkmate-scenarios-v1.2.5/ecosystem-competitor-research-solution.pdf
全部 9 套场景的封面与方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
你做技术选型时，最看重许可证还是架构边界？评论区聊聊 👇

#AI工作流 #AgentTeams #XWorkmate #竞品分析 #开源生态 #技术选型 #产品架构 #Playwright #独立开发 #技术调研

## 三、公众号 / 技术社群短图文版

拒绝拍脑袋选型：3 个 Bot 做开源生态与竞品调研

体验和架构，一起看
只看官网宣传和功能截图，容易忽略 Skill 加载方式、MCP 托管模式和权限沙盒，结果「抄到界面却落不了架构」。XWorkmate 的 ecosystem-competitor-research 让产品体验与技术插件两路并行采编。

3 个 Bot 的分工
Scout-Product 与 Scout-Tech 都是外部只读采集；Synthesizer 只读参考代码，结合既有插槽与架构 ADR，把结果写入 docs，产出多维对标矩阵、架构优缺点拆解和分阶段路线图。

架构严谨：参考仓只读
xworkmate-app 严格锁定 readOnly，调研不会改动业务源码或生产配置。

为什么不需要人工闸门
hasHumanGate 为 false，因为是外部只读采编加文档产出，不涉及生产变更。插件栈为 MIT 开源，浏览器采编由 dsh-browser-use-bundle 承担。

金句卡片
「选型要有出处，路线图要对得上自己的架构。」

## 四、X 英文 Hook Thread（3 条串推）

1/3 🖼️ Cover: ecosystem-competitor-research-xhs-cover.png

Stop picking your stack on gut feeling. 3 bots research competitors and open-source ecosystems — UX and architecture in parallel.

XWorkmate AgentTeams scenario "Competitor & Ecosystem Deep Research".
Deliverables: comparison matrix + architecture breakdown + phased adoption roadmap.

2/3 Two parallel read-only scouts, one synthesizer:

1️⃣ Scout-Product (external read-only): onboarding flows, template galleries, mobile/remote collaboration, recurring user complaints
2️⃣ Scout-Tech (external read-only): Skills specs, MCP integration, plugin marketplace installs, declarative JSON extensions, open-source licenses
3️⃣ Synthesizer (read-only code + writes to docs): maps findings onto the existing slots of the reference repo and drafts the roadmap

The reference repo xworkmate-app stays readOnly.
Plugins (MIT): @nanmicoder/dsh-agent-teams, dsh-browser-use-bundle (Playwright MCP + Chrome DevTools MCP), dsh-deja.

3/3 hasHumanGate: false — external read-only research plus documentation output, with no production changes involved.

📄 Whitepaper: https://github.com/ai-workspace-services/knowledge/blob/main/docs/reference/xworkmate-dsh-distro/agent-teams-scenarios/research/ecosystem-competitor-research.md
📦 A4 solution PDF + cover: https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
💻 XWorkmate: https://github.com/ai-workspace-lab/xworkmate-app
