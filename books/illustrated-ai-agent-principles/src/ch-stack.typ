
#import "lib.typ": *

= 当前流行的技术栈

#kicker[增补于 v0.1.1 · 查阅日期 2026-12-02（Asia/Shanghai）· 不编造排名]

#meta-block(
  [2026 年末，Agent 相关的协议、内核、编排和能力实现分散在多个仍在维护的开源仓库与包注册名下。],
  [若只按印象说「最流行」，或把协议 SDK、完整内核和某一路能力实现混成一张推荐榜，读者无法把它们映射回本书的插件总线与 Harness Workflow。],
  [按层梳理：协议 / 工具、运行时 / 内核、编排 / Workflow、桌面与浏览器、记忆与状态、权限与 HITL、多 Agent / Teams。列入的依据是：官方文档或 README 的定位、查阅时默认分支仍有更新、能核对到的仓库 / 包名 / 版本与许可证。不写星标、下载量，也不做「最流行」排名。],
)

流行在这里只表示「现在还能作为对照对象」：仓库未归档、默认分支在查阅窗口内仍有提交，并且许可证和发布名称写得清楚。它不自动等于适合生产，更不等于已经实现本书的完整总线契约。选定具体框架，放到下一章的决策表里。

#fig("s-01-stack-layers")[按层看技术栈：协议、内核和编排实现都应对齐同一条插件总线，再挂上桌面、浏览器、API、记忆、审批和 Teams 等能力。]

== 协议与工具层

这一层提供的是挂载形态和工具契约，不是完整的 Agent 运行时。Model Context Protocol TypeScript SDK（#link("https://github.com/modelcontextprotocol/typescript-sdk")[`github.com/modelcontextprotocol/typescript-sdk`]）是协议实现；npm 已发布 `@modelcontextprotocol/sdk` `1.32.2`（字段仍为 MIT），仓库 `LICENSE` 则说明项目正在从 MIT 迁往 Apache-2.0，引用时必须写清这一过渡。Skills 可对照同一仓库的 `examples/skills/`。动作工具的新契约可对照 #link("https://github.com/anthropics/claude-quickstarts")[`anthropics/claude-quickstarts`]（MIT）中的 `computer-toolset/` 与 `browser-toolset/`（含 TypeScript 与 Python）。对总线来说，它们解决的是「如何登记和调用」，并不自动带上权限闸门、验证和回退。

== 运行时与内核层

这一层提供会话、模型调用和工具循环，对应本书「可选用的开源 Agent 内核」专章，这里只按层归位，不重复全部 tip 提交。JS / TS 优先的仍是：Vercel AI SDK（Apache-2.0，npm `ai` `7.0.187`）、OpenAI Agents SDK JS（MIT，npm `@openai/agents` `0.23.1`）、LangGraph JS（MIT，npm `@langchain/langgraph` `1.7.6`）、Mastra 的 Apache-2.0 部分（npm `@mastra/core` `1.86.0`；`ee/` 不是开源）、Cloudflare Agents SDK（MIT，npm `agents` `0.34.1`）、DeepSeek Harness（MIT，开发者预览）和 OpenCode（MIT，默认分支 `dev`）。

本版额外纳入仍在维护、且与本层相关的框架。LangChain JS（#link("https://github.com/langchain-ai/langchainjs")[`github.com/langchain-ai/langchainjs`]，MIT；npm `langchain` `1.6.9`、`@langchain/core` `1.5.1`；`main` tip `d3ab8fc`，2026-12-02 02:13，Asia/Shanghai）在仓库简介中定位为 agent engineering platform，更接近工具、集成与 Agent 抽象，图编排仍应主要对照 LangGraph JS。Google Agent Development Kit 提供 TypeScript 实现（#link("https://github.com/google/adk-js")[`github.com/google/adk-js`]，Apache-2.0；npm `@google/adk` `2.5.0`；`main` tip `5c1f637`，2026-12-02 11:19），README 写明可把函数登记为工具、连接 MCP，并做顺序、并行、循环与路由编排。同一家族的 Python 实现见 #link("https://github.com/google/adk-python")[`github.com/google/adk-python`]（Apache-2.0；PyPI `google-adk` `2.15.1`；`main` tip `36873b3`，2026-12-02 10:25），列入是因为它与 JS 版官方并列，不是因为缺少 JS 选择。

Python 里还有可对照的内核或近内核框架：OpenAI Agents SDK Python（#link("https://github.com/openai/openai-agents-python")[`github.com/openai/openai-agents-python`]，MIT；PyPI `openai-agents` `0.26.2`；`main` tip `b5ee3d5`，2026-12-02 12:31），与 JS SDK 对照使用；Pydantic AI（#link("https://github.com/pydantic/pydantic-ai")[`github.com/pydantic/pydantic-ai`]，MIT；PyPI `pydantic-ai` `2.77.0`；`main` tip `8ff83e9`，2026-12-02 12:09），定位为端到端类型化的 Python Agent。其文档另有名为 Pydantic AI Harness 的部分，那是该项目自己的命名，*不等于*本书的 Harness Workflow，也与 Harness.io 无关，能力边界【待核实】。

== 编排与 Workflow 层

编排层对应本书的开会话、步进、路由、验证与回退，而不是再造一条总线。LangGraph JS 的中断、重试和跨线程持久化，是这一层最直接的 JS 对照。Vercel AI SDK 仓库中的 `examples/harness-e2e-tui/` 只是该项目自己的示例命名。Google ADK 的多 Agent 工作流（含 A2A）、CrewAI 的 Flows、Microsoft Agent Framework 的工作流抽象，都可以作为「如何把步骤排起来」的对照，是否覆盖本书全部八个环节，一律【待实测】。

== 桌面、浏览器与 API

桌面和浏览器是总线上的能力，不是单独的产品线。官方对照仍以 `claude-quickstarts` 的 Computer-Use / Browser-Use 示例为主：最小循环 `computer-use-demo` 是 Python，这是它出现在一份 JS 优先的书里的原因；同一仓库的 `computer-toolset/typescript/` 与 `browser-toolset/typescript/` 提供 TypeScript 对照。OpenAI Agents JS 有 `examples/tools/computer-use.ts` 与 `computer-use-hitl.ts`。Cloudflare Agents 仓库的 `examples/computer-skills/`、`examples/codemode-browser/` 可作另一路 TS 对照，内部文件在 v0.1 查阅时因 API 限流未全部展开。API 与 MCP 工具见 MCP SDK 与各内核的 MCP 示例。自研远程桌面 xworkmate-remote-desktop 只作契约对照，不写入「流行栈推荐」。

== 记忆、权限与多 Agent

记忆与状态：OpenAI Agents JS 的 `examples/memory/`、LangGraph JS 的跨线程持久化示例，是 JS 侧对照。LlamaIndex 的 Python 仓库 #link("https://github.com/run-llama/llama_index")[`github.com/run-llama/llama_index`]（MIT；PyPI `llama-index` `0.14.26`；`main` tip `6c0bca0`，2026-12-02 06:40）定位为文档处理与数据接入，适合放在记忆 / 检索层，而不是完整内核。其 TypeScript 仓库 #link("https://github.com/run-llama/LlamaIndexTS")[`LlamaIndexTS`] 已归档，README 标明 deprecated and no longer maintained；npm 上仍能看到 `llamaindex` `0.12.1`，但不应再当作当前可选型的 TS 栈。

权限与 HITL：对照 OpenAI Agents JS 的 human-in-the-loop 与 MCP on-approval 示例、MCP SDK 的 elicitation，以及 LangGraph JS 的 breakpoints。它们证明「可以在执行前停住」，是否等同本书的总线闸门，【待实测】。

多 Agent / Teams：LangGraph JS 的 `examples/multi_agent/`、OpenAI Agents JS 的 handoffs 与 agents-as-tools，是 JS 对照。CrewAI（#link("https://github.com/crewAIInc/crewAI")[`github.com/crewAIInc/crewAI`]，仓库 LICENSE 为 MIT 条款，README 亦标 MIT；PyPI `crewai` `1.15.47`，PyPI 许可证字段为空，以仓库文件为准；`main` tip `3335573`，2026-12-02 03:14）是 Python 上的角色协作（Crews）与事件流（Flows）框架，列入是因为它明确做多 Agent 编排，而当前没有同等定位、且已核实的 JS 专属替代被漏看时，需要一个可核对的对照；它并不自动等于本书的 Agent Teams（Lead、独立会话、共享任务清单、总线消息）。Microsoft Agent Framework（#link("https://github.com/microsoft/agent-framework")[`github.com/microsoft/agent-framework`]，MIT；README 写明面向 .NET 与 Python，并提到 Go；PyPI `agent-framework` `1.26.0`，分类器为 MIT；`main` tip `9fb8620`，2026-12-02 02:12）是查阅时仍在维护的多语言 Agent / 多 Agent 框架。microsoft/autogen 仓库已归档，许可证为 CC-BY-4.0，不应再当作当前选型对象，只作为被后继项目替换的历史指针。

Claude Agent SDK 需要把语言和许可证分开写。TypeScript 仓库 #link("https://github.com/anthropics/claude-agent-sdk-typescript")[`anthropics/claude-agent-sdk-typescript`] 的 `LICENSE.md` 写明 All rights reserved，使用受 Anthropic Commercial Terms of Service 约束；npm `@anthropic-ai/claude-agent-sdk` `0.3.334` 的 license 字段为 `SEE LICENSE IN README.md`。它不是可选用的开源内核，只在边界里出现。Python 仓库 #link("https://github.com/anthropics/claude-agent-sdk-python")[`anthropics/claude-agent-sdk-python`] 的 `LICENSE` 为 MIT（PyPI `claude-agent-sdk` `0.2.189`），但 README 写明包内捆绑 Claude Code CLI，实际使用是否另受产品条款约束，【待核实】。
