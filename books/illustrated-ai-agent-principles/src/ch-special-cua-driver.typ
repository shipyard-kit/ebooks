#import "lib.typ": *


= 专题  Cua Driver：后台定向的原生桌面驱动，怎样不抢前台焦点？

#kicker[独立专题 · 紧接序篇 Computer-Use、位于第 1 章之前 · 不占第 3 章、也不是第 11 章]

#meta-block(
  [序篇已经把 Computer-Use 写成「截屏 → 决策 → 点击或输入 → 再截屏」。真正挂到总线上时，桌面这一路还需要一个能稳定操作窗口、又尽量不打断用户前台焦点的驱动。],
  [传统 RPA 常靠移动物理鼠标、抢占前台窗口来「点到」目标，用户一旦同时打字或切窗口，Agent 与人就会互相踩脚；Electron、自绘 UI 又常让纯无障碍树不够用。],
  [Cua Driver 是面向 AI Agent 的原生桌面自动化驱动（底层为 Rust 实现的原生应用 CuaDriver.app）。它把无障碍树与窗口级截图做成双通道感知，默认以 `delivery_mode: "background"` 做后台定向执行，并可经 MCP 等形态挂上插件总线。它是 Computer-Use 挂载形态的一种具体驱动，不是与总线并列的另一套体系。],
)

本专题独立成篇，不占用章节编号。它接在序篇之后：先认清 Computer-Use 循环，再看「后台不抢焦点」的桌面驱动如何落到感知、执行、编排与权限上。第 1 章仍回答「循环跑通了为什么还不是 Workflow」；第 2 章仍回答总线路由。这里的 Harness 指 Agent 运行时与工作流编排，*不是* Harness.io；Agent Teams 若被提及，仍指多代理协同，*不是* Microsoft Teams。

公开资料（如 Cua 文档中的 How Cua Driver works）把 Cua Driver 写成 computer-use agent 的 UI 层：模型与 Agent Harness 负责循环，驱动把每一步变成对真实桌面的观察或动作，并回报结果。本专题依据用户来稿整理，并用公开文档做了轻量名称与平台说明核对；未在本环境独立复测的行为一律标【待核实】或【待实测】，不编造版本号。

#fig("cua-03-on-bus")[Cua Driver 落在插件总线与 OS 无障碍 / 输入之间：它是 Computer-Use 挂载的一种驱动，经 MCP、CLI 或 SDK 接入，由 Agent Harness / Workflow 编排。]

== 双通道感知：无障碍树 + 定向截图

感知不是只截一张全屏图。Cua Driver 把目标窗口的结构与像素放在一起看。

第一路是无障碍树（Accessibility Tree）。它通过系统原生无障碍 API 读取目标窗口的控件结构——按钮、输入框、文本、菜单等——并为每个可交互节点生成唯一句柄 `element_token`（来稿示例形如 `s00000004:13`）。公开文档写明：macOS 走 Accessibility API（如 `AXPerformAction`），Windows 走 UI Automation，Linux 走 AT-SPI。跨平台实现细节与边界仍可能因发行版而异，完整矩阵标【待核实】。

第二路是窗口级截图（Screen Recording / 按窗口捕获）。按 `window_id` 直接从系统窗口合成器捕获画面，即使窗口在后台。它用来补充或交叉验证 Electron、自绘 UI 等无障碍树不完整的界面。公开文档中的 `get_window_state(pid, window_id)` 即一次返回树与截图；只想重建索引时可关掉截图。

第三点是增量 Diff 与防陈旧校验。再次读取同一窗口时（来稿写法 `since: "latest"`）只返回新增、变更或移除的节点；同时维护 `ui_tree_revision`，防止界面已变化时误点旧元素。公开文档对应地强调 `stale_element_token` 时应重新快照，而不是继续沿旧句柄硬点。字段名与 API 形态以实际驱动契约为准，未在本环境对照源码逐字段核验的部分标【待核实】。

#fig("cua-01-dual-channel")[同一目标窗口上，无障碍树给出可交互节点与 `element_token`，窗口级截图补全树看不到的界面；增量 Diff 与 revision 防止误点陈旧元素。]

== 后台定向执行：不抢前台焦点

与传统「移动物理鼠标 + 抢占前台窗口」的 RPA 不同，cua-driver 默认采用 `delivery_mode: "background"`。公开文档把 background 写成：不抬起目标窗口、不移动用户真实指针、不切换前台应用；需要时 Agent 可有自己的光标叠加层。

- *后台启动*：`launch_app` 拉起应用后会抑制其抢占前台焦点（来稿表述；启动抑制的完整平台矩阵【待实测】）。
- *语义级注入*：优先直接调用目标控件的无障碍动作，或写入属性，而不是模拟全局硬件键鼠。来稿举例：作者侧测试计算器时执行的是 `AXPress`；属性写入可如 `AXSetAttribute(kAXSelectedText)`。这是作者侧举例，*不是*本书环境已复测的结论。
- *虚拟显示器隔离*：来稿写明可通过 `agent_display` 创建虚拟显示器，并用 `set_window_frame` 将被控窗口移过去，连主屏幕空间都不占用。公开文档主文以 window / desktop 目标与 background / foreground 交付为主；虚拟显示器相关能力的公开口径与当前发行版是否一致，标【待核实】。
- *按需回退*：只有遇到忽略后台输入的框架（如部分 Electron 应用）时，才显式启用 `delivery_mode: "foreground"`。公开文档亦把 foreground 写成「只对这一动作抬起窗口、注入后再恢复前台应用」，并用于游戏、画布类应用或轮询焦点的程序。Electron 等场景何时必须回退，标【待实测】。

#fig("cua-02-background-delivery")[默认走 background：语义注入、尽量不抢焦点；必要时才显式回退到 foreground。]

== 批量编排与本地校验：减少大模型往返

Computer-Use 若每点一次就回模型一轮，延迟和 Token 都会被放大。来稿给出两类在驱动端合并步骤的能力：

- `run_steps`：把多步操作（连续点击、填表等）合并成一次调用，支持每步前置等待（`wait_for`）、后置断言（`expect`），以及末尾统一返回增量状态（`observe`）。
- `run_script`：把带循环和条件判断的逻辑作为 JS 脚本下发到驱动端本地执行，只把最终结果返回给 LLM。

这与第 6 章「一步要怎样才算验证过」、第 9 章「装配 Workflow」是同方向的：验证与编排应尽量贴近执行面，而不是把所有分支都拉回模型。上述两个入口的参数面、失败语义与是否覆盖完整总线契约，未在本环境跑通，标【待实测】。

== 浏览器与原生应用统一接入

除了原生桌面窗口，来稿写明驱动也内置基于 CDP 的 `browser_*` 工具集，绑定驱动拥有的独立浏览器标签页执行点击、输入、导航、下载等。公开文档把「Page」写成动作阶梯中的一环：对浏览器标签改走 browser tools，经 CDP 操作 DOM、且不依赖焦点。与本书 Browser Use 专题的关系是：Browser Use 是总线上的网页挂载形态；这里的 `browser_*` 是同一驱动产品里、与原生窗口并列的一条工具面，仍应过登记、调用、权限、取消与回传，而不是私有脚本。

外部通过 MCP（Model Context Protocol，stdio）暴露给客户端；公开文档举例包括 Claude Code、Codex、Cursor 等，也可经 CLI / SDK 自建 Agent 循环。来稿另写 Antigravity，以及配合 Gemini Interactions API / Python / TS SDK 自建循环。接入形态能列出来，不等于这些客户端都已在本环境跑通，兼容矩阵仍标【待核实】。更要紧的是先分清开源与非开源，不能把专有产品或商业条款软件写成「开源客户端」。

查阅日期为 2026 年 12 月 5 日（Asia/Shanghai）。Cua Driver（含基于 CDP 的 `browser_*` 工具集，以及 `cua-driver mcp` stdio 服务）和官方 Python / TypeScript SDK，都在 #link("https://github.com/trycua/cua")[`trycua/cua`]，仓库默认许可为 #link("https://github.com/trycua/cua/blob/main/LICENSE.md")[MIT]。官方 README 写明：除 Cua Spaces 和 Cua Driver Bench 外都是 MIT，包括 cua SDK 及 Python / TypeScript / Swift / Kotlin 包、`cua` / `cua daemon`、Cua Driver、Lume。必须单独写出的例外是：Cua Spaces 与 Cua Driver Bench 为 FSL-1.1-MIT（源码可见，但许可不同）；可选 cua-som 为 AGPL-3.0-or-later；cua-perception 扩展不是 MIT。这些例外只用来提醒许可不同，不作法律意见。

MCP 规范仓库 #link("https://github.com/modelcontextprotocol/modelcontextprotocol")[`modelcontextprotocol/modelcontextprotocol`] 开源，正在从 MIT 迁移到 Apache-2.0：新贡献按 Apache-2.0；Python SDK 仍为 MIT；TypeScript SDK 的 `package.json` 写明 Apache-2.0。迁移是否已经全部完成，以仓库当时文件为准，不把未再核的日期写成锁定结论。

客户端不能一概写成开源。Antigravity（#link("https://antigravity.google/")[antigravity.google]）是 Google 专有产品，不是开源软件。Claude Code（#link("https://github.com/anthropics/claude-code")[`anthropics/claude-code`]）的 `LICENSE.md` 为「© Anthropic PBC. All rights reserved」，受商业条款约束，不是开源许可。Codex CLI（#link("https://github.com/openai/codex")[`openai/codex`]）是 Apache-2.0；模型和云端 Codex 服务不是开源。Gemini Interactions API 是 Google 托管接口，不是开源项目。各客户端与 `cua-driver mcp` 的实际联调仍【待核实】。

#fig("cua-04-batch-browser-tcc")[左侧减少模型往返，中部原生窗口与 `browser_*` 并列，右侧是 macOS 上两项 TCC 授权。]

== macOS 权限模型（TCC）

在 macOS 上，来稿与公开文档一致地指向两项系统授权：

1. *辅助功能（Accessibility）*：读取控件树并向目标进程注入交互动作。
2. *屏幕与系统音频录制（Screen Recording）*：按 `window_id` 读取窗口像素画面。

公开文档还写明：macOS 上授权属于 `CuaDriver.app`（bundle id 形如 `com.trycua.driver`），而不是随便一个终端里起的进程。Windows 上守护进程须跑在可交互会话，不能落在 Session 0；Linux 上 X11 / Wayland 对合成后台输入的限制不同。这些平台边界属于部署前提，写入 Workflow 前应在目标机器上确认，完整授权清单与拒止码标【待核实】。

== 和序篇、第 1–2 章怎么衔接

序篇讲清了 Computer-Use 循环本身。本专题补的是：循环要落到桌面时，可以选用一种默认不抢前台焦点的原生驱动，并用双通道感知降低「只看像素」或「只看残缺树」的盲区。第 1 章仍然成立——驱动会跑，还不等于已经挂上插件总线，更不等于已经是一条 Harness Workflow。第 2 章的路由仍然成立——有 API 走 API，网页内优先浏览器挂载，必须操作本地 GUI 时才走 Computer-Use；Cua Driver 属于后者这一路的驱动实现，而不是新的路由选项。

#decision-table((
  [把 Cua Driver 当成另一条总线], [另起一套登记与权限], [与插件总线主线冲突，无法统一取消与回传], [开篇契约；本专题定位], [不适用],
  [默认 background 语义注入], [不抢前台；优先无障碍动作 / 属性写入], [对忽略后台输入的框架可能无效，需显式回退], [来稿；公开文档 action ladder；Electron 回退【待实测】], [用户需同时使用电脑、且控件树可用时],
  [双通道感知 + revision], [树与窗口截图交叉验证，防陈旧点击], [多一次捕获与比对成本], [来稿；公开 get_window_state / stale_element_token], [Electron、自绘 UI，或界面易变时],
  [run_steps / run_script 收束往返], [多步与分支在驱动端执行], [脚本与断言本身也要过闸门与验证], [来稿；完整契约覆盖【待实测】], [填表、连续点击等可局部编排的步骤],
  [未经 TCC / 会话前提就当已可用], [macOS 缺辅助功能或屏幕录制], [树或截图整路失败], [来稿；公开权限说明；授权清单【待核实】], [不适用；先完成系统授权与会话检查],
))

#demo[
  公开产品名称为 Cua Driver；macOS 上常见形态为原生应用 CuaDriver.app（Rust 实现）。查阅公开文档「How Cua Driver works」（2026-12-05，Asia/Shanghai）可核对：观察侧为无障碍树 + 截图；动作侧默认 `delivery_mode: "background"`，按需 `"foreground"`；平台语义路由写明 macOS Accessibility、Windows UI Automation、Linux AT-SPI；集成面包括 MCP、CLI 与 SDK；macOS TCC 指向辅助功能与屏幕录制。来稿中的计算器 `AXPress` 举例、`agent_display` / `set_window_frame`、`run_steps` / `run_script` 等条目，以作者侧说明为准，未在本环境复测的已在正文标【待核实】或【待实测】。开源口径见上一节 2026-12-05 核对：`trycua/cua` 默认 MIT，但 Cua Spaces、Cua Driver Bench、cua-som、cua-perception 许可不同；Antigravity、Claude Code、Gemini Interactions API 及云端 Codex 服务不是开源软件，不得写成开源客户端。小红书等公开传播不转贴上游仓库 URL。上述能力是否覆盖本书总线五项契约与 Workflow 八环，【待实测】。
]
