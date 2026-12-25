#import "lib.typ": *


= 开源仓库与代码 Demo 参考

#kicker[JS / TS 优先 · 路径已核对目录存在 · 示例本身未在本环境跑通]

下列路径在 2026 年 12 月 2 日（Asia/Shanghai）通过 GitHub API 或原始文件访问核对到「目录或文件存在」。它们是对照用的公开示例，不是本书附带的可运行工程，也尚未做集成测试，一律【待实测】。教学示意代码见开篇，不在本表重复。小红书等对外短文若再改写，仍不要把第三方 GitHub URL 放进封面或导流文案；技术 PDF 可以保留这些链接。

#set text(size: 8.2pt)
#set par(first-line-indent: 0pt, leading: 0.62em, justify: false, spacing: 0.4em)
#figure(
  table(
    columns: (1.05fr, 1.7fr, 0.7fr, 1.55fr),
    stroke: 0.4pt + rule,
    fill: (_, y) => if y == 0 { blue-fill } else if calc.odd(y) { fill } else { white },
    inset: 5.5pt,
    align: left + top,
    table.header([*对照点*], [*仓库与路径*], [*语言 / 许可*], [*说明*]),
    [MCP 服务器 / 客户端], [#link("https://github.com/modelcontextprotocol/typescript-sdk")[modelcontextprotocol/typescript-sdk]：`examples/server-quickstart/`、`examples/client-quickstart/`], [TS；许可证见内核章，正在过渡], [目录已核实。`server-quickstart` 在 API 限流前未完整列出内部文件，【待核实】其入口文件名],
    [MCP Skills], [同上：`examples/skills/client.ts`、`examples/skills/server.ts`], [TS], [按需加载说明书的对照],
    [MCP elicitation], [同上：`examples/elicitation/`], [TS], [调用前向用户征求条件],
    [工具循环 / Agent], [#link("https://github.com/vercel/ai")[vercel/ai]：`examples/next-agent/`、`examples/mcp/`、`examples/harness-e2e-tui/`], [TS；Apache-2.0], [其中 harness 为该仓库命名，不等于本书 Workflow],
    [工具、Computer Use、HITL], [#link("https://github.com/openai/openai-agents-js")[openai/openai-agents-js]：`examples/tools/computer-use.ts`、`computer-use-hitl.ts`；`examples/agent-patterns/human-in-the-loop.ts` 等], [TS；MIT], [另有 `examples/tools/web-search.ts`、`local-shell.ts` 等，按需查阅],
    [MCP 接入与审批], [同上：`examples/mcp/hosted-mcp-simple.ts`、`hosted-mcp-on-approval.ts`、`hosted-mcp-human-in-the-loop.ts`、`mcp-servers-example.ts`], [TS；MIT], [目录已核实],
    [交接与子代理], [同上：`examples/handoffs/`、`examples/agent-patterns/agents-as-tools.ts`], [TS；MIT], [对照第 7 章短交办],
    [记忆与会话], [同上：`examples/memory/`（含 `memory.ts`、`memory-hitl.ts`、`sessions/`）], [TS；MIT], [对照第 8、9 章],
    [桌面 toolset], [#link("https://github.com/anthropics/claude-quickstarts")[anthropics/claude-quickstarts]：`computer-toolset/typescript/`、`computer-toolset/python/`、`computer-use-demo/`], [TS / Python；MIT], [demo 为 Python 最小循环],
    [浏览器 toolset], [同上：`browser-toolset/typescript/`、`browser-toolset/python/`、`browser-use-demo/`], [TS / Python；MIT], [模型支持范围【待核实】],
    [图编排、中断、重试], [#link("https://github.com/langchain-ai/langgraphjs")[langchain-ai/langgraphjs]：`examples/how-tos/breakpoints.ipynb`、`dynamic_breakpoints.ipynb`、`node-retry-policies.ipynb`], [JS 笔记本；MIT], [对照第 5、10 章],
    [跨线程持久化], [同上：`examples/how-tos/cross-thread-persistence.ipynb`、`cross-thread-persistence-functional.ipynb`], [JS；MIT], [对照第 8 章],
    [多代理], [同上：`examples/multi_agent/hierarchical_agent_teams.ipynb`、`multi_agent_collaboration.ipynb`、`agent_supervisor.ipynb`；`examples/how-tos/multi-agent-network.ipynb`], [JS；MIT], [对照第 7 章；与本书 Agent Teams 语义【待核实】],
    [Mastra Agent 示例], [#link("https://github.com/mastra-ai/mastra")[mastra-ai/mastra]：`examples/agent/`], [TS；核心 Apache-2.0], [`examples/durable-agents/` 在 API 限流后未复核内部文件，【待核实】],
    [Cloudflare MCP / 计算机技能], [#link("https://github.com/cloudflare/agents")[cloudflare/agents]：`examples/mcp-client/`、`examples/mcp-server/`、`examples/computer-skills/`], [TS；MIT], [`computer-skills` 在限流前未完整列出内部文件，目录名已在仓库 `examples/` 列表中出现],
    [DeepSeek Harness], [#link("https://github.com/deepseek-ai/deepseek-harness")[deepseek-ai/deepseek-harness]], [TS monorepo；MIT], [README 定位「一切皆插件」。具体插件与取消 API 示例路径【待核实】],
    [远程桌面对照], [#link("https://github.com/ai-desktop-lab/xworkmate-remote-desktop")[ai-desktop-lab/xworkmate-remote-desktop]], [Go；Apache-2.0], [对照桌面挂载，不是 JS demo],
    [多会话插件对照], [#link("https://github.com/ai-workspace-lab/openclaw-multi-session-plugins")[ai-workspace-lab/openclaw-multi-session-plugins]：`index.ts`、`src/`], [TS；许可证【待核实】], [会话隔离与产物清单，不是内核],
  ),
  caption: [按原理对照的开源示例路径。],
  kind: table,
  supplement: [表],
)

#set text(size: 10.5pt)
#set par(first-line-indent: 2em, leading: 0.82em)
