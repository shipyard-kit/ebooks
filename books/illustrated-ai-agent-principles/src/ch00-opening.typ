#import "lib.typ": *


= 开篇  为什么说插件总线就是一切？

#kicker[原规划第 3 篇已并入本章 · 问答拆解型]

#meta-block(
  [MCP、Skills、运行时 plugin 和 Computer-Use 工具看起来像四类互不相干的产品。桌面、浏览器、API、记忆、审批、Teams 调度又常被当成另一套产品线。],
  [没有统一的登记、调用、权限、取消与结果回传，工作流只能把能力写死在步骤里；一次调用也会越权或停不下来。],
  [对 Agent Harness 来说，四种形态都只是同一条插件总线上的挂载；六种能力也挂在这条总线上。总线先抹平形态差，Harness Workflow 再把总线编排成一条可运行的流。],
)

你以为 MCP、Skills、运行时 plugin 和 Computer-Use 工具是四类互不相干的产品。形态确实不同：有的用 MCP 暴露工具，有的用 Skills 按需给出说明书，有的是运行时 plugin，有的是 Computer-Use 这类动作工具。对 Agent Harness 来说，它们都只是同一条插件总线上的挂载。挂上去之后，只认一份契约：登记、调用、权限、取消、回传。

这份契约为什么必须统一？没有统一的登记和回传，工作流只能把能力写死在步骤里；没有统一的权限和取消，一次调用就会越权或停不下来。总线先把形态差抹平，Workflow 才排得了序。这就是开篇，也是原规划第 3 篇要回答的同一句话：插件总线就是一切。不是「一切都要写成同一种产品」，而是「一切要能被同一份契约看见」。

#fig("00-01-two-layer-architecture")[两层总览：上层是四种挂载形态，下层是同一份总线契约，侧边是挂上去的能力，Harness Workflow 负责编排。]

== 四种形态，一条总线

MCP 把工具、资源、提示词以协议形式暴露给宿主；Skills 是按需加载的说明书或手续；运行时 plugin 是进程内或框架内的扩展点；Computer-Use 工具则把截屏与键鼠动作交给模型。它们的传输、发现和包装不同，但只要进入 Harness，就应被登记成可调用的挂载，并走同一套权限、取消与回传。同一能力也可以用不同形态接入：例如「操作一个网页」，既可能是 Browser-Use 工具，也可能是一个 MCP 浏览器服务器，或在没有结构化接口时落到桌面点击。

#fig("00-02-four-forms-one-bus")[四类形态接入同一条插件总线，共用登记、调用、权限、取消与回传。]

== 六种能力都是挂载

桌面操作、浏览器、API、记忆、审批、Teams 调度，不是再开一套产品线，而是挂在这条总线上的能力。选型看的不是品牌，而是这一步要解决什么：有没有稳定 API、是否必须看见 GUI、是否跨应用、是否要写入或读回长期记忆、是否必须等人或策略批准、是否需要多角色并行协同。开篇先把它们放在同一张图上；第 2 章展开桌面、浏览器与 API 的路由，第 5 章展开审批，第 7、8 章展开 Teams 与多会话，第 9 章把记忆和 Skills 放到「按需装配」里。

#fig("00-03-capabilities-on-bus")[六种能力挂在同一条总线上，而不是六条互不相通的产品线。]

== Workflow 在编排，不在再造总线

Harness Workflow 的位置在编排。它负责开会话、按需装配 Skills 或记忆、步进、把这一步路由到某一路挂载、穿过权限闸门、执行并取回结果、验证，必要时再调度或回退。它经总线派出调用，而不是绕开总线去直连桌面、浏览器或某个 SDK。开篇先看清这两层：上层是四种挂载形态，下层是同一份总线契约，侧边是挂上去的能力，Workflow 把总线编排成一条可运行的流。

#fig("00-04-workflow-orchestrates")[Harness Workflow 的八个环节都经总线发生，而不是在总线之外另写一套调用。]

#fig("00-05-call-through-contract")[一次调用穿过完整契约：登记之后才能调用，权限通过后才执行，取消可中断，结果按契约回传。文稿包中另有同名 GIF。]

下面是一段教学示意，用来固定契约的五个动词。它不是任何上游仓库的原文，也不能直接拿去跑。

#code-note[教学示意：总线上的一次调用要能被登记、鉴权、取消并回传（非仓库原文）][
```ts
type Mount = {
  id: string;
  invoke: (input: unknown, signal: AbortSignal) => Promise<unknown>;
};

type Bus = {
  register: (mount: Mount) => void;
  authorize: (mountId: string, input: unknown) => "allow" | "deny" | "pending";
  call: (mountId: string, input: unknown, signal: AbortSignal) => Promise<unknown>;
};

// 调用路径：register → authorize → invoke → 回传
// authorize 为 deny / pending 时，invoke 不得先发生
```
]

#decision-table((
  [按形态分头建设], [四类各自维护契约], [重复适配，流程易写死], [属常见误用，无单一官方出处], [不适用于要编排多种能力的 Agent],
  [按总线契约挂载], [统一登记、调用、权限、取消、回传], [多一截适配，但流程可编排], [DeepSeek Harness 公开文档的标题与定位是「一切皆插件」；MCP 是否 opt-in、工具是否经 registry、Skills 是否经 `skill()` 按需加载等细节【待核实】], [需要扩展面、不能把能力写死时],
  [Workflow 编排总线], [经总线派出调用，直到验证或回退], [有编排开销，但可路由和回退], [对照本章总览图与后续第 1、第 9 章的八个环节], [要把多路挂载收成一条可运行流时],
))

#demo[
  协议层可对照 Model Context Protocol TypeScript SDK 仓库 `https://github.com/modelcontextprotocol/typescript-sdk` 的 `examples/server-quickstart`、`examples/client-quickstart`、`examples/skills` 与 `examples/elicitation`（查阅时默认分支 `main` tip 为 `5ee54ee`，2026-11-19 01:31，Asia/Shanghai）。许可证正在从 MIT 迁往 Apache-2.0，不能只写成单一许可证，详见附录。内核如何把这些挂载跑起来，见「可选用的开源 Agent 内核」一章，不在开篇里选定一家。
]
