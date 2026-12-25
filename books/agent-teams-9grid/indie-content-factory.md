# 4. indie-content-factory（content · 技术内容多端创作工厂）多平台解决方案文案包

封面：assets/indie-content-factory-xhs-cover.png

## 一、封面视觉呼应诊断
封面钩子：深蓝到紫色渐变底，「1次技术复盘拆出 / 公众号+XHS+X多端稿」（黄色高亮条），副标「真实素材溯源｜四端风格自适应｜人工终审外发」，中部大字「1→4」+「拒绝 AI 空洞废话，每句都有仓库/代码实证」，流程：Scout 选题检索 → Writer 深度长文 → Adaptor 多端改写 → Editor 人工终审，底部渐变条「自带 /deja 记忆 · 零幻觉外发门禁」。
承接方式：用户点进来想知道一次复盘怎么拆成多端稿、又不让 AI 瞎编，首句接住封面的「1次技术复盘拆出」，随后点出「每句都有实证」靠的是先采编事实、最后人工终审。

## 二、小红书精修终稿

主标题：1次技术复盘，拆出多端稿靠谱吗？

封面写着「1次技术复盘拆出 公众号+XHS+X多端稿」，旁边还有一句「拒绝 AI 空洞废话，每句都有仓库/代码实证」。
XWorkmate 的「技术内容多端创作工厂」就是按这个思路来的：先从真实工程记录里采编事实，再并行写稿，最后人工终审。
写得快不难，难的是每一句都能回去核对。

🧩 4-Bot 分工：采编 → 并行创作 → 终审

1️⃣ Evidence-Miner 事实采编｜严格只读
从 xworkmate-app 等工程源仓记录、/deja 历史决策上下文、dsh-workbench-analytics 实验统计及本地截图中，提取可核验的事实清单，严禁虚构任何指标或日志。

2️⃣ Tech-Writer 深度长文｜写入 docs 草稿区
基于事实基线，撰写约 1500 字深度长文，覆盖问题背景、架构取舍、真实验证数据与可复现步骤。

3️⃣ Social-Editor 社媒改写｜并行写入 docs 草稿区
把同一组真实证据并发拆成 3 篇适合小红书/社交平台的图文短文案，每篇附一句可直接复制执行的 Prompt，并规划封面视觉。

4️⃣ Fact-Checker 终审校对｜人工审稿闸门前置
逐条交叉核对文件名、命令、Benchmark 数值、脱敏边界与链接完整性；发现无证据支撑的断言立即退回修订，人工确认后才交付成稿。

🔓 开源免费插件栈（MIT）
@nanmicoder/dsh-agent-teams 负责 4-Bot 编排；dsh-deja 与 dsh-workbench-analytics 为推荐插件，均为 MIT。工程源仓 xworkmate-app 始终 readOnly。

🚦 hasHumanGate: true
终审完成路径核验、剔除本机绝对路径、密钥、内网凭证等敏感信息，并经人工确认前，不会自动对外发布。

📌 评论区置顶
完整创作流程、插件与技能清单见 A4 方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/download/xworkmate-scenarios-v1.2.5/indie-content-factory-solution.pdf
全部 9 套场景的封面与方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
你用 AI 写技术稿时，最怕它在哪里编？评论区聊聊 👇

#AI工作流 #AgentTeams #XWorkmate #独立开发者 #技术写作 #内容创作 #多智能体协作 #开源工具 #公众号运营 #效率工具

## 三、公众号 / 技术社群短图文版

1 次技术复盘，拆出多端稿，怎么保证不编？

事实先于文采
技术复盘的素材散落在终端日志、PR 讨论和个人会话里，直接让大模型写稿，容易出现虚构指标或与代码不符的路径。XWorkmate 的 indie-content-factory 先采编事实，再并行创作，最后终审。

4 个 Bot，各守一段
Evidence-Miner 严格只读，从工程源仓、/deja 历史决策与工作台统计中提取可核验的事实清单。Tech-Writer 写约 1500 字深度长文；Social-Editor 并行拆出 3 篇社媒短文案和可复制的 Prompt。两者都只写入 docs 草稿区。

零密钥泄露
Fact-Checker 会核对脱敏边界，剔除本机绝对路径、密钥和内网凭证，工程源仓始终只读。

可控交付：人工终审外发
hasHumanGate 为 true。未经路径核验、敏感信息剔除和人工终审确认，严禁自动对外发布。核心插件为 MIT 开源。

金句卡片
「先把事实钉死，再谈文采。」

## 四、X 英文 Hook Thread（3 条串推）

1/3 🖼️ Cover: indie-content-factory-xhs-cover.png

One technical postmortem → a long-form article, social cards and copy-paste prompts.
Every sentence traceable to repo or code evidence.

XWorkmate AgentTeams scenario "Multi-Channel Tech Content Factory".

2/3 Facts first, writing second:

1️⃣ Evidence-Miner (strictly read-only): extracts a verifiable fact list from engineering repos, /deja decision history, workbench analytics and local screenshots — no invented metrics or logs
2️⃣ Tech-Writer (writes to the docs draft area): ~1500-word deep-dive article
3️⃣ Social-Editor (parallel, docs draft area): 3 social card posts, each with a copy-paste prompt
4️⃣ Fact-Checker (human review gate): cross-checks filenames, commands, benchmark numbers, redaction boundaries and links

Plugins: @nanmicoder/dsh-agent-teams, dsh-deja, dsh-workbench-analytics (MIT). The source engineering repo stays readOnly.

3/3 hasHumanGate: true. Nothing is published automatically before path checks, removal of local paths/secrets/internal credentials, and human sign-off.

📄 Whitepaper: https://github.com/ai-workspace-services/knowledge/blob/main/docs/reference/xworkmate-dsh-distro/agent-teams-scenarios/content/indie-content-factory.md
📦 A4 solution PDF + cover: https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
💻 XWorkmate: https://github.com/ai-workspace-lab/xworkmate-app
