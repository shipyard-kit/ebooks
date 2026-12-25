# 2. daily-briefing-cron（automation · 每日值守巡检 & 晨报生成）多平台解决方案文案包

封面：assets/daily-briefing-cron-xhs-cover.png

## 一、封面视觉呼应诊断
封面钩子：米白纸纹底配红色点缀，「早八准时送达的 / 无人值守巡检晨报」（浅黄高亮条），副标「定时只读采集｜自动分级降噪｜零噪音一图晨报」，中部卡片大字「08:00」+「3-Bot 全自动定时只读巡检，先看摘要再开工」，流程：Cron 定时采集 → Analyzer 异常分级 → Briefing 晨报推送，底部黑条「纯只读巡检 · 不改任何生产配置」。
承接方式：用户被「早八准时送达」和底部「纯只读」吸引点进来，首句顺着开工前想先看昨夜总结的状态接话，再说晨报由 3 个只读 Bot 生成；定时时间以白皮书 09:00 为准，不沿用封面的 08:00。

## 二、小红书精修终稿

主标题：早八前的巡检晨报，谁来写？

封面说「早八准时送达的无人值守巡检晨报」——开工前最想要的，就是一份不用自己翻出来的昨夜总结。
XWorkmate 的「每日值守巡检 & 晨报生成」用 3 个 Bot 做全链路只读巡检，每天 09:00 定时触发。
纯只读巡检，不改任何生产配置，和封面底部那条黑字一个意思。

🧩 3-Bot 只读流水线

1️⃣ Collector 指标采集｜严格只读
通过 dsh-connector-owl 与 dsh-connector-otel-prom 汇总过去 24 小时核心服务的错误率、P99 延迟、新增告警，以及昨夜构建/发布流水线状态。

2️⃣ Diff-Analyst 趋势对比｜严格只读
把当日数据与前一日 SLI 基线对比，再检索 /deja 历史记录，标出异常波动、慢查询爬坡和反复出现的抖动问题，专门盯那些没触发 P1 告警、却在持续恶化的慢性退化。

3️⃣ Briefer 简报汇总｜只读代码 + 报告输出
生成《每日服务健康简报》Markdown：红黄绿健康摘要、TOP3 关注项、今日建议行动优先级，通过本地会话或 Slack 频道投递。

🔓 开源免费插件栈（MIT）
@nanmicoder/dsh-agent-teams 负责 3-Bot 编排；dsh-connector-owl、dsh-connector-otel-prom、dsh-deja、dsh-slack 均为 MIT 开源免费。未配置 Slack 时只在本地输出 Markdown。

🚦 hasHumanGate: false，为什么可以没有人工闸门？
因为绑定的工作区全部 readOnly，自动化模式为 read-only。即使发现严重异常，也只在晨报里高亮并建议触发 SRE 闭环，绝不擅自修改配置或重启服务。

📌 评论区置顶
完整的 3-Bot 拓扑、插件清单和 7 维配置见 A4 方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/download/xworkmate-scenarios-v1.2.5/daily-briefing-cron-solution.pdf
全部 9 套场景的封面与方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
你每天早上开工前，第一件事会先看什么？评论区聊聊 👇

#AI工作流 #AgentTeams #XWorkmate #自动化运维 #定时巡检 #可观测性 #SRE #开源工具 #效率工具 #DevOps

## 三、公众号 / 技术社群短图文版

早八前的巡检晨报，交给 3 个只读 Bot

定时只读采集，先看摘要再开工
每天早会前，告警列表、错误率曲线、P99 抖动、发布流水线和遗留待办散落在不同地方。XWorkmate 的 daily-briefing-cron 在每天 09:00 触发，聚合过去 24 小时的核心服务健康指标、新增告警与昨夜发布增量，输出结构化晨报。

3 个 Bot，全链路只读
Collector 严格只读采集；Diff-Analyst 严格只读，对比前一日 SLI 基线并检索 /deja 历史，找出异常波动和反复抖动；Briefer 只读代码并输出《每日服务健康简报》，包含红黄绿摘要、TOP3 关注项和行动优先级。

零密钥泄露
观测数据源的只读凭据通过 Vault KV v2 读取，Slack 通道凭据由配置注入，晨报本身只呈现指标与结论。

为什么不需要人工闸门
hasHumanGate 为 false，因为绑定工作区全部只读、自动化为 read-only 模式。发现严重异常时只高亮并建议触发 SRE 闭环，不改配置、不重启服务。插件栈为 MIT 开源。

金句卡片
「巡检机器人只负责看和说，不负责动。」

## 四、X 英文 Hook Thread（3 条串推）

1/3 🖼️ Cover: daily-briefing-cron-xhs-cover.png

A morning ops briefing ready before you start work — by 3 bots that can only read.

XWorkmate AgentTeams scenario "Daily Ops Inspection & Briefing":
scheduled read-only collection → baseline comparison → structured morning briefing.

Deliverable: daily health / alert delta / priority action briefing (Markdown).

2/3 The read-only 3-bot pipeline (cron: 09:00 daily):

1️⃣ Collector (strictly read-only): last 24h error rates, P99 latency, new alerts and overnight build/release status via dsh-connector-owl and dsh-connector-otel-prom
2️⃣ Diff-Analyst (strictly read-only): compares against the previous day's SLI baseline and searches /deja history for slow-query creep and recurring flakiness
3️⃣ Briefer (read-only code + report output): RAG summary, top-3 watch items and today's action priorities, posted to the local session or Slack

Plugins are MIT: @nanmicoder/dsh-agent-teams, dsh-connector-owl, dsh-connector-otel-prom, dsh-deja, dsh-slack.

3/3 hasHumanGate: false — because every bound workspace is read-only and the automation runs in read-only mode. Serious anomalies are highlighted with a suggestion to start the SRE loop; nothing gets reconfigured or restarted.

📄 Whitepaper: https://github.com/ai-workspace-services/knowledge/blob/main/docs/reference/xworkmate-dsh-distro/agent-teams-scenarios/automation/daily-briefing-cron.md
📦 A4 solution PDF + cover: https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
💻 XWorkmate: https://github.com/ai-workspace-lab/xworkmate-app
