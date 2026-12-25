#import "lib.typ": *


= 可选用的开源 Agent 内核

#kicker[专章 · JS / TS 优先 · 查阅日期 2026-12-02（Asia/Shanghai）]

开源内核用来实现会话、模型调用和工具循环，并不自动等于本书的插件总线或 Harness Workflow。选用时要看：它能否把工具、MCP、Skills、记忆、审批登记成可管理的挂载；有没有权限、取消与回传；能不能编排出步进、验证和回退。下面只列出查阅时能核对到仓库、许可证和默认分支 tip 的项目。许可证以仓库文件为准，并注明 npm 上的发布情况。tip 提交是查阅时刻的快照，*不是*被本书锁定的发行版。

#fig("k-01-kernel-bus-workflow")[内核、总线契约与 Workflow 编排是三层。选内核是在选第一层的实现，仍要把后两层补齐或确认已经具备。]


#set text(size: 7.7pt)
#set par(first-line-indent: 0pt, leading: 0.62em, justify: false, spacing: 0.4em)
#figure(
  table(
    columns: (1.15fr, 0.7fr, 1.15fr, 1.5fr, 1.5fr),
    stroke: 0.4pt + rule,
    fill: (_, y) => if y == 0 { blue-fill } else if calc.odd(y) { fill } else { white },
    inset: 4.8pt,
    align: left + top,
    table.header([*项目*], [*许可证*], [*查阅时版本线索*], [*与总线 / Workflow 的关系*], [*适用与限制*]),
    [
      Vercel AI SDK\
      #link("https://github.com/vercel/ai")[`github.com/vercel/ai`]\
      npm：`ai`
    ], [Apache-2.0（仓库 `LICENSE` 与 npm 均如此）], [npm latest `7.0.187`；`main` tip `42a41f2`（2026-12-02 06:33）], [提供工具循环与 MCP 示例（`examples/mcp/`、`examples/next-agent/`）。仓库另有 `examples/harness-e2e-tui/`、`examples/harness-e2e-next/`，此处 harness 是该项目自己的命名，不等于本书 Workflow，也与 Harness.io 无关], [适合在 TypeScript 应用里做工具循环。是否具备完整闸门、验证与回退，【待实测】],
    [
      OpenAI Agents SDK（JS）\
      #link("https://github.com/openai/openai-agents-js")[`github.com/openai/openai-agents-js`]\
      npm：`@openai/agents`
    ], [MIT], [npm latest `0.23.1`；`main` tip `15ae266`（2026-12-02 02:05）], [示例覆盖工具、Computer Use、MCP、HITL、handoffs、记忆，是本书各章最集中的 TS 对照面], [适合做可扩展的 Agent 运行时。官方示例偏该 SDK 自己的对象模型，映射到本书契约时需自行对齐，【待实测】],
    [
      LangGraph JS\
      #link("https://github.com/langchain-ai/langgraphjs")[`github.com/langchain-ai/langgraphjs`]\
      npm：`@langchain/langgraph`
    ], [MIT], [npm latest `1.7.6`；`main` tip `62544f5`（2026-12-02 02:21）], [图编排、中断（breakpoints）、重试、跨线程持久化、多代理示例丰富，接近「可停止、可回退、可分会话」], [适合需要显式状态机的 Workflow。图并不自动等于插件总线，工具仍要自己挂上],
    [
      Mastra\
      #link("https://github.com/mastra-ai/mastra")[`github.com/mastra-ai/mastra`]\
      npm：`@mastra/core`
    ], [核心与非 `ee/` 目录：Apache-2.0；`ee/` 为 Mastra Enterprise Edition License（2026-09-22 生效），*不是开源许可证*，源码可读但文档写明不许可 Production Use], [npm `@mastra/core` latest `1.86.0`（Apache-2.0）；`main` tip `06ff261`（2026-12-02 11:11）], [有 `examples/agent/` 等 TypeScript 示例], [可选用的是 Apache-2.0 部分。不要把 `ee/` 当成开源内核],
    [
      Cloudflare Agents SDK\
      #link("https://github.com/cloudflare/agents")[`github.com/cloudflare/agents`]\
      npm：`agents`
    ], [MIT], [npm latest `0.34.1`；`main` tip `6201c11`（2026-12-02 08:06）], [示例包含 `examples/mcp-client/`、`examples/mcp-server/`、`examples/computer-skills/`、`examples/codemode-browser/` 等，覆盖 MCP 与部分计算机 / 浏览器技能], [适合部署在 Cloudflare 上的 Agent。与本书总线契约的完整对齐【待实测】],
    [
      DeepSeek Harness\
      #link("https://github.com/deepseek-ai/deepseek-harness")[`github.com/deepseek-ai/deepseek-harness`]
    ], [MIT（仓库 `LICENSE` 文件：Copyright 2026 DeepSeek）], [开发者预览。根 `package.json` 为私有 monorepo，写有 `0.2.3-alpha.3`，*不把该号当成已发布的锁定版本*；`master` tip `841f76d`（2026-11-28 19:40）。公开 npm 包名未在本轮逐一核实], [公开 README 的定位是「一切皆插件」，由 Cordis 驱动。MCP 是否 opt-in、registry、`skill()` 等细节【待核实】], [与本书「插件总线就是一切」最接近的公开表述之一。具体 API 与取消、验证语义【待核实】【待实测】],
    [
      OpenCode\
      #link("https://github.com/anomalyco/opencode")[`github.com/anomalyco/opencode`]
    ], [MIT], [默认分支为 `dev`（不是 `main`）；根 `package.json` 私有 monorepo，写有 `2.4.3`；`dev` tip `cccace9`（2026-12-02 12:15）。查阅时 npm 上不存在名为 `opencode` 的包，公开包名【待核实】], [开源的 AI 编码 Agent / 开发工具，含自身插件与技能目录], [可作为对照运行时。是否适合作为可嵌入的通用内核，而不是独立产品，【待核实】],
  ),
  caption: figure.caption(position: top)[适合作为内核候选的 JS / TS 项目。许可证与 tip 时间均为 Asia/Shanghai 查阅结果。],
  kind: table,
  supplement: [表],
)

#set text(size: 10.5pt)
#set par(first-line-indent: 2em, leading: 0.82em)

== 协议层与官方 Demo（不单独当作完整内核）

Model Context Protocol TypeScript SDK（#link("https://github.com/modelcontextprotocol/typescript-sdk")[`github.com/modelcontextprotocol/typescript-sdk`]）是协议实现，不是完整的 Agent 内核。仓库根目录 `LICENSE` 说明项目正在从 MIT 迁往 Apache-2.0：新代码与规范贡献为 Apache-2.0，文档（不含规范）为 CC-BY-4.0，尚未同意再许可的既有贡献仍为 MIT。根 `package.json` 写有私有版本 `2.0.0-alpha.0`、`license` 字段为 Apache-2.0；npm 已发布的 `@modelcontextprotocol/sdk` latest 为 `1.32.2`，其 `license` 字段仍为 MIT。引用时必须写清这一过渡，不能只标一个许可证。

Anthropic 的 #link("https://github.com/anthropics/claude-quickstarts")[`github.com/anthropics/claude-quickstarts`]（MIT；该地址与 `anthropics/anthropic-quickstarts` 指向同一仓库）提供 Computer Use / Browser Use 的官方示例：`computer-use-demo` 为 Python；`computer-toolset/` 与 `browser-toolset/` 同时有 `python/` 与 `typescript/`。它们是契约与循环的对照，不是通用内核。

== 对照用仓库（不列入「可选用内核」）

#link("https://github.com/ai-desktop-lab/xworkmate-remote-desktop")[`github.com/ai-desktop-lab/xworkmate-remote-desktop`]：Apache-2.0，主要语言为 Go，查阅时 `main` tip `56031e3`（2026-11-24 16:22，Asia/Shanghai）。用于对照远程桌面挂载（desktop.svc.plus），不是 JS 内核。

#link("https://github.com/ai-workspace-lab/openclaw-multi-session-plugins")[`github.com/ai-workspace-lab/openclaw-multi-session-plugins`]：TypeScript 插件，查阅时 `main` tip `65a3274`（2026-10-09 14:42，Asia/Shanghai）。README 徽章与 `package.json` 的 `license` 字段写 MIT，但根目录没有 `LICENSE` 文件，GitHub 许可证元数据为空，*许可证【待核实】*。它适配会话隔离与产物清单，不是内核。

未把商业条款 SDK、或本轮未能核对到公开许可证的项目写成「可选用开源内核」。自研产品 XWorkmate、XConnect 若未在本轮核对到完全开源的仓库与许可证，也不列入本表，只在需要时作为对比对象，不当作内核清单。

#decision-table((
  [只选能跑工具循环的内核], [会话 + 模型 + 工具], [仍可能没有闸门、验证和回退], [对照本章三层图], [做最小原型时可以起步，不能当作完整 Workflow],
  [按总线契约评估内核], [能否登记、鉴权、取消、回传], [要补齐缺失环节], [开篇契约], [要把多种能力编排起来时],
  [把 `ee/` 或许可证不明的仓库当开源内核], [源码能看就当成可商用开源], [合规风险], [Mastra `ee/LICENSE` 已写明非开源；openclaw 插件缺 LICENSE 文件], [不适用],
))
