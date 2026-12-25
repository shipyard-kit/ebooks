#import "lib.typ": *


= 第 9 章  前面拆过的原理，如何装配成一条可运行的 Harness Workflow？

#kicker[模板：动手实操型]

#meta-block(
  [前面各章分别拆了循环与 Workflow 的差别、路由、工具契约、权限、验证、Teams 与多会话。],
  [若只把这些原理并列存放，仍然没有一条可运行的流；记忆和 Skills 也容易被从头到尾塞进上下文。],
  [按八个环节装配：开会话，按需装配 Skills 与记忆，步进，路由到 API / 浏览器 / 桌面 / Teams，穿过权限与审批闸门，执行与观察，验证，必要时调度、停止或回退。记忆和 Skills 也是总线上的挂载，用到再挂。],
)

装配不是再发明第九种能力，而是把已经拆开的环节按顺序接起来。用户给出目标之后，Workflow 先开会话，让后面的权限、记忆、取消都有归属；然后只装配这一段需要的 Skills 说明书和记忆，而不是把知识库一次倒进提示词；每次步进只派一个可验证的目标；路由按第 2 章和第 7 章的原则选择能力；闸门按第 5 章拦住未授权动作；执行与观察按挂载的契约回传；验证按第 6 章取证；只有在需要时才调度团队、停止或回退。

#fig("c9-01-assemble-workflow")[把前面各章装配成一条可运行的 Harness Workflow。]

== 记忆和 Skills 要按需挂上

记忆不是隐藏在内核里的全局变量，Skills 也不是永远贴在系统提示里的长文。它们与 MCP 工具、运行时 plugin 一样，是总线上的挂载：需要某份手续时再加载对应 Skill，需要读写长期事实时再调用记忆工具，并落在第 8 章的会话范围里。这样第 10 章「少挂一点」才有操作对象——挂得少，不是少做事，而是本步不需要的能力不要提前占住上下文和权限面。

#fig("c9-02-on-demand-memory")[Skills 与记忆按需装配到总线，而不是一开场全部塞进上下文。]

== 一条流的外观

从用户目标到经验证的结果，中间只应看见 Workflow 和总线。能力层无论是 API、浏览器、桌面，还是记忆、审批、Teams，都经总线进出。开源内核可以帮助你实现其中若干环节——工具循环、图编排、持久化、人工确认——但选用内核并不自动等于已经具备本章这条 Workflow。缺哪一环，就仍是第 1 章所说的「还不是一条 Harness Workflow」。

#fig("c9-03-end-to-end")[用户目标经 Workflow 与总线到达各能力，经验证后才成为结果。]

#fig("00-04-workflow-orchestrates")[回看开篇总图：装配完成后，八个环节仍然都发生在同一条总线上。]

#decision-table((
  [把原理清单当成已经可运行], [各章并列，没有步进与验证], [无法落地], [属常见误用], [不适用],
  [按八环装配，Skills / 记忆按需挂载], [经总线派出，验证后才收束], [有编排开销], [对照开篇与本章装配图；内核示例见附录], [要把本系列收成一条流时],
  [一开场挂满全部能力], [上下文和权限面最大], [难取消、难验证], [与第 10 章相反], [不适用],
))

#demo[
  按需加载说明书：MCP TypeScript SDK 的 `examples/skills/`（`client.ts`、`server.ts`）。记忆：OpenAI Agents JS 的 `examples/memory/`。把工具循环跑起来的 JS/TS 内核示例，见 Vercel AI SDK 的 `examples/next-agent/`、`examples/harness-e2e-tui/`（其中的 harness 是该仓库自己的命名，*并不自动等于*本章的 Harness Workflow，也与 Harness.io 无关），以及 OpenAI Agents JS、LangGraph JS、Mastra `examples/agent/`、Cloudflare Agents 的 `examples/mcp-client/` 等，详情在内核专章列出。
]
