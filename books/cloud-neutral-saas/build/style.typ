// 云中立 SaaS 平台架构与演进 · 图文解决方案
#let ink = rgb("#1d2b3a")
#let teal = rgb("#0f766e")
#let teal-dark = rgb("#0b5a54")
#let muted = rgb("#5b6b7a")
#let rule = rgb("#d6dee4")
#let paper = rgb("#f6f7f5")
#let grid-c = rgb("#e3e8ea")
#let accent = rgb("#e2624f")

#let sans = ("Noto Sans CJK SC", "Noto Sans")
#let serif = ("Noto Serif CJK SC", "Noto Serif")
#let mono = ("DejaVu Sans Mono", "Noto Sans Mono CJK SC")

// #set document(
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

