#import "style.typ": *
#set document(
  title: "云中立 SaaS 平台架构与演进 · 图文解决方案",
  author: "Haitao Pan",
  description: "借鉴 WordPress Core 与 DeepSeek DSH「一切皆为插件」的内核扩展架构，用共享控制面、可组合的产品模块和分级租户隔离支撑 XConnect、XConnect-Zero 与 XWorkMate，说明开通、计量、迁移和扩展的决策依据。",
  keywords: ("解决方案", "云中立", "SaaS", "Shipyard", "Core API v1", "多租户"),
)

#let grid-bg = {
  let step = 18pt
  for x in range(0, 34) {
    place(top + left, dx: x * step, line(start: (0pt, 0pt), end: (0pt, 842pt), stroke: 0.4pt + grid-c))
  }
  for y in range(0, 48) {
    place(top + left, dy: y * step, line(start: (0pt, 0pt), end: (595.3pt, 0pt), stroke: 0.4pt + grid-c))
  }
}

#let pill(label) = box(
  stroke: 0.8pt + teal,
  radius: 20pt,
  inset: (x: 9pt, y: 4.5pt),
  fill: rgb("#ffffff").transparentize(25%),
  text(size: 8.6pt, fill: teal-dark, weight: "medium", label),
)

// ---------- 封面 ----------
#page(paper: "a4", margin: 0pt, fill: paper, header: none, footer: none)[
  #grid-bg
  #place(bottom + left, rect(width: 100%, height: 9pt, fill: teal))
  #place(top + right, dx: -46pt, dy: 44pt, image("assets/logo.png", width: 92pt))
  // 封面改为自上而下的流式排布。标题块里的 #v 会切开段落，默认段落间距约 1.2em，
  // 在 36pt 标题上会额外撑出约 86pt，把副标题压到简介第一行上。这里关掉段落间距，
  // 各块之间只用显式 #v，避免再按固定坐标叠放。
  #pad(top: 58pt, left: 52pt, right: 48pt, bottom: 42pt)[
    #block(width: 100%, height: 100%)[
      #set par(spacing: 0pt)
      #text(font: sans, size: 9.5pt, fill: teal, weight: "bold", tracking: 0.6pt)[解决方案 · 云中立 SaaS 平台]
      #v(72pt)
      #text(font: sans, size: 36pt, weight: "bold", fill: ink)[云中立 SaaS 平台]
      #v(16pt)
      #text(font: sans, size: 36pt, weight: "bold", fill: teal)[架构与演进]
      #v(20pt)
      #text(font: sans, size: 13pt, fill: muted)[图文解决方案 · 基线 v2026.12.25]
      #v(26pt)
      #block(width: 470pt)[
        #set text(font: sans, size: 11pt, fill: ink)
        #set par(leading: 0.85em, spacing: 0pt, justify: true)
        借鉴 WordPress Core 与 DeepSeek DSH「一切皆为插件」的内核扩展架构，用共享控制面、可组合的产品模块和分级租户隔离支撑 XConnect、XConnect-Zero 与 XWorkMate，说明开通、计量、迁移和扩展的决策依据。
      ]
      #v(22pt)
      #stack(dir: ltr, spacing: 7pt,
        pill[共享控制面], pill[Core API v1 四组契约], pill[Pool / Bridge / Silo 隔离], pill[Cloud Run Mode A],
      )
      #v(28pt)
      #block(width: 470pt, stroke: 0.8pt + rgb("#cfd8dc"), radius: 6pt, inset: (x: 18pt, y: 15pt), fill: rgb("#ffffff").transparentize(20%))[
        #text(font: sans, size: 10.5pt, weight: "bold", fill: ink)[本册你会带走什么]
        #v(6pt)
        #set text(font: sans, size: 9.6pt, fill: ink)
        #set par(leading: 0.75em, spacing: 0pt)
        #grid(columns: (14pt, 1fr), row-gutter: 7pt,
          text(fill: teal, weight: "bold")[1.], [一张共享控制面与产品应用面的职责划分图，以及内核只固定的四类契约],
          text(fill: teal, weight: "bold")[2.], [Core API v1 四组 16 端点、三层调用面隔离与 P0–P2 落地状态],
          text(fill: teal, weight: "bold")[3.], [Pool / Bridge / Silo 隔离决策表，以及开通、变更和撤销的收敛步骤],
          text(fill: teal, weight: "bold")[4.], [Shipyard 社区版组件代号、部署形态与 Cloud Run Mode A 卸载路径],
          text(fill: teal, weight: "bold")[5.], [三个产品验证共享边界的方法、渐进实施顺序与 2026-12-25 运行证据],
        )
      ]
      #v(1fr)
      #text(font: sans, size: 9pt, fill: muted)[署名]
      #h(4pt)
      #text(font: sans, size: 11pt, weight: "bold", fill: ink)[Haitao Pan · XWork Technologies LLC 解决方案支持]
      #v(6pt)
      #text(font: sans, size: 8.8pt, fill: muted)[基线 v2026.12.25 · 2026-12-25（Asia/Shanghai）]
      #v(6pt)
      #text(font: sans, size: 8.8pt, fill: teal-dark, weight: "medium")[License: Apache 2.0 + MITNC-1.0 (NO CLAUDE) 附加协议]
    ]
  ]
]

// ---------- 正文页面样式 ----------
#set page(
  paper: "a4",
  margin: (top: 62pt, bottom: 56pt, left: 50pt, right: 50pt),
  header: context {
    let pg = counter(page).get().first()
    if pg <= 1 { return }
    set text(font: sans, size: 8pt, fill: muted)
    grid(columns: (1fr, auto),
      [云中立 SaaS 平台架构与演进 · 图文解决方案],
      [基线 v2026.12.25],
    )
    v(-4pt)
    line(length: 100%, stroke: 0.5pt + rule)
  },
  footer: context {
    let pg = counter(page).get().first()
    set text(font: sans, size: 8pt, fill: muted)
    line(length: 100%, stroke: 0.5pt + rule)
    v(3pt)
    grid(columns: (1fr, auto),
      [Haitao Pan · XWork Technologies LLC 解决方案支持],
      [#pg / #counter(page).final().first()],
    )
  },
)
#set text(font: sans, size: 9.6pt, fill: ink, lang: "zh", region: "cn")
#set par(justify: true, leading: 0.78em, spacing: 0.95em)
#show link: it => text(fill: teal-dark, it)

#show heading.where(level: 1): it => block(above: 0pt, below: 12pt)[
  #text(font: sans, size: 20pt, weight: "bold", fill: ink, it.body)
  #v(2pt)
  #line(length: 100%, stroke: 1.6pt + teal)
]
#show heading.where(level: 2): it => block(above: 15pt, below: 8pt, sticky: true)[
  #text(font: sans, size: 13pt, weight: "bold", fill: teal-dark, it.body)
]
#show heading.where(level: 3): it => block(above: 12pt, below: 6pt, sticky: true)[
  #text(font: sans, size: 11pt, weight: "bold", fill: ink, it.body)
]

#let chapter-head(n, title) = {
  block(above: 24pt, below: 10pt, breakable: false, sticky: true)[
    #box(fill: teal, radius: 3pt, inset: (x: 7pt, y: 3pt), text(font: sans, size: 8.5pt, fill: white, weight: "bold")[第 #n 章])
    #v(5pt)
    #heading(level: 1, title)
  ]
}

#show raw.where(block: false): it => box(
  fill: rgb("#eef2f4"), radius: 2pt, inset: (x: 2.5pt, y: 0pt), outset: (y: 2pt),
  text(font: mono, size: 0.86em, fill: rgb("#1f3a4d"), it.text.replace("/", "/" + "\u{200b}").replace("_", "_" + "\u{200b}").replace(".", "." + "\u{200b}")),
)

#let codeblock(code, lang) = block(width: 100%, fill: rgb("#f3f6f7"), stroke: 0.5pt + rule, radius: 3pt, inset: (x: 10pt, y: 8pt), breakable: false)[
  #set text(font: mono, size: 8pt)
  #raw(block: true, code)
]
#let treeblock(code) = block(width: 100%, fill: rgb("#f3f6f7"), stroke: 0.5pt + rule, radius: 3pt, inset: (x: 10pt, y: 8pt), breakable: false)[
  #set text(font: mono, size: 7.6pt)
  #raw(block: true, code)
]

#set table(
  stroke: 0.5pt + rgb("#d3dce1"),
  inset: (x: 5pt, y: 4.2pt),
  fill: (_, y) => if y == 0 { rgb("#e6f0ee") } else if calc.odd(y) { rgb("#fafbfb") } else { white },
)
#show table.cell.where(y: 0): set text(weight: "bold", fill: teal-dark)
// 表格单元格左对齐，避免窄列中中英文混排被两端对齐拉开成大空隙。
#show table.cell: set par(justify: false)

#let quote-box(body) = block(width: 100%, fill: rgb("#fbf6ea"), stroke: (left: 2.5pt + rgb("#d9a441")), inset: (x: 10pt, y: 8pt), radius: (right: 3pt), above: 10pt, below: 10pt)[
  #set text(size: 9pt)
  #body
]

#let bullet(body) = block(above: 4pt, below: 4pt)[
  #grid(columns: (12pt, 1fr), text(fill: teal)[•], body)
]
#let sub-bullet(body) = block(above: 3pt, below: 3pt, inset: (left: 16pt))[
  #grid(columns: (12pt, 1fr), text(fill: muted)[–], body)
]
#let numitem(n, depth, body) = block(above: 4pt, below: 4pt, inset: (left: if depth > 0 { 16pt } else { 0pt }))[
  #grid(columns: (16pt, 1fr), text(fill: teal-dark, weight: "bold")[#n.], body)
]

#let figure-img(path, num, caption) = block(width: 100%, above: 12pt, below: 12pt, breakable: false)[
  #align(center, layout(size => {
    let full = measure(image(path, width: size.width))
    if full.height > 255pt {
      image(path, height: 255pt, fit: "contain")
    } else {
      image(path, width: size.width, height: auto)
    }
  }))
  #v(4pt)
  #align(center, text(font: sans, size: 8.3pt, fill: muted)[图 #num　#caption])
]

#let logo-pair(num) = block(width: 100%, above: 12pt, below: 12pt, breakable: false)[
  #grid(columns: (0.32fr, 0.68fr), column-gutter: 12pt, align: horizon,
    align(center, image("../figures/shipyard-logo-svg.png", width: 100%)),
    align(center, image("../figures/shipyard-overview.png", width: 100%)),
  )
  #v(4pt)
  #align(center, text(font: sans, size: 8.3pt, fill: muted)[图 #num　设计源文件与 Logo：Shipyard Logo（左）与 Shipyard 云中立 SaaS 开源框架总览（右）])
]

#let license-box(body) = block(width: 100%, fill: rgb("#eef5f4"), stroke: (left: 2.5pt + teal), inset: (x: 12pt, y: 9pt), radius: (right: 4pt), above: 8pt, below: 8pt, breakable: false)[
  #set text(size: 9pt)
  #set par(leading: 0.72em, spacing: 0.55em)
  #body
]

// ---------- 第 2 页：版本与声明 ----------
#heading(level: 1, outlined: false)[版本与声明] <front-version>

#let meta-row(k, v) = (text(weight: "bold", fill: teal-dark, k), v)
#block(width: 100%)[
  #set text(size: 9.4pt)
  #grid(columns: (92pt, 1fr), row-gutter: 8pt, column-gutter: 8pt,
    ..meta-row([系列], [解决方案]),
    ..meta-row([本册], [云中立 SaaS 平台架构与演进 · 图文解决方案]),
    ..meta-row([基线], [v2026.12.25（源稿 updated 2026-12-25，status: published-baseline）]),
    ..meta-row([源稿日期], [2026-12-04 初稿，2026-12-25 更新]),
    ..meta-row([署名], [Haitao Pan · XWork Technologies LLC 解决方案支持]),
    ..meta-row([源稿], [《云中立 SaaS 平台架构与演进白皮书》，#link("https://github.com/shipyard-kit/knowledge/blob/main/docs/reference/cloud-neutral-saas-architecture-whitepaper.zh.md")[shipyard-kit/knowledge · docs/reference/cloud-neutral-saas-architecture-whitepaper.zh.md]]),
    ..meta-row([许可], [Apache 2.0 + 选用部分 MITNC-1.0（NO CLAUDE）附加协议]),
  )
]

#license-box[
  #text(weight: "bold", fill: teal-dark)[Apache 2.0 + 选用部分 MITNC-1.0（NO CLAUDE）附加协议]
  #linebreak()
  本册主协议采用 Apache 2.0，并选用部分 MITNC-1.0（NO CLAUDE）附加协议。
  #linebreak()
  人类的知识源于共享与思想的碰撞，极端的商业行为是逆时代的。鼓励 NO CLAUDE（商业服务与开源并不冲突）。
  #linebreak()
  只要能获得本文档，即享有完整阅读的权利（CN 大陆自媒体平台因平台环境无法直接分享的除外）。
]

#v(4pt)
#quote-box[
  #text(weight: "bold")[使用说明]
  #linebreak()
  本册依据 2026-12-25 基线白皮书整理为图文解决方案读本，正文保留原文的实质章节、表格、代码示例和链接。配图用于说明架构关系，图中文字与正文不一致时以正文为准。文中的 YAML 示例表达目标契约，不代表已在本次制作中执行。涉及版本、落地状态和运行数据的表述，均以源稿记录的日期和提交为准；实施前须用当时的仓库提交和官方文档再次核对。
]

本文件仅供方案沟通与实施准备，不构成对任何云账户或生产环境的操作授权。源稿中的相对链接已改为 shipyard-kit/knowledge 仓库 main 分支下的对应路径；源稿注明仓库中不存在的「四域入口计划」链接保留为纯文本。

#v(6pt)
#text(weight: "bold", fill: teal-dark)[本册配图]
#v(2pt)
#block(width: 100%)[
#set text(size: 8.4pt)
#table(
  columns: (34pt, 1fr, 1.25fr),
  table.header([图号], [配图], [所在章节]),
  [1], [一个控制面，多种产品运行方式], [共享 SaaS 内核的边界],
  [2], [内核只固定四类契约], [共享 SaaS 内核的边界],
  [3], [Core API v1：严格四组端点], [共享 SaaS 内核的边界],
  [4], [三层调用面隔离], [共享 SaaS 内核的边界],
  [5], [Core API v1 P0–P2 与渐进实施顺序], [共享 SaaS 内核的边界],
  [6], [同一用户在三个租户中如何使用产品], [共享 SaaS 内核的边界],
  [7], [开通、变更和撤销如何收敛], [共享 SaaS 内核的边界],
  [8], [共享优先，按能力选择隔离强度], [共享 SaaS 内核的边界],
  [9], [Shipyard 架构逻辑图], [目标架构],
  [10], [Shipyard 技术选型层次图], [目标架构],
  [11], [设计源文件与 Logo], [目标架构],
  [12], [产品入口与服务调用关系], [目标架构],
  [13], [Portal 与 Accounts 目标架构分层图], [现代 SaaS 核心技术栈],
  [14], [部署形态与 Cloud Run Mode A], [现代 SaaS 核心技术栈],
  [15], [从推广到收款的示范旅程], [可复用的多租户 SaaS 建站模板],
  [16], [三个产品如何验证共享边界], [三个产品如何验证共享边界],
  [17], [Vibe Coding 工程质量门禁与架构约束工作流], [代码分析、代码质量与架构约束工作流],
)
]

#pagebreak()

// ---------- 第 3 页：适合谁、你能带走什么 ----------
#heading(level: 1, outlined: false)[适合谁、你能带走什么] <front-audience>

#heading(level: 2, outlined: false)[适合谁]
本册面向准备用一套控制服务运营多个产品站和多端 App 的个人开发者与小团队，包括：
#bullet[负责产品站、账户与订阅交付的开发者，需要判断哪些规则进入共享内核、哪些留在产品模块。]
#bullet[负责部署与运维的维护者，需要在本地、单 VPS、K3s 与云边缘混合之间选择部署形态，并规划迁移与回退。]
#bullet[评估多租户隔离、权益归属和计量方式的架构评审者。]
#bullet[计划接入资料源、连接器或自托管方案的集成团队。]

#heading(level: 2, outlined: false)[你能带走什么]
#bullet[2026-12-25 基线白皮书的完整正文，覆盖开放的 AI 工作空间、共享内核边界、Core API v1、目标架构、Shipyard 社区版、三个产品验证、渐进实施、长期演进与实现证据。]
#bullet[17 组配图：架构逻辑、技术分层、控制面与应用面、四类契约、Core API v1 端点、三层调用面、隔离模式、租户使用、开通收敛、部署形态、推广到收款、三产品边界，以及 Vibe Coding 工程质量门禁与架构约束工作流等。]
#bullet[代码分析、代码质量与架构约束工作流：以「Vibe Coding 不是『意念编程』，一切都要用工程质量约束」为主线，说明 Layer 1 质量门禁、Layer 2 架构约束棘轮、reusable-static-audit.yml 只读底座、weekly-static-audit.yml 周度巡检与 PG DBA 审计如何组成 Agent Teams 治理闭环。]
#bullet[可直接用于评审的决策表：隔离模式选择依据、模块职责与扩展边界、放行条件、架构信号与拆分依据。]
#bullet[XConnect 产品 Profile 与部署环境绑定的 YAML 示例，以及统一错误信封的 JSON 示例。]
#bullet[正文中的来源链接，可回到 shipyard-kit 仓库的源码、PR 与相关白皮书核对。]

#heading(level: 2, outlined: false)[阅读权利]
#license-box[
  只要能获得本文档，即享有完整阅读的权利（CN 大陆自媒体平台因平台环境无法直接分享的除外）。本册主协议采用 Apache 2.0，并选用部分 MITNC-1.0（NO CLAUDE）附加协议：人类的知识源于共享与思想的碰撞，鼓励共享与交流。
]

#heading(level: 2, outlined: false)[阅读建议]
先读「导读」和「共享 SaaS 内核的边界」，建立控制面、契约与隔离的整体认识；再按需要查阅「目标架构」「Shipyard 社区版」和各能力章节；落地前对照「渐进实施顺序」「长期演进与拆分决策」和「实现与历史运行证据」。

#pagebreak()

// ---------- 目录 ----------
#heading(level: 1, outlined: false)[目录] <front-toc>
#show outline.entry.where(level: 1): it => {
  v(7pt)
  strong(it)
}
#outline(title: none, depth: 2, indent: 1.2em)
#v(10pt)
#text(size: 8.3pt, fill: muted)[目录条目可点击跳转，页码由排版引擎按最终页面填写。]

#pagebreak()

// ---------- 正文 ----------
#include "body.typ"

// ---------- 版权与使用说明 ----------
#pagebreak()
#heading(level: 1, outlined: false)[版权与使用说明] <back-copyright>

#grid(columns: (92pt, 1fr), row-gutter: 8pt, column-gutter: 8pt,
  ..meta-row([本册], [云中立 SaaS 平台架构与演进 · 图文解决方案]),
  ..meta-row([系列], [解决方案]),
  ..meta-row([基线], [v2026.12.25]),
  ..meta-row([署名], [Haitao Pan · XWork Technologies LLC 解决方案支持]),
  ..meta-row([许可], [Apache 2.0 + 选用部分 MITNC-1.0（NO CLAUDE）附加协议]),
)

#v(8pt)
#heading(level: 2, outlined: false)[版权]
本册文字依据《云中立 SaaS 平台架构与演进白皮书》（2026-12-25 基线）整理，配图为本册制作的架构示意图及 Shipyard 设计源文件。版权归 Haitao Pan · XWork Technologies LLC 所有。读者可将本册用于自身的方案设计与实施准备。

#heading(level: 2, outlined: false)[Apache 2.0 + 选用部分 MITNC-1.0（NO CLAUDE）附加协议]
#license-box[
  本册主协议采用 Apache 2.0，并选用部分 MITNC-1.0（NO CLAUDE）附加协议，与前文「版本与声明」一致。
  #linebreak()
  人类的知识源于共享与思想的碰撞，极端的商业行为是逆时代的。鼓励 NO CLAUDE（商业服务与开源并不冲突）。
  #linebreak()
  只要能获得本文档，即享有完整阅读的权利（CN 大陆自媒体平台因平台环境无法直接分享的除外）。
]

#heading(level: 2, outlined: false)[第三方内容与开源许可]
正文引用的 WordPress、DeepSeek DSH 等资料归各自权利人所有。Shipyard 各仓库的许可情况以正文「开源 · 明确可复用范围和维护责任」一节记录的 2026-12-23 核对结果为准，具体发布包仍须按所含依赖单独核对。

#heading(level: 2, outlined: false)[使用限制]
本册中的状态、数据和链接以 2026-12-25 基线为准，后续变更以仓库和线上记录为准。示例配置仅用于说明契约结构。本册不构成对任何云账户或生产环境的操作授权。
