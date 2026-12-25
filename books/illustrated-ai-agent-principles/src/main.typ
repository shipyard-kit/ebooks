#import "lib.typ": *

#set document(
  title: "图解 AI Agent 原理系列",
  author: "Haitao Pan / XWork Technologies LLC",
  keywords: ("AI Agent", "插件总线", "Harness Workflow", "图解"),
  date: datetime(year: 2026, month: 12, day: 5),
)

#set page(
  paper: "a4",
  margin: (top: 22mm, bottom: 26mm, left: 20mm, right: 20mm),
  numbering: none,
  header: none,
  footer: none,
)

#set text(
  font: font-sans,
  size: 10.5pt,
  lang: "zh",
  region: "cn",
  fill: ink,
  hyphenate: false,
)

#set par(justify: true, leading: 0.82em, first-line-indent: 2em, spacing: 0.82em)
#set heading(numbering: none)
#set figure(gap: 10pt)
#show figure.caption: set text(size: 8.8pt, fill: muted)
#show figure.caption: set par(first-line-indent: 0pt, justify: true, leading: 0.65em)
#show figure: set par(first-line-indent: 0pt)
#show raw: set text(font: font-mono, size: 8.2pt)
#show raw.where(block: true): set par(first-line-indent: 0pt, leading: 0.62em)
#show link: set text(fill: blue)
#show heading: set par(first-line-indent: 0pt, justify: false)
#show heading: set text(font: font-sans, fill: ink, weight: 700)

#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  v(0.4em)
  block(
    width: 100%,
    below: 1.1em,
    {
      rect(width: 18pt, height: 5pt, fill: blue, stroke: none)
      v(0.35em)
      set text(size: 18pt, weight: 700)
      it.body
    },
  )
}

#show heading.where(level: 2): it => {
  v(0.55em)
  block({
    set text(size: 13pt, weight: 700)
    it
  })
  v(0.2em)
}

#set list(indent: 1.2em, tight: true)
#set enum(indent: 1.2em, tight: true)
#show list: set par(first-line-indent: 0pt)
#show enum: set par(first-line-indent: 0pt)
#show table: set par(first-line-indent: 0pt)

// -------------------- Cover --------------------
#page(
  margin: (top: 28mm, bottom: 24mm, left: 24mm, right: 24mm),
  {
    set par(first-line-indent: 0pt, justify: false)
    align(left)[
      #text(size: 11pt, fill: blue, weight: 700, tracking: 1.2pt)[ILLUSTRATED SERIES]
      #v(2.2em)
      #text(size: 32pt, weight: 700, fill: ink)[图解 AI Agent 原理系列]
      #v(0.9em)
      #rect(width: 42pt, height: 5pt, fill: blue, stroke: none)
      #v(1.0em)
      #text(size: 16pt, fill: muted, weight: 700)[第一版 · 含开源参考]
      #v(0.45em)
      #text(size: 12.5pt, fill: muted)[版本 v0.1.4]
    ]
    v(1.8em)
    block(
      width: 100%,
      fill: blue-fill,
      stroke: 0.6pt + blue,
      inset: 14pt,
      radius: 6pt,
      {
        set text(size: 11pt, fill: ink)
        set par(leading: 0.85em, justify: true)
        [主线：插件总线就是一切。MCP、Skills、运行时 plugin、Computer-Use 是同一条总线上的挂载形态；桌面、浏览器、API、记忆、审批、Teams 调度是挂上去的能力；Harness Workflow 负责编排。]
      },
    )
    v(1fr)
    grid(
      columns: (1fr, 1fr),
      column-gutter: 16pt,
      row-gutter: 8pt,
      [
        #set text(size: 10.5pt)
        #text(fill: muted, size: 9pt)[作者]\
        Haitao Pan\
        XWork Technologies LLC
      ],
      [
        #set text(size: 10.5pt)
        #text(fill: muted, size: 9pt)[成稿日期]\
        2026 年 12 月 5 日\
        Asia/Shanghai（UTC+8）
      ],
    )
    v(1.2em)
    set text(size: 8.5pt, fill: muted)
    set par(justify: true, leading: 0.7em)
    [本稿为 v0.1.4：在 v0.1.3 之上，写入 2026 年 12 月 5 日已核实的开源口径调研。Cua Driver 专题区分开源与非开源客户端及许可例外；Browser Use 专题补充同类开源浏览器驱动的许可与对比。不占第 3 章、也不是第 11 章，不重编第 1–10 章编号，也不改主线。尚未发布，未改电子书仓库，未分配电子书编号。开源引用供对照，不构成官方背书、流行度排名或版本锁定。]
  },
)

// -------------------- Colophon / TOC --------------------
#set page(
  numbering: "1",
  header: context {
    let cur = counter(page).get().first()
    if cur > 1 {
      set text(size: 8.5pt, fill: muted)
      set par(first-line-indent: 0pt)
      grid(
        columns: (1fr, 1fr),
        [图解 AI Agent 原理系列 · v0.1.4],
        align(right)[Haitao Pan / XWork Technologies LLC],
      )
      v(-0.3em)
      line(length: 100%, stroke: 0.4pt + rule)
    }
  },
  footer: context {
    set text(size: 8.5pt, fill: muted)
    set par(first-line-indent: 0pt)
    line(length: 100%, stroke: 0.4pt + rule)
    v(0.3em)
    align(center, counter(page).display())
  },
)

#counter(page).update(1)

#heading(level: 1, outlined: false)[目录]

#set par(first-line-indent: 0pt, leading: 0.7em, spacing: 0.38em, justify: false)
#show outline.entry: set text(size: 9.6pt)
#show outline.entry: set block(spacing: 0.38em)
#outline(title: none, indent: 1.1em, depth: 2)

#set par(justify: true, leading: 0.82em, first-line-indent: 2em, spacing: 0.88em)
#show table: set par(justify: false, first-line-indent: 0pt, leading: 0.62em, spacing: 0.4em)

#include "front.typ"
#include "ch00-opening.typ"
#include "ch00-prologue.typ"
#include "ch-special-cua-driver.typ"
#include "ch01.typ"
#include "ch02.typ"
#include "ch-special-browser-use.typ"
#include "ch04.typ"
#include "ch05.typ"
#include "ch06.typ"
#include "ch07.typ"
#include "ch08.typ"
#include "ch09.typ"
#include "ch10.typ"
#include "ch-kernels.typ"
#include "ch-stack.typ"
#include "ch-selection.typ"
#include "ch-demos.typ"
#include "ch-pending.typ"
