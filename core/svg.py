"""SVG primitives: text with line wrapping, shapes, labels and page."""
import json
import math  # noqa: F401  (exported to the pages)
import os
import re

from . import i18n
from .i18n import T
from .palette import INK, BG, TAG, TAG_S, MARKERS

FONT = "Inter, 'Open Sans', 'DejaVu Sans', sans-serif"

# page format: name -> (width, height, physical units for the PDF or None)
FORMATS = {
    "16:9": (1920, 1080, None),
    "A4": (1240, 1754, ("210mm", "297mm")),
    "A4-landscape":(1754, 1240, ("297mm", "210mm")),
}
W, H = 1920, 1080
_UNITS = None

out = []


def set_format(name):
    global W, H, _UNITS
    if name not in FORMATS:
        raise ValueError(f"Unknown format: {name}. Options: {', '.join(FORMATS)}")
    W, H, _UNITS = FORMATS[name]


def add_marker(color):
    """Add an arrow colour (marker) for use in line(..., arrow=True)."""
    if color not in MARKERS:
        MARKERS.append(color)


# ------------------------------------------------------------ overflow check
_g_stack = []           # True for each open <g> with a transform
_texts = []             # (x0, x1, top, bottom, text)
_boxes = []             # (x, y, w, h)
WARNINGS = []           # (file, message)
_G_RE = re.compile(r"<g\b[^>]*>|</g>")


def _track_groups(s):
    for m in _G_RE.finditer(s):
        tok = m.group(0)
        if tok == "</g>":
            if _g_stack:
                _g_stack.pop()
        elif not tok.endswith("/>"):
            _g_stack.append("transform" in tok)


def _transformed():
    return any(_g_stack)


def a(s):
    out.append(s)
    if "<g" in s or "</g>" in s:
        _track_groups(s)


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "inter_widths.json"), encoding="utf-8") as _f:
    _WIDTHS = {int(k): v for k, v in json.load(_f).items()}


def real_width(t, size, weight=400, spacing=0.0):
    """Width measured with the real character widths of Inter (for checking only)."""
    table = _WIDTHS[min(_WIDTHS, key=lambda w: abs(w - weight))]
    return sum(table.get(c, 0.6) for c in str(t)) * size + spacing * len(str(t))


def tw(t, size, weight=400):
    """Approximate text width (calibrated for the Inter font)."""
    t = i18n.lookup(t)[1]
    k = 0.555 if weight < 600 else 0.59
    return len(t) * size * k


def text(x, y, t, size=16, weight=400, color=INK, anchor="start", style="normal", extra="", raw=False):
    if not raw:
        t = T(t)
    a(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
      f'fill="{color}" text-anchor="{anchor}" font-style="{style}" {extra}>{esc(t)}</text>')
    if t and not _transformed() and "rotate" not in extra and "transform" not in extra:
        m = re.search(r'letter-spacing="([\d.]+)"', extra)
        w = real_width(t, size, weight, float(m.group(1)) if m else 0.0)
        x0 = x - w / 2 if anchor == "middle" else (x - w if anchor == "end" else x)
        _texts.append((x0, x0 + w, y - size * 0.75, y + size * 0.22, str(t)))


def wrap(t, maxw, size, weight=400):
    # split on plain spaces only: a no-break space keeps a number such as "28 000" together
    words, lines, cur = [w_ for w_ in T(t).split(" ") if w_], [], ""
    for w_ in words:
        cand = (cur + " " + w_).strip()
        if tw(cand, size, weight) <= maxw or not cur:
            cur = cand
        else:
            lines.append(cur); cur = w_
    if cur:
        lines.append(cur)
    return lines


def para(x, y, t, maxw, size=15, weight=400, color=INK, lh=1.35, anchor="start"):
    """Text with automatic line wrapping. Returns the y after the last line."""
    lines = wrap(t, maxw, size, weight)
    for i, l in enumerate(lines):
        text(x, y + i * size * lh, l, size, weight, color, anchor, raw=True)
    return y + len(lines) * size * lh


def bullets(x, y, items, maxw, size=14.5, color=INK, dot=INK, lh=1.33, gap=6):
    for it in items:
        a(f'<circle cx="{x+4}" cy="{y-size*0.33:.1f}" r="3.2" fill="{dot}"/>')
        y = para(x + 16, y, it, maxw - 16, size, 400, color, lh) + gap
    return y


def rect(x, y, w, h, fill="#fff", stroke=None, sw=2, r=10, dash=False, op=1):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    da = ' stroke-dasharray="8 6"' if dash else ""
    o = f' fill-opacity="{op}"' if op != 1 else ""
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}"{o}{st}{da}/>')
    if not _transformed() and w >= 60 and h >= 30:
        _boxes.append((x, y, w, h))


def region(x, y, w, h, fill, stroke, dash=False, r=18):
    rect(x, y, w, h, fill, stroke, 2, r, dash)


def line(x1, y1, x2, y2, color=INK, w=2, dash=None, arrow=False, cap="round"):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    mk = f' marker-end="url(#ah-{color[1:]})"' if arrow else ""
    a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}" stroke-linecap="{cap}"{da}{mk}/>')


def arrow(x1, y1, x2, y2, color=INK, w=2.5, dash=None):
    line(x1, y1, x2, y2, color, w, dash, True, "butt")


def pill(cx, cy, t, fill, color="#fff", size=14, weight=700, padx=12, cw=None):
    t = T(t)
    w = cw if cw else tw(t, size, weight) + 2 * padx
    a(f'<rect x="{cx-w/2:.1f}" y="{cy-size*0.95:.1f}" width="{w:.1f}" height="{size*1.9:.1f}" rx="{size*0.95:.1f}" fill="{fill}"/>')
    text(cx, cy + size * 0.36, t, size, weight, color, "middle", raw=True)
    if cw and real_width(t, size, weight) > cw - 6:
        _overflow_now(f"narrow pill: “{t}”")
    return w


def tag(cx, by, lines, size=12, w=None, fill=TAG, stroke=TAG_S, color="#78350f"):
    lines = [T(l) for l in lines]
    w = w or max(tw(l, size, 600) for l in lines) + 22
    h = len(lines) * size * 1.25 + 8
    x, y = cx - w / 2, by - h
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
    a(f'<circle cx="{x+8:.1f}" cy="{y+h/2:.1f}" r="2.5" fill="{stroke}"/>')
    for i, l in enumerate(lines):
        text(cx + 4, y + 4 + size * 1.02 + i * size * 1.25, l, size, 700 if i == len(lines) - 1 else 500, color, "middle", raw=True)
    return y


def badge(x, y, n, color, r=22, size=23):
    a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')
    text(x, y + size * 0.35, str(n), size, 800, "#fff", "middle")


def node(cx, cy, color, r=9, fill="#fff"):
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{color}" stroke-width="3"/>')


# ------------------------------------------------------------ page
def defs():
    return "".join(
        f'<marker id="ah-{c[1:]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for c in MARKERS)


def begin(bg=BG):
    out.clear(); _g_stack.clear(); _texts.clear(); _boxes.clear(); _pending.clear()
    if _UNITS:
        a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{_UNITS[0]}" height="{_UNITS[1]}" viewBox="0 0 {W} {H}">')
    else:
        a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
    a(f'<defs>{defs()}</defs>')
    a(f'<rect width="{W}" height="{H}" fill="{bg}"/>')


_pending = []
MARGIN = 8       # px of inner margin a text must keep inside its box


def _overflow_now(msg):
    _pending.append(msg)


def _check_overflow():
    """Text that leaves the smallest box (rect) containing its start."""
    msgs = list(_pending)
    tol = 3          # slack for the page
    pad = MARGIN     # minimum inner margin inside boxes
    for x0, x1, top, bot, t in _texts:
        px, py = x0 + 1, (top + bot) / 2
        best = None
        for bx, by, bw, bh in _boxes:
            if bx <= px <= bx + bw and by <= py <= by + bh:
                if best is None or bw * bh < best[2] * best[3]:
                    best = (bx, by, bw, bh)
        if not best:
            if x1 > W + tol or bot > H + tol:
                msgs.append(f"outside the page: “{t}”")
            continue
        bx, by, bw, bh = best
        if x0 < bx - tol or x1 > bx + bw + tol:
            msgs.append(f"leaves the box (side): “{t}”")
        elif bot > by + bh + tol:
            msgs.append(f"leaves the box (bottom): “{t}”")
        elif bw >= 200 and (x0 < bx + pad or x1 > bx + bw - pad):
            msgs.append(f"touches the box margin: “{t}”")
    return msgs


def end(path):
    a('</svg>')
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    for m in _check_overflow():
        WARNINGS.append((path, m))
