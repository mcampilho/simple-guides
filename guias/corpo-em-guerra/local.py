"""O corpo em guerra: unidades do exército imunitário, ícones de sintomas e blocos de página."""
import math

from nucleo.paleta import (INK, MUTED, LINE, RED, ORANGE, AMBER, BLUE, GREEN, TEAL, PURPLE,
                           INDIGO, VIOLET, OCHRE, TURQUOISE, PINK, SLATE, BROWN)
from nucleo.svg import a, text, para, rect, badge, T, tw
from ilustracoes.biologia import tint, shade, antibody
from ilustracoes.militar import helmet, star, crosshair, medal

# cores com significado neste guia
ENEMY = RED
INNATE = ORANGE
ADAPT = BLUE
MEMORY = GREEN
COLD, FLU, COVID = AMBER, PURPLE, RED     # constipação, gripe, COVID-19

UNITS = {
    "macrofago": ORANGE,
    "neutrofilo": OCHRE,
    "nk": VIOLET,
    "dendritica": TEAL,
    "t4": INDIGO,
    "t8": BLUE,
    "b": GREEN,
    "plasmocito": GREEN,
    "memoria": BROWN,
}


def _eyes(cx, cy, r, look=0.0):
    for sx in (-1, 1):
        ex = cx + sx * r * 0.28
        a(f'<ellipse cx="{ex:.1f}" cy="{cy:.1f}" rx="{r*0.14:.1f}" ry="{r*0.17:.1f}" fill="#fff" stroke="#1f2937" stroke-width="1"/>')
        a(f'<circle cx="{ex+look*r*0.05:.1f}" cy="{cy+r*0.03:.1f}" r="{r*0.075:.1f}" fill="#1f2937"/>')
        a(f'<line x1="{ex-sx*r*0.16:.1f}" y1="{cy-r*0.26:.1f}" x2="{ex+sx*r*0.14:.1f}" y2="{cy-r*0.2:.1f}" stroke="#1f2937" stroke-width="{max(1.2, r*0.06):.1f}" stroke-linecap="round"/>')
    a(f'<path d="M{cx-r*0.16:.1f},{cy+r*0.3:.1f} L{cx+r*0.16:.1f},{cy+r*0.3:.1f}" stroke="#1f2937" stroke-width="{max(1.2, r*0.06):.1f}" stroke-linecap="round"/>')


def soldier(kind, cx, cy, r, helmet_on=True, look=0.0):
    """Célula do sistema imunitário como soldado (corpo da célula + capacete + cara)."""
    c = UNITS.get(kind, SLATE)
    body, edge = tint(c, .78), c
    if kind == "macrofago":
        pts = []
        for k in range(14):
            ang = 2 * math.pi * k / 14
            rr = r * (1.12 if k % 2 else 0.98)
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f} " + " ".join(
            f"Q{pts[k][0]:.1f},{pts[k][1]:.1f} {(pts[k][0]+pts[(k+1)%14][0])/2:.1f},{(pts[k][1]+pts[(k+1)%14][1])/2:.1f}" for k in range(14)) + " Z"
        a(f'<path d="{d}" fill="{body}" stroke="{edge}" stroke-width="2.5"/>')
        for (dx, dy, rr) in ((-.55, .45, .14), (.55, .5, .11), (.62, .05, .09)):
            a(f'<circle cx="{cx+dx*r:.1f}" cy="{cy+dy*r:.1f}" r="{rr*r:.1f}" fill="{tint(c, .45)}"/>')
    elif kind == "dendritica":
        for k in range(7):
            ang = math.radians(200 + k * 24) if k < 4 else math.radians(-30 + (k - 4) * 40)
            x1, y1 = cx + r * 0.8 * math.cos(ang), cy + r * 0.8 * math.sin(ang)
            x2, y2 = cx + r * 1.6 * math.cos(ang + .2), cy + r * 1.6 * math.sin(ang + .2)
            a(f'<path d="M{x1:.1f},{y1:.1f} Q{(x1+x2)/2 + 6:.1f},{(y1+y2)/2 - 4:.1f} {x2:.1f},{y2:.1f}" stroke="{edge}" stroke-width="{r*0.22:.1f}" fill="none" stroke-linecap="round" opacity="0.85"/>')
        a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{body}" stroke="{edge}" stroke-width="2.5"/>')
    elif kind == "plasmocito":
        a(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r*1.12:.1f}" ry="{r*0.95:.1f}" fill="{body}" stroke="{edge}" stroke-width="2.5"/>')
        for k in range(3):
            antibody(cx + r * 1.3 + k * r * 0.45, cy - r * 0.2 - k * r * 0.25, r / 34, c, 70 + k * 8)
    else:
        a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{body}" stroke="{edge}" stroke-width="2.5"/>')
    if kind == "neutrofilo":
        for (dx, dy) in ((-.4, .5), (0, .62), (.4, .5)):
            a(f'<circle cx="{cx+dx*r:.1f}" cy="{cy+dy*r:.1f}" r="{r*0.18:.1f}" fill="{tint(c, .35)}"/>')
    if kind == "nk":
        for (dx, dy) in ((-.6, .3), (-.45, .6), (.5, .55), (.65, .2), (0, .7), (-.2, .45)):
            a(f'<circle cx="{cx+dx*r:.1f}" cy="{cy+dy*r:.1f}" r="{r*0.07:.1f}" fill="{c}"/>')
    if kind in ("t4", "t8", "memoria"):
        for k in range(8):
            ang = math.radians(100 + k * 23)
            x1, y1 = cx + r * math.cos(ang), cy + r * math.sin(ang)
            x2, y2 = cx + r * 1.2 * math.cos(ang), cy + r * 1.2 * math.sin(ang)
            a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{edge}" stroke-width="{max(1.5, r*0.07):.1f}" stroke-linecap="round"/>')
            a(f'<line x1="{x2-math.sin(ang)*r*0.08:.1f}" y1="{y2+math.cos(ang)*r*0.08:.1f}" x2="{x2+math.sin(ang)*r*0.08:.1f}" y2="{y2-math.cos(ang)*r*0.08:.1f}" stroke="{edge}" stroke-width="{max(1.5, r*0.07):.1f}" stroke-linecap="round"/>')
    if kind == "b":
        for k in range(7):
            ang = 100 + k * 27
            rad = math.radians(ang)
            antibody(cx + r * 1.12 * math.cos(rad), cy + r * 1.12 * math.sin(rad), r / 70, c, ang + 90)
    _eyes(cx, cy + r * 0.05, r, look)
    if helmet_on:
        helmet(cx, cy - r * 1.02, r * 1.75, band=c)
        if kind == "t4":
            for k in (-1, 0, 1):
                star(cx + k * r * 0.32, cy - r * 0.78, r * 0.13)
        if kind == "memoria":
            medal(cx + r * 0.62, cy + r * 0.62, r * 0.2)
    if kind == "t8":
        crosshair(cx + r * 0.95, cy + r * 0.75, r * 0.18, shade(c, .2))


# ------------------------------------------------------------ ícones de sintomas
def sym(kind, cx, cy, s=1.0, color=RED):
    """Pequenos ícones de sintomas, centrados em (cx, cy), cerca de 36*s de altura."""
    a(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s})">')
    if kind == "febre":
        a(f'<rect x="-4.5" y="-18" width="9" height="26" rx="4.5" fill="#fff" stroke="{color}" stroke-width="2.4"/>')
        a(f'<circle cx="0" cy="11" r="7.5" fill="{color}"/><rect x="-2" y="-8" width="4" height="18" fill="{color}"/>')
        for k in range(3):
            a(f'<line x1="6" y1="{-12+k*6}" x2="10" y2="{-12+k*6}" stroke="{color}" stroke-width="1.6"/>')
    elif kind == "nariz":
        for dx, dy, r in ((-6, -4, 6), (7, 6, 5)):
            a(f'<path d="M{dx},{dy-2*r} Q{dx+r},{dy-r*0.3} {dx+r*0.9},{dy+r*0.35} A{r},{r} 0 1 1 {dx-r*0.9},{dy+r*0.35} Q{dx-r},{dy-r*0.3} {dx},{dy-2*r} Z" fill="{color}" fill-opacity="0.85"/>')
    elif kind == "garganta":
        a(f'<path d="M-12,-16 Q-14,0 -8,6 L-8,18 M12,-16 Q14,0 8,6 L8,18" stroke="{INK}" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
        a(f'<circle cx="0" cy="4" r="6" fill="{color}" fill-opacity="0.85"/>')
        for k in range(4):
            ang = math.radians(k * 90 + 45)
            a(f'<line x1="{8*math.cos(ang):.1f}" y1="{4+8*math.sin(ang):.1f}" x2="{12*math.cos(ang):.1f}" y2="{4+12*math.sin(ang):.1f}" stroke="{color}" stroke-width="1.8" stroke-linecap="round"/>')
    elif kind == "tosse":
        a(f'<circle cx="-8" cy="0" r="11" fill="#fff" stroke="{INK}" stroke-width="2.2"/>')
        a(f'<path d="M-2,4 Q2,2 3,6" stroke="{INK}" stroke-width="2" fill="none"/>')
        for k, (x, y, r) in enumerate(((10, -6, 3.5), (15, 2, 4.5), (11, 10, 3))):
            a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" fill-opacity="{0.9-k*0.2}"/>')
    elif kind == "dores":
        a(f'<path d="M3,-18 L-9,2 L-1,2 L-5,18 L9,-4 L1,-4 Z" fill="{color}" stroke="{shade(color,.2)}" stroke-width="1.2" stroke-linejoin="round"/>')
    elif kind == "cansaco":
        a(f'<rect x="-15" y="-9" width="26" height="18" rx="3" fill="#fff" stroke="{INK}" stroke-width="2.2"/>')
        a(f'<rect x="11" y="-4" width="4" height="8" rx="1" fill="{INK}"/>')
        a(f'<rect x="-12" y="-6" width="6" height="12" rx="1" fill="{color}"/>')
        text(14, -14, "z", 11, 800, MUTED, raw=True)
        text(19, -20, "z", 8, 800, MUTED, raw=True)
    elif kind == "cabeca":
        a(f'<circle cx="0" cy="0" r="13" fill="#fff" stroke="{INK}" stroke-width="2.2"/>')
        a(f'<path d="M-10,-6 L-4,-1 L-8,3 L-1,8" stroke="{color}" stroke-width="2.2" fill="none" stroke-linejoin="round"/>')
    elif kind == "olfato":
        a(f'<path d="M-2,-16 Q-4,-2 -12,8 Q-6,14 0,10 Q6,14 10,8" stroke="{INK}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        a(f'<line x1="-16" y1="16" x2="16" y2="-16" stroke="{color}" stroke-width="3" stroke-linecap="round"/>')
    elif kind == "espirro":
        for k in range(5):
            ang = math.radians(-50 + k * 25)
            a(f'<line x1="{6*math.cos(ang):.1f}" y1="{6*math.sin(ang):.1f}" x2="{16*math.cos(ang):.1f}" y2="{16*math.sin(ang):.1f}" stroke="{color}" stroke-width="2.4" stroke-linecap="round"/>')
        a(f'<circle cx="-6" cy="0" r="7" fill="{color}" fill-opacity="0.85"/>')
    elif kind == "ganglio":
        a(f'<path d="M-12,-16 Q-14,0 -8,6 L-8,18 M12,-16 Q14,0 8,6 L8,18" stroke="{INK}" stroke-width="2.4" fill="none" stroke-linecap="round"/>')
        for dx in (-11, 11):
            a(f'<ellipse cx="{dx}" cy="-2" rx="4.5" ry="6" fill="{color}" fill-opacity="0.85"/>')
    elif kind == "apetite":
        a(f'<path d="M-8,-16 L-8,16 M-13,-16 L-13,-6 Q-8,0 -3,-6 L-3,-16" stroke="{INK}" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
        a(f'<path d="M8,16 L8,-16 Q15,-10 13,2 L8,2" stroke="{INK}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        a(f'<line x1="-18" y1="18" x2="18" y2="-18" stroke="{color}" stroke-width="3" stroke-linecap="round"/>')
    elif kind == "ok":
        a(f'<circle cx="0" cy="0" r="14" fill="{GREEN}"/><path d="M-6,0 L-1,5 L7,-5" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    a('</g>')


# ------------------------------------------------------------ blocos de página
def day_badge(label, sub, color, x=1880, y=56):
    """Caixa no canto superior direito com os dias da fase."""
    lab, sb = T(label), T(sub)
    w = max(tw(lab, 30, 800), tw(sb, 15, 500)) + 56
    rect(x - w, y - 14, w, 92, tint(color, .9), color, 2, 16)
    text(x - w / 2, y + 26, lab, 30, 800, color, "middle", raw=True)
    text(x - w / 2, y + 54, sb, 15, 500, MUTED, "middle", raw=True)


def step(n, x, y, w, title, body, color, size=16):
    """Passo numerado: devolve o y a seguir."""
    badge(x + 20, y + 6, n, color, 18, 19)
    yy = para(x + 52, y + 13, title, w - 52, 19, 800, color, 1.25)
    return para(x + 52, yy + 6, body, w - 52, size, 400, INK, 1.4) + 18


def feel_panel(x, y, w, h, items, color, title="O que a pessoa sente", note=None):
    """Faixa com os sintomas da fase: items = [(icon, rótulo, intensidade 0-3), ...]."""
    rect(x, y, w, h, tint(color, .92), tint(color, .55), 2, 18)
    text(x + 28, y + 38, title, 21, 800, color)
    n = len(items)
    left = x + 28
    right = x + w - (370 if note else 28)
    cw = (right - left) / n
    for i, (icon, label, lvl) in enumerate(items):
        cx = left + cw * i + cw / 2
        sym(icon, cx, y + 86, 1.15, color)
        para(cx, y + 130, label, cw - 12, 14.5, 600, INK, 1.25, "middle")
        for k in range(3):
            a(f'<circle cx="{cx-14+k*14:.1f}" cy="{y+h-16:.1f}" r="4.5" fill="{color if k < lvl else "#fff"}" stroke="{color}" stroke-width="1.5"/>')
    if note:
        a(f'<line x1="{right+10}" y1="{y+22}" x2="{right+10}" y2="{y+h-22}" stroke="{tint(color, .5)}" stroke-width="2"/>')
        para(right + 34, y + 44, note, 320, 15, 500, INK, 1.4)
