# ebooks

[![License: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![Code: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE-code)
[![Addendum: NO CLAUDE (MITNC-1.0)](https://img.shields.io/badge/Addendum-NO%20CLAUDE%20(MITNC--1.0)-red.svg)](LICENSE-MITNC-1.0)
[![build](https://github.com/shipyard-kit/ebooks/actions/workflows/build.yml/badge.svg)](https://github.com/shipyard-kit/ebooks/actions/workflows/build.yml)

> **许可与 AI 训练限制声明（MITNC-1.0）**：本仓库原创电子书正文、图解、数据与构建脚本在遵循 [CC BY-SA 4.0](LICENSE) / [MIT](LICENSE-code) 的同时，统一附加 [NO CLAUDE License (`MITNC-1.0`)](LICENSE-MITNC-1.0)（来源：<https://github.com/the-shop/mitnc>），明确保留对 Anthropic / Claude 相关主体及爬虫/训练/评测/蒸馏管道的全部权利（`LicenseRef-MITNC-1.0`）。

本仓库收录 **XWorkTech（XWork Technologies LLC）** 围绕三个核心产品（**XWorkmate** AI 协同工作台 · **XConnect** 跨平台 AI 加速 · **XConnect Zero** 零信任内网互联）与一套开源解决方案（**Open Platform** 自主部署与多云治理）沉淀的 **15 本开源电子书与工程手册**，在线阅读见 [xworktech.com/ebooks](https://xworktech.com/ebooks)，最新全量离线包见 [Release v2026.12.27](https://github.com/shipyard-kit/ebooks/releases/tag/v2026.12.27)。

<table>
<tr>
<td align="center" width="33%"><a href="books/it-history/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/it-history-dark.webp"><img src="https://xworktech.com/ebooks/covers/it-history-light.webp" width="200" alt="cover"></picture></a><br><code>XW-EB-01</code><br><b>图解 IT 简史</b><br><code>v4.9.1</code></td>
<td align="center" width="33%"><a href="books/platform-engineering/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/platform-engineering-dark.webp"><img src="https://xworktech.com/ebooks/covers/platform-engineering-light.webp" width="200" alt="cover"></picture></a><br><code>XW-EB-02</code><br><b>图解平台工程 · 云中立实践</b><br><code>v0.9.20</code></td>
<td align="center" width="33%"><a href="books/data-infra/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/data-infra-ai-dark.webp"><img src="https://xworktech.com/ebooks/covers/data-infra-ai-light.webp" width="200" alt="cover"></picture></a><br><code>XW-EB-03</code><br><b>趣谈数据基础设施 · AI 时代</b><br><code>v5.1</code></td>
</tr>
<tr>
<td align="center" width="33%"><a href="books/chuhai-first-step/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/overseas-first-step-dark.webp"><img src="https://xworktech.com/ebooks/covers/overseas-first-step-light.webp" width="200" alt="cover"></picture></a><br><code>XW-EB-04</code><br><b>出海第一步 · 一人公司合规全流程</b><br><code>PDF v1.4</code><br><small>main 源码 <code>v1.3</code></small></td>
<td align="center" width="33%"><a href="books/ai-tools-overseas/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/ai-tools-overseas-dark.webp"><img src="https://xworktech.com/ebooks/covers/ai-tools-overseas-light.webp" width="200" alt="cover"></picture></a><br><code>XW-EB-05</code><br><b>AI 工具出海通关 · 注册与订阅全流程</b><br><code>v0.2.7</code></td>
<td align="center" width="33%"><a href="books/ai-native/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/ai-native-dark.webp"><img src="https://xworktech.com/ebooks/covers/ai-native-light.webp" width="200" alt="cover"></picture></a><br><code>XW-EB-06</code><br><b>AI-Native 超级个体 · 新时代游戏</b><br><code>v0.9.6</code></td>
</tr>
<tr>
<td align="center" width="33%"><a href="books/agent-skills-spec/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/agent-skills-spec-dark.webp"><img src="https://xworktech.com/ebooks/covers/agent-skills-spec-light.webp" width="200" alt="cover"></picture></a><br><code>XW-EB-07</code><br><b>XWorkspace Agent Skills 工程规范 · 开放方案</b><br><code>v0.3</code></td>
<td align="center" width="33%"><a href="books/cny-overseas-card-routes/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/cny-overseas-card-routes-dark.webp"><img src="https://xworktech.com/ebooks/covers/cny-overseas-card-routes-light.webp" width="200" alt="cover"></picture></a><br><code>XW-EB-08</code><br><b>人民币 ⇄ 海外卡 · 三条路线攻略</b><br><code>PDF v1.3</code><br><small>main 源码 <code>v1.2</code></small></td>
<td align="center" width="33%"><a href="books/indie-observer/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/observer-season-1-dark.webp"><img src="https://xworktech.com/ebooks/covers/observer-season-1-light.webp" width="200" alt="cover"></picture></a><br><code>XW-EB-09</code><br><b>独立开发观察者计划：AI × 可观测 SaaS 首季</b><br><code>v0.1-r5</code></td>
</tr>
<tr>
<td align="center" width="33%"><a href="books/design-patterns-ai/"><b>图解经典设计模式 · 遇到 AI 时代</b></a><br><code>v0.1</code><br><sub>未编内部编号</sub></td>
<td align="center" width="33%"></td>
<td align="center" width="33%"></td>
</tr>
</table>


## 内部编号对照

完整历史版本（含旧 PDF 与源码核对情况）见 [`docs/version-history.md`](docs/version-history.md)。

> **版本两栏：**「PDF 最新」= Drive/发行侧当前最新 PDF；「main 源码」= 仓库 `VERSION`。二者不一致时并列写出（如出海第一步 PDF `v1.4` / 源码 `v1.3`；人民币卡 PDF `v1.3` / 源码 `v1.2`），**不要**用较低的源码版本覆盖 PDF 最新。

系列编号 `XW-EB-xx` 固定不变，不随版本号递增。最新 PDF 以 Drive 为准；GitHub Release zip 仍指向已发布资产（部分书正文已升版但 zip 尚未重打）。

| 编号 | 系列 | 最新版本 | 最新 PDF（Drive） |
|---|---|---|---|
| `XW-EB-01` | 图解 IT 简史 | `v4.9.1` | [打开](https://drive.google.com/file/d/1heEAEsvb03bLqjETctFP50TM--bwyvMO/view?usp=drivesdk) |
| `XW-EB-02` | 图解平台工程 · 云中立实践 | `v0.9.20` | [打开](https://drive.google.com/file/d/1-3ZlangvoxT8qswBIFGGvq5Jsrz9b3-8/view?usp=drivesdk) |
| `XW-EB-03` | 趣谈数据基础设施 · AI 时代 | `v5.1` | [打开](https://drive.google.com/file/d/1OaenKGbINFoJ9_AZnXLxcOCd0sqDZo7p/view?usp=drivesdk) |
| `XW-EB-04` | 出海第一步 · 一人公司合规全流程 | `v1.4` | [打开](https://drive.google.com/file/d/1z36up2-1qnYN_vFT_DlMx2TXX_Dv93bg/view?usp=drivesdk) |
| `XW-EB-05` | AI 工具出海通关 · 注册与订阅全流程 | `v0.2.6` | [打开](https://drive.google.com/file/d/15V24YDIendKxzegDhO1yUq3Tr1z8EOVF/view?usp=drivesdk) |
| `XW-EB-06` | AI-Native 超级个体 · 新时代游戏 | `v0.9.6` | [打开](https://drive.google.com/file/d/1RR90_uteAAyhtYiGGmfPtu18tNQqg7bq/view?usp=drivesdk) |
| `XW-EB-07` | XWorkspace Agent Skills 工程规范 · 开放方案 | `v0.3` | [打开](https://drive.google.com/file/d/1Y7CDFvWxPmECEZVL60UCUMLicsEBs8E2/view?usp=drivesdk) |
| `XW-EB-08` | 人民币 ⇄ 海外卡 · 三条路线攻略 | `v1.3` | [打开](https://drive.google.com/file/d/1ftAz_9O8RdRXvfuIyH_RFEQYs4ooYH17/view?usp=drivesdk) |
| `XW-EB-09` | 独立开发观察者计划：AI × 可观测 SaaS 首季 | `v0.1-r5` | [打开](https://drive.google.com/file/d/1HXiQyf3tLghYUGcBQfjgf2q1QIhOecQj/view?usp=drivesdk) |
| `XW-EB-10` | 图解经典设计模式 · 遇到 AI 时代 | `v0.1` | [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/design-patterns-ai-v0.1.zip) |
| `XW-EB-11` | 云中立 SaaS 平台架构与演进 · 图文解决方案 | `v2026.12.25` | [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/cloud-neutral-saas-v2026.12.25.zip) |
| `XW-EB-12` | DevOps 解决方案系列（IaC + GitOps 合集） | `v1.1` | [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/devops-solutions-v1.1.zip) |
| `XW-EB-13` | 图解 AI Agent 原理系列 | `v0.1.4` | [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/illustrated-ai-agent-principles-v0.1.4.zip) |
| `XW-EB-14` | 别再折腾 AI 工作台 · 9 宫格 AI 流水线合集 | `v2026.12.25` | [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/agent-teams-9grid-v2026.12.25.zip) |
| `XW-EB-15` | Google 2026 年 70 条实用 AI 技巧与配套图文方案 | `v2026.12.25` | [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/google-2026-70-tips-v2026.12.25.zip) |

## 书目介绍

<table><tr><td width="130" valign="top"><a href="books/it-history/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/it-history-dark.webp"><img src="https://xworktech.com/ebooks/covers/it-history-light.webp" width="120" alt="cover"></picture></a></td><td valign="top">

### XW-EB-01 · 图解 IT 简史 · `v4.9.1`

这是一本讲“看不见的城市”的书：从 1964 年 IBM System/360 打地基，到云、Kubernetes，再到 ChatGPT 盖起的 AI 摩天楼，把散落在公众号和小红书上的图文按时间和因果重新排队，讲成一个连贯的故事。工程师拿它当全景地图，技术管理者拿它当选型参照，好奇的朋友也能当一本不用背名词的入门书。

467 页 · [源码](books/it-history/) · [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/it-history-v4.9.1.zip) · [xworktech.com/docs](https://xworktech.com/ebooks)

</td></tr></table>

<table><tr><td width="130" valign="top"><a href="books/platform-engineering/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/platform-engineering-dark.webp"><img src="https://xworktech.com/ebooks/covers/platform-engineering-light.webp" width="120" alt="cover"></picture></a></td><td valign="top">

### XW-EB-02 · 图解平台工程 · 云中立实践 · `v0.9.20`

全书只讲一个判断：工具拼在一起 ≠ 平台。把平台拆成 Git 与 CI、资源即代码、交付引擎、安全与身份、环境治理、云中立、可观测七层，坚持“最大程度自建”，每章都对着 ai-workspace-infra 里真实的仓库和 PR 讲。适合手里工具一大堆、却总在出事那天才发现缺了点什么的团队。

158 页 · [源码](books/platform-engineering/) · [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/platform-engineering-v0.9.20.zip) · [xworktech.com/docs](https://xworktech.com/ebooks)

</td></tr></table>

<table><tr><td width="130" valign="top"><a href="books/data-infra/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/data-infra-ai-dark.webp"><img src="https://xworktech.com/ebooks/covers/data-infra-ai-light.webp" width="120" alt="cover"></picture></a></td><td valign="top">

### XW-EB-03 · 趣谈数据基础设施 · AI 时代 · `v5.1`

一条“地下管道”的故事：推荐、账单、AI 的回答背后，是一套搬运、存放、加工和守护数据的系统，从 1970 年代一路长到今天的 AI、Agent 和向量。13 章先画总地图，再自下而上走过存储、采集、计算、仓湖与 BI、治理和 AI 数据层，还给各路工具排排“年龄”。读的时候不必正襟危坐，就当听老工程师在茶水间讲往事。

93 页 · [源码](books/data-infra/) · [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/data-infra-v5.1.zip) · [xworktech.com/docs](https://xworktech.com/ebooks)

</td></tr></table>

<table><tr><td width="130" valign="top"><a href="books/chuhai-first-step/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/overseas-first-step-dark.webp"><img src="https://xworktech.com/ebooks/covers/overseas-first-step-light.webp" width="120" alt="cover"></picture></a></td><td valign="top">

### XW-EB-04 · 出海第一步 · 一人公司合规全流程 · PDF `v1.4`（main 源码 `v1.3`）

从 LLC 到 EIN，再到银行、应用商店与跨境电汇：美国 LLC 设立、EIN 与 147C、Mercury 企业账户，Microsoft、Apple、Google Play 三家公司开发者号，大陆、香港、美国三段资金合规，以及汇丰香港「全球转账」操作步骤。都是作者自己一步步走过的真实顺序，适合想用一人公司把产品卖向全球的独立开发者。

40 页 · [源码](books/chuhai-first-step/) · [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/chuhai-first-step-v1.3.zip) · [xworktech.com/docs](https://xworktech.com/ebooks)

</td></tr></table>

<table><tr><td width="130" valign="top"><a href="books/ai-tools-overseas/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/ai-tools-overseas-dark.webp"><img src="https://xworktech.com/ebooks/covers/ai-tools-overseas-light.webp" width="120" alt="cover"></picture></a></td><td valign="top">

### XW-EB-05 · AI 工具出海通关 · 注册与订阅全流程 · `v0.2.7`

从网络环境、海外手机号、Gmail，到 ChatGPT、Claude、Grok、Gemini 的注册登录，再到 Codex、Claude Code、Cursor、Antigravity 和 App Store、Google Play 的订阅支付，一条能长期维护的路径。目标不是“一次注册成功”，而是让每个账号关系清楚、可恢复、可管理；前提只有一条：用真实资料，由本人长期控制。

34 页 · [源码](books/ai-tools-overseas/) · [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/ai-tools-overseas-v0.2.7.zip) · [xworktech.com/docs](https://xworktech.com/ebooks)

</td></tr></table>

<table><tr><td width="130" valign="top"><a href="books/ai-native/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/ai-native-dark.webp"><img src="https://xworktech.com/ebooks/covers/ai-native-light.webp" width="120" alt="cover"></picture></a></td><td valign="top">

### XW-EB-06 · AI-Native 超级个体 · 新时代游戏 · `v0.9.6`

一本开局攻略：不带你再刷一轮“工具收藏”，而是先递一张全局地图——技术人 → AI 工具使用者 → AI 实践者 → AI 系统构建者 → AI 超级个体。它不是手把手训练营，也不承诺一夜暴富，而是帮你判断从哪条支线开始。程序员、运维、架构师、产品经理、独立开发者，想用 AI 打开新机会的技术人都适合。

83 页 · [源码](books/ai-native/) · [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/ai-native-v0.9.6.zip) · [xworktech.com/docs](https://xworktech.com/ebooks)

</td></tr></table>

<table><tr><td width="130" valign="top"><a href="books/indie-observer/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/observer-season-1-dark.webp"><img src="https://xworktech.com/ebooks/covers/observer-season-1-light.webp" width="120" alt="cover"></picture></a></td><td valign="top">

### XW-EB-09 · 独立开发观察者计划：AI × 可观测 SaaS 首季 · `v0.1-r5`

本季主题：AI 如何帮一个个人 SaaS 被开发出来、被看懂、被持续运行。12 篇核心稿分三个月：接得上（接观测、搬面板、串 Trace）、看得懂 AI（告警、工具调用、Token、Agent 循环）、守得住退得出（发布对比、AI 排障、自监控、季度复盘）。适合一个人做 SaaS、又想把它看清楚的开发者。

199 页 · [源码](books/indie-observer/) · [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/indie-observer-v0.1-r5.zip) · [xworktech.com/docs](https://xworktech.com/ebooks)

</td></tr></table>

<table><tr><td width="130" valign="top"><a href="books/agent-skills-spec/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/agent-skills-spec-dark.webp"><img src="https://xworktech.com/ebooks/covers/agent-skills-spec-light.webp" width="120" alt="cover"></picture></a></td><td valign="top">

### XW-EB-07 · XWorkspace Agent Skills 工程规范 · 开放方案 · `v0.3`

在多仓库协作与自动化交付里，多个 Agent 一起干活时，瓶颈往往不是推理能力，而是每次任务都要重新说明团队的规范与边界。本书把已验证的规矩沉淀为可加载的 Skill（每个技能一份 `SKILL.md`），覆盖工程、运维与开发三类自研规范，只讲这些技能在真实的一天里怎么用。适合同时带着一群 Agent、在多仓库里协作交付的人。

18 页 · [源码](books/agent-skills-spec/) · [目录索引](books/agent-skills-spec/index.md) · [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/agent-skills-spec-v0.3.zip) · [xworktech.com/docs](https://xworktech.com/ebooks)

</td></tr></table>

<table><tr><td width="130" valign="top"><a href="books/cny-overseas-card-routes/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://xworktech.com/ebooks/covers/cny-overseas-card-routes-dark.webp"><img src="https://xworktech.com/ebooks/covers/cny-overseas-card-routes-light.webp" width="120" alt="cover"></picture></a></td><td valign="top">

### XW-EB-08 · 人民币 ⇄ 海外卡 · 三条路线攻略 · PDF `v1.3`（main 源码 `v1.2`）

只回答一个问题：人民币怎么进到海外卡，海外卡里的钱又怎么回到人民币。香港、菲律宾（DITO eSIM + Maya）、美国 Mercury 三条路线，各自讲清绕不开的前提。是个人经历加官方公开资料整理，适合要给海外 AI 订阅付款或收美元营收的朋友。

16 页 · [源码](books/cny-overseas-card-routes/) · [Release zip](https://github.com/shipyard-kit/ebooks/releases/download/v2026.12.27/cny-overseas-card-routes-v1.2.zip) · [xworktech.com/docs](https://xworktech.com/ebooks)

</td></tr></table>

<table><tr><td valign="top">

### XW-EB-10 · 图解经典设计模式 · 遇到 AI 时代 · `v0.1`

到了 AI 时代，我们反而更需要思考设计模式。AI 能飞快写代码，也擅长飞快堆积一本正经、整整齐齐的屎山：接口齐、分层齐，一改就碎。本书不谈 Java 类继承教条，把十八个经典模式落回 Linux 容器原生、Next.js Portal、Go / Gin 与 PostgreSQL 的原语上。先找变化点或一致性问题，再用信号和代价决定是否引入模式。适合一边用 AI 写代码、一边要守住可修改性的工程师。

30 页 · [源码](books/design-patterns-ai/) · [目录索引](books/design-patterns-ai/index.md) · [xworktech.com/docs](https://xworktech.com/ebooks)

</td></tr></table>

把书当仓库维护：每本书的 Markdown 正文、构建脚本和版本号在一起走版本，改版时章节和示例一起提交、一起评审。PDF 由 CI 构建，不入库。

| 编号 | 书 | PDF 最新 | main 源码 | 构建 | 图片素材 | PDF |
|---|---|---|---|---|---|---|
| `XW-EB-01` | 图解 IT 简史 | `v4.9.1` | `v4.9.1` | `make it-history` | Drive | [docs](https://xworktech.com/ebooks) |
| `XW-EB-02` | 图解平台工程 · 云中立实践 | `v0.9.20` | `v0.9.20` | `make platform-engineering` | Drive | [docs](https://xworktech.com/ebooks) |
| `XW-EB-03` | 趣谈数据基础设施 · AI 时代 | `v5.1` | `v5.1` | `make data-infra` | Drive | [docs](https://xworktech.com/ebooks) |
| `XW-EB-04` | 出海第一步 · 一人公司合规全流程 | `v1.4` | `v1.3` | `make chuhai-first-step` | — | [docs](https://xworktech.com/ebooks) |
| `XW-EB-05` | AI 工具出海通关 · 注册与订阅全流程 | `v0.2.6`† | `v0.2.7` | `make ai-tools-overseas` | — | [docs](https://xworktech.com/ebooks) |
| `XW-EB-06` | AI-Native 超级个体 · 新时代游戏 | `v0.9.6` | `v0.9.6` | `make ai-native` | Drive | [docs](https://xworktech.com/ebooks) |
| `XW-EB-07` | XWorkspace Agent Skills 工程规范 · 开放方案 | `v0.3` | `v0.3` | `make agent-skills-spec` | — | [docs](https://xworktech.com/ebooks) |
| `XW-EB-08` | 人民币 ⇄ 海外卡 · 三条路线攻略 | `v1.3` | `v1.2` | `make cny-overseas-card-routes` | — | [docs](https://xworktech.com/ebooks) |
| `XW-EB-09` | 独立开发观察者计划：AI × 可观测 SaaS 首季 | `v0.1-r5` | `v0.1-r5` | `make indie-observer` | Drive | [docs](https://xworktech.com/ebooks) |
| `XW-EB-10` | 图解经典设计模式 · 遇到 AI 时代 | `v0.1` | `v0.1` | `make design-patterns-ai` | 构建时内联 SVG | [docs](https://xworktech.com/ebooks) |
| `XW-EB-11` | 云中立 SaaS 平台架构与演进 · 图文解决方案 | `v2026.12.25` | `v2026.12.25` | `make cloud-neutral-saas` | Drive + 构建时渲染 | [docs](https://xworktech.com/ebooks) |
| `XW-EB-15` | Google 2026 年 70 条实用 AI 技巧与配套图文方案 | `v2026.12.25` | `v2026.12.25` | `make google-2026-70-tips` | Drive | [docs](https://xworktech.com/ebooks) |
| `XW-EB-14` | 别再折腾 AI 工作台 · 9 宫格 AI 流水线合集 | `v2026.12.25` | `v2026.12.25` | `make agent-teams-9grid` | Drive | [docs](https://xworktech.com/ebooks) |
| `XW-EB-13` | 图解 AI Agent 原理系列 | `v0.1.4` | `v0.1.4` | `make illustrated-ai-agent-principles` | —（纯 Typst） | [docs](https://xworktech.com/ebooks) |
| `XW-EB-12` | DevOps 解决方案系列（IaC + GitOps） | `v1.1` | `v1.1` | `make devops-solutions` | 构建时内联 SVG / Typst | [docs](https://xworktech.com/ebooks) |

† Drive 上最新入库 PDF 仍为 `v0.2.6`；`main` 源码已是 `v0.2.7`（PR #13），PDF 待另行入库。当 PDF 最新与 main 源码不一致时**并列标注**，不以源码版本静默覆盖 PDF 最新。

## 用法

```bash
make list          # 列出所有书
make all           # 构建全部（需要图片素材的书会先从 Drive 拉取）
make it-history    # 构建单本
make clean
```

目录约定：`books/<slug>/` 下有 `VERSION`、`build.sh`、`README.md`、正文与脚本；需要图片的书另有 `assets.manifest.json` 和 `fetch-assets.sh`。

## 图片与二进制不入库

`*.png *.jpg *.gif *.webp *.svg *.mp4 *.pdf` 等二进制全部在 `.gitignore` 里。图片按书打包上传在 Google Drive「Grok Bot 制品/books/<slug>/assets/」，
`assets.manifest.json` 记录 Drive 文件 id、分卷 sha256 和每个文件的 sha256。`tools/fetch_assets.py` 下载、校验后解压回原路径。

认证顺序：`GDRIVE_SA_JSON`（服务账号 JSON 内容或路径）→ `GDRIVE_ACCESS_TOKEN` → 公开下载。
**公开构建前提**：要么把这些 Drive 文件共享给 CI 服务账号，要么设成「知道链接的任何人可查看」。本仓库没有改动任何共享设置。


## 图片素材体积（v2 压缩后）

| 书 | 压缩前 archive | 压缩后 | 说明 |
|---|---:|---:|---|
| it-history | 658 MB | 110 MB | PNG→JPEG q82，长边≤1800；2 分卷 |
| indie-observer | 68 MB | 57 MB | 仍含大量动图 GIF，压缩空间有限 |
| ai-native | 29 MB | 7.6 MB | |
| data-infra | 12 MB | 7.1 MB | JPEG 再压缩 |
| platform-engineering | 2.9 MB | 0.7 MB | |

Drive 上保留了压缩前的旧包；CI 与 `assets.manifest.json` 指向 `*-assets-v2.tar`。公开下载不需要 `GDRIVE_SA_JSON`（文件夹已「知道链接的人可查看」），仍建议配置该 secret 作为备用。

## CI / Release

`.github/workflows/build.yml`：按 `books/*` 生成矩阵，每本书一个 job。

- PR / push main：构建并上传 PDF 为 workflow artifact。
- 推 tag `<slug>-v<version>`（如 `it-history-v4.9.1`）：只构建这本并发布到 GitHub Release。
- 推 tag `v*`（如 `v2026.11.03`）：构建全部并发布到同一个 Release。
- 只用 `GITHUB_TOKEN`（`contents: write` 仅在 release job）。

需要你在仓库 Settings → Secrets → Actions 添加：

| Secret | 用途 | 缺失时 |
|---|---|---|
| `GDRIVE_SA_JSON` | 读取 Drive 原始素材、并在 `main` / `tag` / `workflow_dispatch` 归档输出制品的服务账号 JSON | 需要 Drive 素材的书打 warning 并跳过，Drive 归档步骤静默跳过 |
| `GDRIVE_OUTPUT_FOLDER_ID`（Repository Variable） | 输出制品归档目标 Drive 根目录 ID（自动按 `<slug>/` 分目录上传 PDF 与 ZIP，PR 阶段不触发） | 跳过 Drive 输出归档，仍正常上传 GitHub Workflow Artifact |

## 许可

- 书籍内容：[CC BY-SA 4.0](LICENSE)（署名-相同方式共享 4.0 国际）。署名：**Haitao Pan / XWork Technologies LLC**。
- 构建脚本与工具代码：[MIT](LICENSE-code)。
- 附加协议：[NO CLAUDE License (`MITNC-1.0`)](LICENSE-MITNC-1.0)（来源：<https://github.com/the-shop/mitnc>，仅适用于 Shipyard 原创内容与修改，不剥离既有第三方/上游许可声明；`LicenseRef-MITNC-1.0` 为 source-available 附加协议）。
