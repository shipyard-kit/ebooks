// Shared theme for booklet 4. Do not import from sibling booklets.
#let navy = rgb("#0B2D54")
#let navy-2 = rgb("#15416E")
#let teal = rgb("#0E7A7A")
#let teal-deep = rgb("#0A5C5C")
#let sand = rgb("#F4F1EA")
#let paper = rgb("#FBFBFA")
#let card = rgb("#FFFFFF")
#let ink = rgb("#1C232B")
#let muted = rgb("#5A6570")
#let line = rgb("#C5D0D6")
#let soft-navy = rgb("#E7EEF5")
#let soft-teal = rgb("#E4F3F2")
#let warn = rgb("#8A3B24")
#let soft-warn = rgb("#F8EBE6")
#let ok = rgb("#1E6B4F")
#let soft-ok = rgb("#E7F4EE")

#let tag(body, fill: teal, fg: white) = box(
  fill: fill,
  inset: (x: 6pt, y: 2pt),
  radius: 2pt,
  text(size: 7.5pt, weight: 700, fill: fg, tracking: 0.4pt, body),
)

#let callout(title, body, fill: soft-teal, stroke: teal) = block(
  width: 100%,
  fill: fill,
  stroke: (left: 3pt + stroke),
  inset: (x: 10pt, y: 8pt),
  breakable: true,
  {
    text(weight: 700, fill: stroke, size: 9.5pt, title)
    v(4pt, weak: true)
    body
  },
)

#let note-fact(body) = callout([事实（仓库材料）], body, fill: soft-navy, stroke: navy)
#let note-official(body) = callout([官方能力（已核对）], body, fill: soft-teal, stroke: teal)
#let note-advice(body) = callout([设计建议（非现网结论）], body, fill: rgb("#F3F0E7"), stroke: rgb("#8A6D2F"))
#let note-pending(body) = callout([待验证 / 资料不足], body, fill: soft-warn, stroke: warn)
