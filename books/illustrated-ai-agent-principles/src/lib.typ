// Shared typography and helpers for 图解 AI Agent 原理系列 v0.1

#let ink = rgb("#1F2933")
#let muted = rgb("#52606D")
#let rule = rgb("#9AA5B1")
#let fill = rgb("#F5F7FA")
#let blue = rgb("#4C7BD9")
#let blue-fill = rgb("#EAF2FF")
#let amber = rgb("#C99A06")
#let amber-fill = rgb("#FFFBEA")
#let green = rgb("#3E8E5A")
#let green-fill = rgb("#EEF8F0")

#let font-sans = ("Noto Sans CJK SC", "Noto Sans CJK SC")
#let font-serif = ("Noto Serif CJK SC", "Noto Serif CJK SC")
#let font-mono = ("Noto Sans Mono CJK SC", "DejaVu Sans Mono")

#let fig(name, cap) = {
  figure(
    image("../diagrams/png/" + name + ".png", width: 100%),
    caption: cap,
    supplement: [图],
  )
}

#let note(body) = {
  block(
    width: 100%,
    fill: amber-fill,
    stroke: 0.6pt + amber,
    inset: 9pt,
    radius: 4pt,
    {
      set text(size: 9.5pt, fill: ink)
      set par(first-line-indent: 0pt, justify: true, leading: 0.7em)
      body
    },
  )
}

#let pending(body) = {
  note[*【待核实 / 待实测】* #body]
}

#let kicker(label) = {
  text(size: 9pt, fill: blue, weight: 700, tracking: 0.4pt, label)
  v(0.15em)
}

#let decision-table(rows) = {
  set text(size: 8.2pt)
  set par(first-line-indent: 0pt, justify: false, leading: 0.62em)
  figure(
    table(
      columns: (1.05fr, 1.15fr, 1.1fr, 1.55fr, 1.2fr),
      stroke: 0.4pt + rule,
      fill: (_, y) => if y == 0 { blue-fill } else if calc.odd(y) { fill } else { white },
      inset: (x: 5.5pt, y: 6pt),
      align: left + top,
      table.header(
        [*功能*], [*特性*], [*成本*], [*客观事实依据*], [*适用场景*],
      ),
      ..rows,
    ),
    caption: [架构视角决策表],
    kind: table,
    supplement: [表],
  )
}

#let meta-block(bg, pain, sol) = {
  set par(first-line-indent: 0pt, justify: true, leading: 0.72em)
  block(
    width: 100%,
    fill: fill,
    stroke: 0.5pt + rule,
    inset: 10pt,
    radius: 5pt,
    {
      set text(size: 9.5pt)
      [*背景。* #bg]
      v(0.35em)
      [*痛点。* #pain]
      v(0.35em)
      [*方案。* #sol]
    },
  )
}

#let demo(body) = {
  block(
    width: 100%,
    fill: green-fill,
    stroke: 0.5pt + green,
    inset: 9pt,
    radius: 4pt,
    {
      set text(size: 9.3pt)
      set par(first-line-indent: 0pt, justify: true, leading: 0.7em)
      [*开源对照。* #body]
    },
  )
}

#let code-note(cap, body) = {
  figure(
    {
      set text(font: font-mono, size: 8.2pt)
      set par(first-line-indent: 0pt)
      block(
        width: 100%,
        fill: fill,
        stroke: 0.4pt + rule,
        inset: 8pt,
        radius: 4pt,
        body,
      )
    },
    caption: cap,
    kind: raw,
    supplement: [代码],
  )
}
