#import "lib.typ": *


= 第 1 章  截屏循环跑通了，为什么还不是一条 Harness Workflow？

#kicker[模板：误区纠正型]

#meta-block(
  [序篇已经把 Computer-Use 的截屏循环跑通：截屏、模型决策、点击或输入、再截屏。],
  [循环会跑，容易被当成「Agent 已经能干活了」，于是直接把私有脚本当成一条 Workflow。],
  [截屏循环只覆盖「执行与观察」的局部。要成为 Harness Workflow，还要开会话、按需装配、步进、路由、穿过权限闸门、验证，并在失败时调度或回退；而且这个循环必须先挂上插件总线。],
)

截屏循环跑通，证明的是动作语义和观察回路成立。它还不能证明：这次动作被登记过、被哪一次会话拥有、有没有经过权限闸门、能不能取消、结果有没有按契约回到下一步，以及「做完了」有没有被验证。私有脚本里，模型边看边点，停不停、对不对，都只发生在这一条循环内部。Harness Workflow 要的是一条可编排的流，而不是一个停不下来的环形演示。

#fig("c1-01-loop-is-not-workflow")[左边是已经跑通的私有截屏循环；右边是 Workflow 仍然缺少的会话、装配、路由、闸门、验证与回退。]

== 循环只是「执行与观察」的局部

把循环挂上总线之后，它成为 Workflow 里「执行与观察」这一环的一种实现，而不是整条流。开会话，是为了让后续的权限、记忆和取消有归属；按需装配，是为了不要一开场把 Skills、记忆和全部工具塞进上下文；步进，是为了每次只派一个可验证的目标；路由，是为了决定这一步走桌面、浏览器还是 API；闸门，是为了让截屏和键入在批准前不落地；验证，是为了不把模型口头上的「做完了」当成收束；回退，是为了失败时能回到上一验证点。缺任何一环，循环都仍只是私有脚本。

#fig("c1-02-workflow-eight-stages")[Harness Workflow 的八个环节。验证未通过时，回到步进而不是宣布成功。]

== 先挂总线，再谈编排

目标仍然是：把桌面循环登记为总线上的一种能力，再放到 Workflow 的「执行与观察」里。若循环只作为私有脚本空转，统一的登记、调用、权限、取消与回传就无从谈起，Workflow 也编排不了它。先挂上，Workflow 才能经总线派出调用，而不是绕过总线直连桌面。

#fig("c1-03-loop-then-orchestrate")[截屏循环先作为挂载进入总线，Workflow 再经总线派出调用。]

#fig("01-05-private-loop-vs-mount")[私有循环与总线挂载的对照：后者才能被统一鉴权、取消和回传。]

#decision-table((
  [把截屏循环当成 Workflow], [循环内部自决策、自执行], [无法统一鉴权、取消与验证], [序篇已演示循环本身；官方 `computer-use-demo` 亦为最小循环], [只验证动作语义时可以使用，不能当作可编排流程],
  [循环作为执行与观察的局部], [先挂总线，再进入 Workflow 的一环], [多一截编排，但可路由和回退], [对照开篇契约与本章八环节图], [要把桌面能力收进可运行流时],
  [绕过总线直连桌面], [脚本直接打驱动], [权限和取消落不到同一契约], [属常见误用], [不适用于要和其他能力一起编排的场景],
))

#demo[
  官方最小循环可对照 `https://github.com/anthropics/claude-quickstarts`（MIT）中的 `computer-use-demo`（Python）。同一仓库的 `computer-toolset/` 含 `python/` 与 `typescript/` 两套示例，更接近「把桌面动作登记成工具」而不是只演示循环。OpenAI Agents SDK 的 TypeScript 示例见 `https://github.com/openai/openai-agents-js`（MIT）`examples/tools/computer-use.ts` 与带人工确认的 `examples/tools/computer-use-hitl.ts`。目录与路径已在查阅时核对；这些示例是否覆盖完整 Workflow 八环，【待实测】，不能写成已经等价于本章的 Harness Workflow。
]
