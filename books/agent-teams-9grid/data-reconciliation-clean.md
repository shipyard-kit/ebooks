# 5. data-reconciliation-clean（data · 多格式文件清洗 & 账单/日志对账）多平台解决方案文案包

封面：assets/data-reconciliation-clean-xhs-cover.png

## 一、封面视觉呼应诊断
封面钩子：米白纸纹底配红色点缀，「账单日志对不齐？ / 3-Bot非破坏性自动对账」（浅黄高亮条），副标「异构文件解析｜口径统一校验｜可复现清洗脚本」，中部大字「100%」+「只读原始数据源 + 生成可复跑幂等对账报告」，流程：Parser 异构解析 → Normalizer 口径清洗 → Reconciler 差异对账，底部黑条「源文件绝对只读 · 每一笔差异可溯源」。
承接方式：封面用问句「账单日志对不齐？」加「100% 只读原始数据源」打消用户怕改坏源文件的担心，首句直接复述这个问句，再用「非破坏性」给出答案。

## 二、小红书精修终稿

主标题：账单日志对不齐？3个Bot来核

「账单日志对不齐？」封面上这个问句，做过多云账单、导出报表或日志核对的人都懂。
更头疼的是手工改表：口径一变就没法复现，还可能一不小心覆盖原始导出文件。
XWorkmate 的「多格式文件清洗 & 账单/日志对账」用 3 个 Bot 做非破坏性对账：源文件绝对只读，每一笔差异可溯源。

🧩 3-Bot 流水线：解析 → 口径清洗 → 差异对账

1️⃣ Parser 解析提取｜严格只读
扫描原始数据目录里的 CSV、JSON 与日志样本，识别字符编码、分隔符、嵌套结构、字段映射及空值/脏数据模式，输出 Schema 诊断报告。

2️⃣ Normalizer 字段标准化｜仅写 staging-output
编写幂等、可重跑的 Python/Shell 清洗脚本，统一时间戳、货币单位与主键 ID 口径，标准化结果写入独立输出目录。

3️⃣ Reconciler 异常核对｜只读源 + 写对账单
交叉核对来源明细与汇总口径，标记重复记录、缺失条目、金额/计数偏差与超阈值异常行，并输出修复建议清单。

🔒 非破坏性边界
原始数据目录 workspace-data 强制 readOnly，任何角色都不得原地覆盖、删除或重命名；清洗脚本重复运行必须输出一致。敏感账单和日志可完全在本地处理。

🔓 开源免费插件栈（MIT / Apache-2.0）
@nanmicoder/dsh-agent-teams 负责 3-Bot 调度（MIT）；dsh-client-ui-task-board 任务看板为 Apache-2.0。技能 python-shell 为必选（MIT），data-autocleaning（Apache-2.0）与 postgresql-development（MIT）为推荐扩展。

🚦 hasHumanGate: false，为什么可以没有人工闸门？
它的保障方式是：通过源目录只读隔离 + 独立输出目录保障非破坏性执行。

📌 评论区置顶
完整对账流程、插件与技能清单见 A4 方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/download/xworkmate-scenarios-v1.2.5/data-reconciliation-clean-solution.pdf
全部 9 套场景的封面与方案 PDF：
https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
你对账时最常遇到哪种「对不齐」？评论区说说 👇

#AI工作流 #AgentTeams #XWorkmate #数据清洗 #自动化对账 #Python脚本 #数据处理 #开源工具 #独立开发者 #效率工具

## 三、公众号 / 技术社群短图文版

账单日志对不齐？3 个 Bot 做非破坏性对账

先保住源文件，再谈清洗
多云账单、支付流水和异构日志常常编码不一、字段口径不同。手工改表难以复现，还可能覆盖原始导出文件。XWorkmate 的 data-reconciliation-clean 把这件事拆成 Parser → Normalizer → Reconciler。

架构严谨：原始目录只读
Parser 严格只读，输出 Schema 诊断报告；Normalizer 只写独立的 staging-output，生成幂等可重跑的 Python/Shell 脚本；Reconciler 只读源数据并写出对账单，标出重复、缺失和金额偏差。

本地处理，减少外传
场景支持完全离线在本地处理敏感账单与日志，无需把原始数据上传到第三方商业云清洗服务。

为什么不需要人工闸门
hasHumanGate 为 false，依靠源目录只读隔离与独立输出目录保障非破坏性。插件为 MIT / Apache-2.0 开源。

金句卡片
「源文件不动，差异逐笔可溯源。」

## 四、X 英文 Hook Thread（3 条串推）

1/3 🖼️ Cover: data-reconciliation-clean-xhs-cover.png

Bills and logs that don't reconcile? 3 bots clean and reconcile them — without touching your source files.

XWorkmate AgentTeams scenario "Multi-Format File Cleaning & Reconciliation".
Deliverables: normalized CSV/JSON + discrepancy report + reproducible cleaning script.

2/3 The non-destructive 3-bot pipeline:

1️⃣ Parser (strictly read-only): scans CSV, JSON and log samples for encodings, delimiters, nested structures, field mappings and dirty-data patterns
2️⃣ Normalizer (writes only to staging-output): idempotent, rerunnable Python/Shell scripts that unify timestamps, currency units and primary keys
3️⃣ Reconciler (read source + write report): flags duplicates, missing rows, amount/count deviations and outliers, with fix suggestions

The source directory workspace-data is forced readOnly: no in-place edits, deletes or renames.
Plugins: @nanmicoder/dsh-agent-teams (MIT), dsh-client-ui-task-board (Apache-2.0). Skill python-shell (MIT).

3/3 hasHumanGate: false — the whitepaper relies on a read-only source directory plus a separate output directory to keep runs non-destructive. Processing can stay fully local.

📄 Whitepaper: https://github.com/ai-workspace-services/knowledge/blob/main/docs/reference/xworkmate-dsh-distro/agent-teams-scenarios/data/data-reconciliation-clean.md
📦 A4 solution PDF + cover: https://github.com/ai-workspace-services/knowledge/releases/tag/xworkmate-scenarios-v1.2.5
💻 XWorkmate: https://github.com/ai-workspace-lab/xworkmate-app
