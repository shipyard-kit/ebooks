#import "lib.typ": *


= 第 7 章  什么时候该把一步交给 Agent Teams，什么时候子代理就够了？

#kicker[模板：对比选型型 · Agent Teams 不是 Microsoft Teams]

#meta-block(
  [复杂任务会被拆给「另一个 Agent」。有的实现是子代理，有的被叫做 Agent Teams。],
  [把只需短交办的步骤做成一支长期团队，或把需要并行协同的工作压进一次子代理调用，都会让会话、权限和验证错位。],
  [子代理适合单目标、短交办、结果交回父会话。Agent Teams 适合多角色并行、需要独立会话、共享任务清单，并经总线消息交办。不是 Microsoft Teams，也不应绕过插件总线另搭一套私聊。],
)

子代理是一次派出：父会话把一个短目标交给下级，下级跑完把结果交回，生命周期依附于这次交办。Agent Teams 则是一组协同关系：有 Lead 主持，队友拥有独立会话，共同维护任务清单，相互交办必须走总线消息，而不是直接改对方的工作区。两者都能「让别人帮忙」，但归属、权限和取消范围完全不同。

#fig("c7-01-subagent-vs-teams")[子代理是父会话里的短交办；Agent Teams 是 Lead、独立会话、共享任务清单与总线消息的组合。]

== 团队结构要能被总线看见

若决定用 Teams，Lead 不应在总线之外私自指挥。共享任务清单是团队的可见状态，队友各自在独立会话里执行，回写也要回到清单或总线回传，这样第 5 章的闸门和第 6 章的验证才知道该问谁、该验谁。把队友做成同一个上下文里的角色扮演，看起来像团队，其实仍是一个会话在自言自语，取消和权限都无法按人切开。

#fig("c7-02-teams-structure")[Lead 主持共享任务清单，队友在独立会话中经同一条总线执行并回写状态。]

== 先问要不要并行协同

选择标准应当保守。一步可以在当前会话做完，或只需一次短的下级调用，就不要拉起团队。只有当多个角色必须并行、各自保持长期上下文、并且交办需要被任务清单追踪时，才把这一步交给 Agent Teams。团队本身仍是总线上的一种调度能力，而不是高过总线的新层。

#fig("c7-03-when-teams")[不需要多角色并行和长期协同时，子代理就够了；需要时才交给 Agent Teams。]

#decision-table((
  [一律拉起 Agent Teams], [任何拆分都建独立团队], [会话和权限面膨胀], [属常见误用], [不适用],
  [子代理短交办], [单目标，结果交回父会话], [下级上下文较短，协同能力有限], [对照 OpenAI Agents JS 的 handoffs / agents-as-tools 示例路径], [短任务、结果要收回时],
  [Agent Teams 协同], [独立会话、共享任务、总线消息], [编排和隔离成本更高], [对照 LangGraph JS 的 `hierarchical_agent_teams.ipynb` 等；各内核「Teams」语义并不自动等同，【待核实】], [多角色并行且需长期协同时],
))

#demo[
  子代理与交接：OpenAI Agents JS 的 `examples/handoffs/`，以及 `examples/agent-patterns/agents-as-tools.ts`、`agents-as-tools-conditional.ts`。多角色图：LangGraph JS 的 `examples/multi_agent/hierarchical_agent_teams.ipynb`、`multi_agent_collaboration.ipynb`、`agent_supervisor.ipynb`，以及 `examples/how-tos/multi-agent-network.ipynb`。这些示例演示的是框架内的多代理模式，是否已经具备本章所说的共享任务清单和总线级取消，【待实测】，不能直接画等号。
]
