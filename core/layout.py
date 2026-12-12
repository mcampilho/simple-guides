"""Common page elements: header, footer and cards.

The guide name and the total number of parts come from GUIDE, filled in by the
generator from guide.json before the pages are drawn.
"""
from . import svg
from .i18n import T
from .palette import INK, MUTED, LINE
from .svg import a, text, line, rect, badge

GUIDE = {"name": "", "total": 0}


def header(n, title, subtitle, color):
    """Standard header for content pages."""
    badge(66, 70, n, color, 30, 30)
    kicker = T(GUIDE["name"]) + " · " + T("Part {n} of {total}").format(n=n, total=GUIDE["total"])
    text(112, 58, kicker.upper(), 13, 700, color, extra='letter-spacing="1.5"', raw=True)
    text(110, 96, title, 38, 800, INK)
    text(112, 128, subtitle, 18, 500, MUTED)


def footer(n, note=None):
    W, H = svg.W, svg.H
    line(40, H - 34, W - 40, H - 34, LINE, 2)
    text(40, H - 12, GUIDE["name"], 13, 600, MUTED)
    if note:
        text(W // 2, H - 12, note, 13, 500, MUTED, "middle", "italic")
    text(W - 40, H - 12, f"{n} / {GUIDE['total']}", 13, 700, MUTED, "end")


def card(x, y, w, h, color=None, fill="#fff", r=18, band=0):
    rect(x, y, w, h, fill, LINE, 2, r)
    if color and band:
        a(f'<path d="M{x},{y+r} Q{x},{y} {x+r},{y} L{x+w-r},{y} Q{x+w},{y} {x+w},{y+r} L{x+w},{y+band} L{x},{y+band} Z" fill="{color}"/>')
    elif color:
        rect(x, y, 8, h, color, None, 0, 4)
