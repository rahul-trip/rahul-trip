"""Draws the README's pictures in assets/: each one wide and narrow, light and dark.

GitHub shows an SVG as an image, where web fonts do not load, so the text is drawn as outlines.

    uv run --with fonttools --with brotli python scripts/draw.py <folder with the site's .woff2 fonts>
"""

import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTS = Path(sys.argv[1])
OUT = Path(__file__).parent.parent / "assets"

THEMES = {
    "light": dict(bg="#f6f2ea", card="#fffdf8", line="#ddd6c8", text="#1c1a17", muted="#5f594e", accent="#b4472a",
                  run=("#e4dfd3", "#3a352c"), retrieve=("#dde2ea", "#36445c"), tool=("#f3dcd2", "#94371f"),
                  respond=("#d7e6da", "#1d6240")),
    "dark": dict(bg="#171512", card="#1f1c18", line="#3a352e", text="#f4efe6", muted="#b5ad9f", accent="#e2714f",
                 run=("#35302a", "#e6dfd2"), retrieve=("#2a303d", "#bcc8e2"), tool=("#43291f", "#f2a98f"),
                 respond=("#20352a", "#93d8b1")),
}


class Face:
    def __init__(self, name: str) -> None:
        font = TTFont(next(FONTS.glob(f"font-{name}-normal-latin-*.woff2")))
        self.glyphs, self.cmap, self.upm = font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm

    def width(self, text: str, size: float, track: float = 0) -> float:
        return sum(self.glyphs[self.cmap[ord(c)]].width * size / self.upm + track for c in text)

    def draw(self, text: str, x: float, y: float, size: float, fill: str, track: float = 0) -> str:
        pen, scale = SVGPathPen(self.glyphs, lambda v: f"{v:.1f}".rstrip("0").rstrip(".")), size / self.upm
        for c in text:
            glyph = self.glyphs[self.cmap[ord(c)]]
            glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
            x += glyph.width * scale + track
        return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


SERIF, SANS, SEMI, MONO = Face("display-400"), Face("body-400"), Face("body-600"), Face("mono-500")


def box(x, y, w, h, r, fill, stroke=None, width=1) -> str:
    line = f' stroke="{stroke}" stroke-width="{width}"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{line}/>'


def chip(t, kind, x, y) -> tuple[str, float]:
    back, ink = t[kind]
    w = MONO.width(kind, 11) + 14
    return box(x, y - 14, round(w, 1), 20, 5, back) + MONO.draw(kind, x + 7, y, 11, ink), w


def save(name, size, theme, w, h, body) -> None:
    t = THEMES[theme]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
           + box(0.5, 0.5, w - 1, h - 1, 14, t["bg"], t["line"]) + "".join(body) + "</svg>\n")
    (OUT / f"{name}-{size}-{theme}.svg").write_text(svg)


HEADLINE = ["I design LLM platforms", "and agent systems, and", "take them to production."]
STEPS = [
    ("retrieve", "experience", "10+ years in software and data"),
    ("tool", "merged_upstream", "LangChain 14 · Pebblo 16 · CORTX 85"),
    ("tool", "shipped_systems", "agents, RAG, NL-to-SQL, self-hosted LLMs"),
    ("tool", "outbound", "my product, in invite-only alpha"),
    ("respond", "contact", "open to remote architect roles, advisory"),
]


def run_tree(t, x, y, w) -> list[str]:
    """The profile as one agent run: a root, then each step with what it returned."""
    out = [box(x, y, w, 342, 10, t["card"], t["line"])]
    c, cw = chip(t, "run", x + 20, y + 35)
    out += [c, MONO.draw("hire_rahul_tripathi", x + 20 + cw + 10, y + 35, 13.5, t["text"])]
    stem, top = x + 29, y + 49
    last = y + 80 + 54 * (len(STEPS) - 1) - 4
    out.append(f'<path d="M{stem} {top}V{last}" stroke="{t["line"]}" stroke-width="1.5" fill="none"/>')
    for i, (kind, name, result) in enumerate(STEPS):
        sy = y + 80 + 54 * i
        out.append(f'<path d="M{stem} {sy - 4}h15" stroke="{t["line"]}" stroke-width="1.5" fill="none"/>')
        c, cw = chip(t, kind, x + 50, sy)
        out += [c, MONO.draw(name, x + 50 + cw + 9, sy, 13, t["text"]), SANS.draw(result, x + 50, sy + 23, 13.5, t["muted"])]
        assert x + 50 + SANS.width(result, 13.5) < x + w - 10, result
    return out


def header(theme) -> None:
    t = THEMES[theme]
    body = [MONO.draw("GENERATIVE AI ARCHITECT", 40, 66, 12, t["accent"], 1.4), SERIF.draw("Rahul Tripathi", 38, 124, 50, t["text"], -0.6)]
    body += [SERIF.draw(line, 40, 182 + 33 * i, 25, t["text"]) for i, line in enumerate(HEADLINE)]
    body += [SANS.draw("Contributor to LangChain and Pebblo.", 40, 296, 15, t["muted"]), SANS.draw("Past maintainer of Seagate cortx-utils.", 40, 319, 15, t["muted"]),
             SANS.draw("Maker of Outbound.", 40, 342, 15, t["muted"])]
    save("header", "wide", theme, 900, 388, body + run_tree(t, 492, 23, 380))
    body = [MONO.draw("GENERATIVE AI ARCHITECT", 26, 48, 12, t["accent"], 1.4), SERIF.draw("Rahul Tripathi", 24, 100, 45, t["text"], -0.5)]
    body += [SERIF.draw(line, 26, 148 + 32 * i, 25, t["text"]) for i, line in enumerate(HEADLINE)]
    save("header", "narrow", theme, 420, 602, body + run_tree(t, 20, 240, 380))


STAGES = [("Intake", "a company"), ("Research", "its own site"), ("Qualify", "score in code"), ("People", "who decides"),
          ("Email", "find, verify"), ("Copy", "one short note"), ("Review", "a person approves"), ("Draft", "in your mailbox")]
GRAPH, HUMAN = {"Research", "Copy"}, {"Review"}


def stage(t, i, x, y, w, h) -> str:
    name, note = STAGES[i]
    human = name in HUMAN
    out = box(x, y, w, h, 9, t["card"], t["accent"] if human else t["line"], 2 if human else 1)
    out += MONO.draw(str(i + 1), x + 14, y + 25, 11.5, t["muted"])
    if name in GRAPH:
        back, ink = t["retrieve"]
        tw = MONO.width("LangGraph", 10.5) + 12
        out += box(round(x + w - tw - 10, 1), y + 11, round(tw, 1), 19, 5, back) + MONO.draw("LangGraph", x + w - tw - 4, y + 24.5, 10.5, ink)
    out += SEMI.draw(name, x + 14, y + 52, 17, t["accent"] if human else t["text"])
    assert SANS.width(note, 13) < w - 24, note
    return out + SANS.draw(note, x + 14, y + 73, 13, t["muted"])


def arrow(t, d, tip) -> str:
    return (f'<path d="{d}" stroke="{t["muted"]}" stroke-width="1.5" fill="none"/>'
            f'<path d="{tip}" stroke="{t["muted"]}" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def pipeline(theme) -> None:
    t, w, h = THEMES[theme], 184, 88
    body = []
    for i in range(8):  # two rows of four, read left to right
        x, y = 32 + (i % 4) * 217.5, 32 + (i // 4) * 126
        body.append(stage(t, i, x, y, w, h))
        if i % 4 < 3:
            a, b, m = x + w + 5, x + w + 28, y + h / 2
            body.append(arrow(t, f"M{a} {m}H{b}", f"M{b - 5} {m - 5}L{b} {m}L{b - 5} {m + 5}"))
    end, mid, first = 32 + 3 * 217.5 + w / 2, 139, 32 + w / 2
    body.append(arrow(t, f"M{end} 125V{mid}H{first}V153", f"M{first - 5} 148L{first} 153L{first + 5} 148"))
    foot = "Every paid call: cache, budget check, call, ledger row.   Every tenant: Postgres row-level security."
    body.append(SANS.draw(foot, 32, 280, 13.5, t["muted"]))
    save("outbound", "wide", theme, 900, 304, body)
    body = []
    for i in range(8):
        x, y = (20, 216)[i % 2], 20 + (i // 2) * 116
        body.append(stage(t, i, x, y, w, h))
        if i % 2 == 0:
            body.append(arrow(t, f"M205.5 {y + 44}H214", f"M210.5 {y + 40}L214 {y + 44}L210.5 {y + 48}"))
        elif i < 7:
            a = y + h
            body.append(arrow(t, f"M308 {a + 3}V{a + 13}H112V{a + 25}", f"M107 {a + 20}L112 {a + 25}L117 {a + 20}"))
    for i, line in enumerate(["Every paid call: cache, budget check, call, ledger row.", "Every tenant: Postgres row-level security."]):
        body.append(SANS.draw(line, 20, 486 + 21 * i, 13.5, t["muted"]))
    save("outbound", "narrow", theme, 420, 528, body)


for theme in THEMES:
    header(theme)
    pipeline(theme)
