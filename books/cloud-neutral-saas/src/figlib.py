#!/usr/bin/env python3
"""Generate the explanatory SVG figures for the cloud-neutral SaaS solution PDF.
All content is taken from the 2026-12-25 whitepaper baseline."""
import html, os, subprocess
from pathlib import Path

OUT = str(Path(__file__).resolve().parent.parent / "figures")
FONT = "Noto Sans CJK SC, Noto Sans CJK, sans-serif"
MONO = "Noto Sans Mono CJK SC, monospace"

NAVY = "#0B3D5C"
INK = "#1A2B3C"
TEAL = "#0E8A7A"
TEAL_D = "#0A6B5E"
MUTED = "#4A6270"
LINE = "#C8DDD9"
PAPER = "#F7FAFC"
CORAL = "#E0604F"
AMBER = "#B7791F"

PAL = {
    "navy":  ("#E8F0F6", "#0B3D5C", "#0B3D5C"),
    "teal":  ("#E3F3F0", "#0E8A7A", "#0A6B5E"),
    "coral": ("#FDECEA", "#E0604F", "#B5432F"),
    "amber": ("#FBF3E2", "#D9A441", "#8A5A12"),
    "slate": ("#EEF2F5", "#8AA0AE", "#3D5563"),
    "white": ("#FFFFFF", "#C8DDD9", "#0B3D5C"),
    "violet":("#EEEAF8", "#7C6BB5", "#4F4187"),
}

def esc(s):
    return html.escape(str(s), quote=True)

class Fig:
    def __init__(self, w, h, title=None, subtitle=None):
        self.w, self.h = w, h
        self.parts = []
        self.defs = [
            '<marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#0B3D5C"/></marker>',
            '<marker id="aht" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#0E8A7A"/></marker>',
            '<marker id="ahc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#E0604F"/></marker>',
            '<marker id="ahm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#6B8290"/></marker>',
            '<pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0 H0 V28" fill="none" stroke="#E3ECEA" stroke-width="1"/></pattern>',
        ]
        self.parts.append(f'<rect width="{w}" height="{h}" fill="{PAPER}"/>')
        self.parts.append(f'<rect width="{w}" height="{h}" fill="url(#grid)"/>')
        self.top = 24
        if title:
            self.parts.append(f'<rect x="36" y="30" width="8" height="34" rx="3" fill="{CORAL}"/>')
            self.text(56, 57, title, 27, NAVY, "bold")
            if subtitle:
                self.text(56, 86, subtitle, 16, MUTED)
                self.top = 104
            else:
                self.top = 80

    def raw(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=16, fill=INK, weight="normal", anchor="start", family=None, spacing=None):
        extra = f' letter-spacing="{spacing}"' if spacing else ""
        self.parts.append(
            f'<text x="{x}" y="{y}" font-family="{family or FONT}" font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}"{extra}>{esc(s)}</text>')

    def lines(self, x, y, arr, size=15, fill=INK, weight="normal", anchor="start", lh=None, family=None):
        lh = lh or size * 1.45
        for i, s in enumerate(arr):
            self.text(x, y + i * lh, s, size, fill, weight, anchor, family)

    def rect(self, x, y, w, h, fill="#FFFFFF", stroke=LINE, sw=1.5, rx=12, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def box(self, x, y, w, h, title, body=None, tone="white", tsize=18, bsize=14.5, rx=12, dash=None,
            align="middle", title_fill=None, bar=False, body_fill=INK, lh=None):
        fill, stroke, tcol = PAL[tone]
        self.rect(x, y, w, h, fill, stroke, 1.8, rx, dash)
        if bar:
            self.parts.append(f'<rect x="{x}" y="{y+10}" width="6" height="{h-20}" rx="3" fill="{stroke}"/>')
        body = body or []
        lh = lh or bsize * 1.45
        total = (tsize * 1.2 if title else 0) + (len(body) * lh if body else 0)
        cy = y + (h - total) / 2
        tx = x + w / 2 if align == "middle" else x + 18
        if title:
            cy += tsize
            if isinstance(title, str):
                title = [title]
            for t in title:
                self.text(tx, cy, t, tsize, title_fill or tcol, "bold", "middle" if align == "middle" else "start")
                cy += tsize * 1.25
            cy -= tsize * 1.25
        if body:
            cy += (bsize * 1.25 if title else bsize)
            for b in body:
                self.text(tx, cy, b, bsize, body_fill, "normal", "middle" if align == "middle" else "start")
                cy += lh

    def group(self, x, y, w, h, label, tone="teal", dash=None, lsize=17):
        fill, stroke, tcol = PAL[tone]
        self.rect(x, y, w, h, fill, stroke, 1.8, 16, dash)
        self.text(x + 18, y + 28, label, lsize, tcol, "bold")

    def arrow(self, pts, color=NAVY, dash=None, sw=2.2, marker=None, both=False):
        marker = marker or {"#0B3D5C": "ah", "#0E8A7A": "aht", "#E0604F": "ahc"}.get(color, "ahm")
        d = "M" + " L".join(f"{x} {y}" for x, y in pts)
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        st = ' marker-start="url(#%s)"' % marker if both else ""
        self.parts.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}"{ds} marker-end="url(#{marker})"{st} stroke-linejoin="round"/>')

    def label(self, x, y, s, size=13.5, fill=NAVY, anchor="middle", bg=True, weight="normal"):
        if bg:
            w = sum(size if ord(c) > 255 else size * 0.58 for c in s) + 12
            x0 = x - w / 2 if anchor == "middle" else (x - 6 if anchor == "start" else x - w + 6)
            self.parts.append(f'<rect x="{x0}" y="{y - size + 1}" width="{w}" height="{size + 8}" rx="4" fill="#F7FAFC" fill-opacity="0.92"/>')
        self.text(x, y, s, size, fill, weight, anchor)

    def pill(self, x, y, s, tone="teal", size=14, h=28, w=None, anchor="start"):
        fill, stroke, tcol = PAL[tone]
        tw = sum(size if ord(c) > 255 else size * 0.58 for c in s) + 24
        w = w or tw
        x0 = x if anchor == "start" else x - w / 2
        self.parts.append(f'<rect x="{x0}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="#FFFFFF" stroke="{stroke}" stroke-width="1.5"/>')
        self.text(x0 + w / 2, y + h / 2 + size * 0.36, s, size, tcol, "bold", "middle")
        return w

    def save(self, name):
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
               f'<defs>{"".join(self.defs)}</defs>{"".join(self.parts)}</svg>')
        p = os.path.join(OUT, name + ".svg")
        open(p, "w").write(svg)
        png = os.path.join(OUT, name + ".png")
        subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                        f"--window-size={self.w},{self.h}", "--force-device-scale-factor=2",
                        f"--screenshot={png}", "file://" + p], check=True, capture_output=True)
        return png
