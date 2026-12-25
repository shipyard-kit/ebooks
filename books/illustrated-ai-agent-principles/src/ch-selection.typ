
#import "lib.typ": *

= 技术框架选型

#kicker[增补于 v0.1.1 · 与上一章连续 · 不为单一框架站台]

#meta-block(
  [读者已经看到可选用的开源内核，以及按层排列的当前技术栈。],
  [若没有按场景的取舍标准，就容易把协议 SDK 当成内核，或把许可证不明、已归档、非开源的部分一并带进生产。],
  [按场景做选型：先问缺的是协议、内核、编排还是某一路能力；再看语言、许可约束，以及总线五项契约（登记、调用、权限、取消、回传）和六种能力（桌面、浏览器、API、记忆、审批、Teams）要自补多少。不选单一赢家。],
)

#fig("s-02-selection-map")[选型先问缺哪一层：协议、内核、编排，还是某一路能力的对照实现。]

== 先分层，再选产品

#decision-table((
  [只要协议或工具契约], [MCP SDK、Skills 示例、computer / browser toolset], [要自己补会话、闸门和验证], [MCP TypeScript SDK 与 `claude-quickstarts` 的 toolset 目录已核实；SDK 许可证处于 MIT 迁 Apache-2.0 的过渡], [把工具挂上总线，或对齐官方动作契约时],
  [要会话和工具循环], [开源 Agent 内核], [不同内核的许可与部署面不同], [见内核专章与上一章运行时层], [在 TypeScript 应用里把 Agent 跑起来时],
  [要步进、中断、验证或回退], [图编排或 Workflow 实现], [编排模型要与总线对齐，否则仍是私有图], [LangGraph JS 的 breakpoints / retry 示例路径已核实；ADK、CrewAI Flows、Agent Framework 的完整八环覆盖【待实测】], [需要可停止、可回退的流程时],
  [只要某一路能力], [桌面、浏览器、记忆、HITL、多 Agent 的对照实现], [能力实现不等于已过总线闸门], [官方 demo 与各仓库 examples 已列路径；均【待实测】], [补齐某一挂载时],
))

MCP TypeScript SDK 是协议层，不是完整内核。没有会话编排、验证和回退，就还不是一条 Harness Workflow。官方 Computer-Use 最小循环在 `computer-use-demo`，语言是 Python；若团队以 TypeScript 为主，应同时看同一仓库的 `computer-toolset/typescript/`，而不是把 Python demo 误当成唯一实现。

== JS / TS 运行时怎么选

#decision-table((
  [Vercel AI SDK（`ai`）], [应用内工具循环，Apache-2.0], [要自己补完整闸门与验证], [npm `7.0.187`；仓库 Apache-2.0。示例里的 harness 是其项目命名], [已有 TypeScript 应用，先把工具循环跑通时],
  [OpenAI Agents JS（`@openai/agents`）], [工具、MCP、HITL、记忆、handoffs 示例集中], [对象模型要自行映射到总线契约], [MIT；npm `0.23.1`], [需要在同一 SDK 里对照多种总线能力时],
  [LangGraph JS（`@langchain/langgraph`）], [显式状态图、中断、重试、跨线程持久化], [图并不自动等于插件总线], [MIT；npm `1.7.6`], [流程必须可停、可退、可分会话时],
  [LangChain JS（`langchain` / `@langchain/core`）], [工具、集成与 Agent 抽象], [图编排仍建议对照 LangGraph], [MIT；npm `langchain` `1.6.9`，`@langchain/core` `1.5.1`；仓库仍在更新], [需要广泛集成，而不是只要一个状态图时],
  [Mastra（`@mastra/core`）], [TS Agent 框架], [只能用 Apache-2.0 部分], [`ee/` 为 Mastra Enterprise Edition License，不是开源，文档写明不许可 Production Use。必须把 `ee/` 排除在开源选型之外], [接受核心开源、并明确不用 `ee/` 时],
  [Cloudflare Agents（`agents`）], [可部署在 Cloudflare 上的 Agent 与 MCP 示例], [与本书契约的对齐【待实测】], [MIT；npm `0.34.1`], [目标运行时就在 Cloudflare 时],
  [Google ADK JS（`@google/adk`）], [代码优先的工具、MCP 与多 Agent 编排], [与本书八环的完整对齐【待实测】], [Apache-2.0；npm `2.5.0`；README 写明可连接 MCP、做顺序 / 并行 / 循环 / 路由], [要在 TypeScript 里同时触及内核与编排时],
  [DeepSeek Harness], [公开定位是「一切皆插件」], [开发者预览，API 细节【待核实】], [MIT；不锁定根包版本号], [希望运行时本身接近「插件总线就是一切」时],
  [OpenCode], [开源编码 Agent / 开发工具], [公开 npm 包名【待核实】；是否可嵌入【待核实】], [MIT；默认分支 `dev`], [对照独立编码 Agent，而不是当作通用可嵌入内核时],
))

== 什么时候才引入 Python 或其他语言

本书以 JS / TS 为默认实现语言。引入其他语言，只应发生在这一层没有同等、已核实的 JS 选择，或必须对照官方示例的时候。

#decision-table((
  [官方 Computer-Use 最小循环], [Python `computer-use-demo`], [与 TS 工具契约要两端对齐], [同一仓库另有 `computer-toolset/typescript/`], [先复现官方循环，再把挂载迁到总线时],
  [Google ADK Python（`google-adk`）], [与 ADK JS 官方并列的 Python 工具包], [两套版本号并不相同，不能混用版本线索], [Apache-2.0；PyPI `2.15.1`；PyPI 许可证字段为空，以仓库 LICENSE 与分类器为准], [团队主语言是 Python，或要对照官方 Python 文档时],
  [OpenAI Agents Python（`openai-agents`）], [与 JS SDK 对应的 Python 实现], [能力集是否完全同构【待核实】], [MIT；PyPI `0.26.2`], [需要和 JS 示例对照，或服务端已经是 Python 时],
  [Pydantic AI（`pydantic-ai`）], [类型化的 Python Agent], [其文档中的 Harness 是该项目命名，不等于本书 Workflow], [MIT；PyPI `2.77.0`], [Python 团队要端到端类型约束时],
  [LlamaIndex（`llama-index`）], [文档处理与数据接入，偏记忆 / 检索层], [不是完整内核；TS 版已弃用], [Python 仓库 MIT，PyPI `0.14.26`；`LlamaIndexTS` 已归档且 README 声明不再维护], [要补检索或文档记忆，并且接受 Python 时],
  [CrewAI（`crewai`）], [角色协作 Crews 与事件流 Flows], [不自动等于本书 Agent Teams；许可以仓库文件为准], [仓库 LICENSE 为 MIT 条款；PyPI `1.15.47`，PyPI 许可证字段为空], [Python 上做多角色编排的对照时],
  [Microsoft Agent Framework（`agent-framework`）], [面向生产的多 Agent 与工作流，语言为 Python、.NET，README 并提及 Go], [查阅时未见同级 TypeScript SDK，【待核实】是否另有官方 JS 包], [MIT；PyPI `1.26.0`，分类器为 MIT], [需要 Python / .NET 的多 Agent 运行时，或查看 AutoGen 的后继项目时],
  [Claude Agent SDK Python（`claude-agent-sdk`）], [仓库 LICENSE 为 MIT], [包内捆绑 Claude Code CLI，产品条款【待核实】], [PyPI `0.2.189`；TS 对应包则为商业条款，见下文「何时不该用」], [已接受其产品边界，并需要官方 Python Agent SDK 时],
))

== 映射到总线契约与能力

下表不是评测结论，只标「公开示例或文档让人看到这一面」。没有标「具备」的，不代表做不到，只代表本文未把它写成既成事实，需要【待实测】。

#set text(size: 8.0pt)
#set par(first-line-indent: 0pt, justify: false, leading: 0.6em)
#figure(
  table(
    columns: (1.35fr, 0.7fr, 0.7fr, 0.7fr, 0.7fr, 0.7fr, 1.15fr),
    stroke: 0.4pt + rule,
    fill: (_, y) => if y == 0 { blue-fill } else if calc.odd(y) { fill } else { white },
    inset: 4.6pt,
    align: left + top,
    table.header([*框架*], [*登记 / 调用*], [*权限 / 取消*], [*回传 / 验证*], [*桌面 / 浏览器 / API*], [*记忆 / 审批*], [*Teams / 多 Agent*]),
    [OpenAI Agents JS], [示例充分], [HITL、on-approval 示例], [守卫与 judge 示例，完整 Workflow 验证【待实测】], [computer-use、web-search、MCP], [memory、HITL], [handoffs、agents-as-tools；与本书 Teams 是否同义【待核实】],
    [LangGraph JS], [工具节点需自接], [breakpoints 可中断], [retry 示例；验证要自定], [经工具接入 API；桌面需自挂], [跨线程持久化], [hierarchical teams 等示例],
    [Vercel AI SDK], [工具循环、MCP 示例], [【待实测】], [【待实测】], [MCP / 工具 API], [【待核实】], [【待核实】],
    [Google ADK JS], [函数工具、MCP], [【待实测】], [【待实测】], [MCP / 工具；浏览器与桌面【待核实】], [【待核实】], [顺序 / 并行 / 路由，A2A],
    [Mastra 开源部分], [Agent 示例], [【待实测】], [【待实测】], [【待核实】], [【待核实】], [【待核实】],
    [Cloudflare Agents], [MCP 客户端 / 服务器示例], [【待实测】], [【待实测】], [computer-skills、codemode-browser 目录已存在], [【待核实】], [【待核实】],
    [DeepSeek Harness], [定位「一切皆插件」], [取消 API【待核实】], [【待核实】], [【待核实】], [【待核实】], [【待核实】],
    [CrewAI（Python）], [角色与工具], [【待实测】], [【待实测】], [偏 API / 工具，桌面【待核实】], [【待核实】], [Crews / Flows，不等于本书 Teams],
    [Microsoft Agent Framework], [多语言 Agent 与工作流], [【待实测】], [【待实测】], [【待核实】], [【待核实】], [官方定位含多 Agent 工作流],
    [LlamaIndex（Python）], [数据与检索工具], [不适用当作总闸门], [检索质量需自验], [偏文档 / API], [适合记忆 / 检索层], [不是 Teams 运行时],
  ),
  caption: [总线契约与能力对照。未写「具备」处一律不当作已实测。],
  kind: table,
  supplement: [表],
)
#set text(size: 10.5pt)
#set par(first-line-indent: 2em, leading: 0.82em, justify: true, spacing: 0.88em)

== 何时不该用，以及怎样组合

#decision-table((
  [把 MCP SDK 当完整内核], [协议实现被当成 Workflow], [仍缺会话编排与验证], [开篇与内核专章已区分协议层], [不适用],
  [把 Mastra `ee/` 当开源组件], [源码能看就进生产], [许可证不允许按开源做 Production Use], [`ee/LICENSE` 已写明非开源], [不适用；只用 Apache-2.0 部分],
  [把 Claude Agent SDK for TypeScript 当开源内核], [npm 能装就当成 MIT / Apache], [商业条款约束], [`LICENSE.md` 为 All rights reserved，受 Anthropic Commercial Terms 约束；npm license 字段为 `SEE LICENSE IN README.md`], [需要官方 TS Agent SDK 时按专有软件评估，不列入开源内核],
  [继续选型 AutoGen 或 LlamaIndex.TS], [沿用旧名], [仓库已归档，或已声明停止维护], [microsoft/autogen 已归档且许可证为 CC-BY-4.0；LlamaIndexTS README 声明 deprecated], [AutoGen 改看 Microsoft Agent Framework；文档检索用 Python LlamaIndex，或另选仍在维护的 JS 方案],
  [把自研对照写成流行推荐], [xworkmate-remote-desktop、openclaw 插件、dsh 被当成「流行栈」], [定位错了], [它们是契约或插件对照；openclaw 插件许可证仍【待核实】], [只在对应能力章里对照，不进推荐清单],
  [组合方式：协议 + 内核 + 编排], [MCP / Toolset 负责挂载形态，内核负责循环，LangGraph 或 ADK / 自研 Workflow 负责步进与回退], [要自己对齐契约版本], [与开篇两层模型和第 9、10 章一致], [默认组合；缺哪一层再补哪一层，不要一开场挂满],
))

默认路径可以是：用 MCP 或官方 toolset 把工具登记上总线，用一个 JS / TS 内核跑会话和工具循环，需要中断、持久化或显式状态时再接入 LangGraph 或等价编排；桌面、浏览器、记忆、审批和 Teams 按第 2、5、7、8 章按需挂载。Python 框架放在官方示例对照、文档检索或多 Agent 参考上，而不是先把主栈换成另一种语言。任何组合都要再问一次：登记、调用、权限、取消、回传是否还在同一条总线上。
