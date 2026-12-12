"""Símbolos genéricos: casa, Wi-Fi, nuvem, aviso e estação."""
from nucleo.paleta import MUTED
from nucleo.svg import a, text


def house(cx, cy, color):
    a(f'<path d="M{cx-17},{cy} L{cx-17},{cy-18} L{cx},{cy-32} L{cx+17},{cy-18} L{cx+17},{cy} Z" fill="#fff" stroke="{color}" stroke-width="2.2" stroke-linejoin="round"/>')
    a(f'<rect x="{cx-5}" y="{cy-11}" width="10" height="11" fill="{color}"/>')


def wifi(cx, cy, color, s=1.0):
    for r in (8, 15, 22):
        r *= s
        a(f'<path d="M{cx-r*0.7:.1f},{cy-r*0.7:.1f} A{r:.1f},{r:.1f} 0 0 1 {cx+r*0.7:.1f},{cy-r*0.7:.1f}" fill="none" stroke="{color}" stroke-width="{2.5*s:.1f}" stroke-linecap="round"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="{3*s:.1f}" fill="{color}"/>')


def cloud(cx, cy, s, fill, stroke):
    a(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s})">')
    a(f'<path d="M-30,16 a20,20 0 0 1 4,-36 a24,24 0 0 1 44,-4 a16,16 0 0 1 8,40 z" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>')
    a('</g>')


def warn(x, y, s=1.0):
    a(f'<path d="M{x-12*s},{y} L{x},{y-21*s} L{x+12*s},{y} Z" fill="#facc15" stroke="#a16207" stroke-width="1.5" stroke-linejoin="round"/>')
    text(x, y - 3 * s, "!", 12 * s, 900, "#713f12", "middle")


def station(cx, cy, label, color, sub=None, icon=None, w=104, h=66, label_size=16):
    """Edifício de estação com telhado. icon(cx, cy_centro, cor) desenha o interior."""
    x, y = cx - w / 2, cy - h
    a(f'<path d="M{x-8},{y+2} L{cx},{y-22} L{x+w+8},{y+2} Z" fill="{color}"/>')
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#fff" stroke="{color}" stroke-width="3"/>')
    if icon:
        icon(cx, y + h / 2, color)
    if label:
        text(cx, cy + 22, label, label_size, 800, color, "middle")
    if sub:
        text(cx, cy + 40, sub, 12.5, 500, MUTED, "middle")
