#import "lib.typ": *


= 待核实与待实测清单

本书把还不能写成既成事实的判断集中列在这里。正文里已经出现过的标记，以本清单为准，后续修订应先核对再撤标。

== 待核实

- Anthropic toolset 的准确版本标识与完整字段，应以官方文档为准，不把未再核对的版本字符串当成唯一标准。
- 各模型对 Browser Use / Computer Use 的支持范围。
- DeepSeek Harness 的 MCP 接入方式、工具 registry、Skills 加载 API、取消与回退接口；根包版本号不得当作已发布锁定版本。
- OpenCode 的公开 npm 包名，以及它是否适合作可嵌入通用内核。
- LangGraph、OpenAI Agents、各厂商文档中的 “team / handoff / supervisor” 与本书 Agent Teams（Lead、独立会话、共享任务清单、总线消息）是否同义。
- `openclaw-multi-session-plugins` 的许可证：README 与 `package.json` 写 MIT，但根目录缺 `LICENSE` 文件。
- MCP TypeScript SDK `examples/server-quickstart/` 的入口文件名，以及 Cloudflare `examples/computer-skills/`、Mastra `examples/durable-agents/` 的内部文件列表（查阅过程中遇到 GitHub API 限流，未全部展开）。
- Vercel AI SDK 示例目录里名为 harness 的工程，与本书 Harness Workflow 的能力边界。

- Google ADK、CrewAI、Pydantic AI、Microsoft Agent Framework 与本书 Harness Workflow 八个环节的完整对应关系。
- Pydantic AI 文档中名为 Harness 的部分，与本书 Workflow 的能力边界。
- OpenAI Agents 的 Python 与 JS SDK 能力是否完全同构。
- Microsoft Agent Framework 是否另有官方 TypeScript 包。
- Claude Agent SDK Python 所捆绑 Claude Code CLI 是否另受产品条款约束。
- CrewAI 在 PyPI 上的许可证字段为空，本文以仓库 LICENSE 为准，发布页元数据仍【待核实】。
- Google ADK 是否提供桌面 / 浏览器挂载，以及记忆、审批的官方示例完整程度。
- npm 上仍能安装的 `llamaindex` 与已归档的 LlamaIndexTS 仓库之间，后续是否还会有替代的官方 TS 方案。

== 待实测

- 本文列出的全部官方示例，均未在本环境安装依赖并跑通。
- xworkmate-remote-desktop 是否已对齐官方 computer toolset 的新语义（成员工具、批量、区域放大）。
- 批量动作（含序篇被裁断的「移动 + 等待」）的完整结论。
- 自研是否已实现 zoom / 区域放大。
- 各开源内核是否具备与本书一致的登记、权限闸门、取消、验证和回退，而不仅仅是工具循环。
- 多会话隔离插件与 LangGraph 跨线程持久化，是否足以防止第 8 章所说的踩踏。

== 有意不写入正文的内容

- 内部主机名、集群端点、Vault 路径、完整 TraceId 或任何密钥。
- 未核对许可证的「开源内核」头衔。
- 电子书编号、发行渠道或对 ebooks 仓库的修改。
- 把 Agent Harness 写成 Harness.io，或把 Agent Teams 写成 Microsoft Teams。

== Cua Driver 专题（v0.1.3 增补，v0.1.4 写入开源口径）

- Windows UIA / Linux AT-SPI 的完整平台矩阵与边界【待核实】
- `since: "latest"`、`ui_tree_revision` 等字段名与公开契约是否逐字一致【待核实】
- `launch_app` 抑制前台抢占的跨平台行为【待实测】
- `agent_display` / `set_window_frame` 虚拟显示器能力与当前公开文档口径【待核实】
- 部分 Electron 等框架必须 `delivery_mode: "foreground"` 的条件【待实测】
- `run_steps` / `run_script` 参数面、失败语义与总线五项契约覆盖【待实测】
- 与 Antigravity、Gemini Interactions API、Claude Code、Codex 的实际联调与兼容矩阵【待核实】（2026-12-05 已核清开源属性：Antigravity 为 Google 专有产品；Claude Code 为 All rights reserved 商业条款；Codex CLI 为 Apache-2.0，模型与云端服务不是开源；Gemini Interactions API 为托管接口，不是开源项目）
- Cua Spaces、Cua Driver Bench（FSL-1.1-MIT）、cua-som（AGPL-3.0-or-later）、cua-perception（非 MIT）的使用边界，不作法律意见
- Browser Use 专题 2026-12-05 增补的 Chrome DevTools MCP、Stagehand 等，未在本环境逐项跑通，总线契约覆盖【待实测】
- 作者侧计算器 `AXPress` 举例未在本书环境复测
- macOS / Windows / Linux 授权与会话拒止码完整清单【待核实】
- 是否覆盖本书总线五项契约与 Workflow 八环【待实测】

