"""Eletricidade: centrais, torres, postes, transformadores, subestações, painéis e lâmpada.

Todas as funções desenham com a base em `by` (y do chão) e centradas em `cx`.
As que ligam fios (pylon, pole) devolvem os pontos de fixação, para usar em wires().
"""
import math

from nucleo.svg import a
from .biologia import tint, shade

STEEL = "#64748b"
CONCRETE = "#cbd5e1"
INSUL = "#e2e8f0"


def wires(pts_a, pts_b, color, sag=0.045, w=2.2):
    """Liga pares de pontos de fixação de duas estruturas com fios que descaem."""
    for (x1, y1), (x2, y2) in zip(pts_a, pts_b):
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + abs(x2 - x1) * sag * 2
        a(f'<path d="M{x1:.1f} {y1:.1f} Q{mx:.1f} {my:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>')


def _insulator(x, y, n=3, size=1.0, color=INSUL):
    for i in range(n):
        a(f'<ellipse cx="{x:.1f}" cy="{y+i*4*size:.1f}" rx="{4.2*size:.1f}" ry="{1.8*size:.1f}" fill="{color}" stroke="#94a3b8" stroke-width="0.8"/>')
    return y + n * 4 * size


def pylon(cx, by, h=200, color=STEEL):
    """Torre de alta tensão em treliça, com três consolas. Devolve os 6 pontos de fixação."""
    bw, tw_ = h * 0.30, h * 0.05
    top = by - h

    def wd(y):
        return tw_ + (bw - tw_) * (y - top) / h
    a(f'<g fill="none" stroke="{color}" stroke-width="{max(1.4, h*0.012):.1f}" stroke-linecap="round" stroke-linejoin="round">')
    a(f'<path d="M{cx-bw/2:.1f} {by} L{cx-tw_/2:.1f} {top} M{cx+bw/2:.1f} {by} L{cx+tw_/2:.1f} {top}"/>')
    n = 7
    ys = [by - i * h * 0.78 / n for i in range(n + 1)]
    for i in range(n):
        y0, y1 = ys[i], ys[i + 1]
        if i % 2 == 0:
            a(f'<path d="M{cx-wd(y0)/2:.1f} {y0:.1f} L{cx+wd(y1)/2:.1f} {y1:.1f}"/>')
        else:
            a(f'<path d="M{cx+wd(y0)/2:.1f} {y0:.1f} L{cx-wd(y1)/2:.1f} {y1:.1f}"/>')
        a(f'<path d="M{cx-wd(y1)/2:.1f} {y1:.1f} L{cx+wd(y1)/2:.1f} {y1:.1f}"/>')
    arms = [(top + h * 0.07, h * 0.13), (top + h * 0.21, h * 0.17), (top + h * 0.36, h * 0.21)]
    pts = []
    for y, L in arms:
        a(f'<path d="M{cx-L:.1f} {y:.1f} L{cx+L:.1f} {y:.1f}" stroke-width="{max(2, h*0.016):.1f}"/>')
        a(f'<path d="M{cx-L:.1f} {y:.1f} L{cx:.1f} {y-h*0.03:.1f} L{cx+L:.1f} {y:.1f}"/>')
    a('</g>')
    sz = h / 200
    for y, L in arms:
        for sx in (-1, 1):
            e = _insulator(cx + sx * L, y + 2, 3, sz)
            pts.append((cx + sx * L, e + 1))
    return pts


def pole(cx, by, h=120, color="#92400e", arms=1):
    """Poste de madeira ou betão com uma consola. Devolve os 3 pontos de fixação."""
    w = max(4, h * 0.05)
    a(f'<rect x="{cx-w/2:.1f}" y="{by-h:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{color}"/>')
    ay = by - h + h * 0.08
    L = h * 0.20
    a(f'<rect x="{cx-L:.1f}" y="{ay:.1f}" width="{2*L:.1f}" height="{max(3, h*0.03):.1f}" rx="1.5" fill="{shade(color, .15)}"/>')
    pts = []
    for dx in (-L * 0.85, 0, L * 0.85):
        sz = max(0.6, h / 150)
        a(f'<rect x="{cx+dx-1.2*sz:.1f}" y="{ay-5*sz:.1f}" width="{2.4*sz:.1f}" height="{5*sz:.1f}" fill="{INSUL}" stroke="#94a3b8" stroke-width="0.7"/>')
        pts.append((cx + dx, ay - 5 * sz))
    return pts


def transformer(cx, by, s=1.0, color="#0e7490", bushings=("#dc2626",) * 3):
    """Transformador de potência (tanque, radiadores, três isoladores)."""
    w, h = 120 * s, 62 * s
    x, y = cx - w / 2, by - h - 6 * s
    for i in range(7):
        a(f'<rect x="{x+w+3*s+i*5*s:.1f}" y="{y+6*s:.1f}" width="{3*s:.1f}" height="{h-10*s:.1f}" fill="{shade(color, .1)}"/>')
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{5*s:.1f}" fill="{color}" stroke="{shade(color, .3)}" stroke-width="{1.6*s:.1f}"/>')
    a(f'<rect x="{x+w*0.12:.1f}" y="{y+h*0.35:.1f}" width="{w*0.5:.1f}" height="{h*0.12:.1f}" rx="2" fill="{shade(color, .3)}" opacity="0.5"/>')
    a(f'<rect x="{x+w*0.15:.1f}" y="{y-20*s:.1f}" width="{w*0.4:.1f}" height="{14*s:.1f}" rx="{7*s:.1f}" fill="{shade(color, .15)}"/>')
    for i, c in enumerate(bushings):
        bx = x + w * (0.2 + 0.3 * i)
        a(f'<rect x="{bx-4*s:.1f}" y="{y-24*s:.1f}" width="{8*s:.1f}" height="{24*s:.1f}" fill="{INSUL}" stroke="#94a3b8" stroke-width="1"/>')
        for k in range(3):
            a(f'<ellipse cx="{bx:.1f}" cy="{y-20*s+k*7*s:.1f}" rx="{7*s:.1f}" ry="{2.2*s:.1f}" fill="{INSUL}" stroke="#94a3b8" stroke-width="0.8"/>')
        a(f'<circle cx="{bx:.1f}" cy="{y-26*s:.1f}" r="{3*s:.1f}" fill="{c}"/>')
    a(f'<rect x="{x+6*s:.1f}" y="{by-6*s:.1f}" width="{14*s:.1f}" height="{6*s:.1f}" fill="#475569"/>')
    a(f'<rect x="{x+w-20*s:.1f}" y="{by-6*s:.1f}" width="{14*s:.1f}" height="{6*s:.1f}" fill="#475569"/>')


def _gantry(x, by, w, h, color=STEEL):
    a(f'<g stroke="{color}" stroke-width="2.4" stroke-linecap="round" fill="none">')
    a(f'<path d="M{x:.1f} {by} V{by-h:.1f} M{x+w:.1f} {by} V{by-h:.1f} M{x-4:.1f} {by-h:.1f} H{x+w+4:.1f}"/>')
    a('</g>')
    for i in range(3):
        _insulator(x + w * (0.2 + 0.3 * i), by - h + 1, 3, 0.8)


def substation(cx, by, w=300, color="#0e7490", level=None):
    """Subestação: pórticos, transformador e vedação. level = cor dos fios de entrada."""
    a(f'<rect x="{cx-w/2:.1f}" y="{by-4:.1f}" width="{w:.1f}" height="10" rx="3" fill="#cbd5e1"/>')
    h = w * 0.38
    _gantry(cx - w * 0.46, by, w * 0.22, h)
    _gantry(cx + w * 0.24, by, w * 0.22, h)
    transformer(cx, by, w / 300 * 0.95, color)
    # vedação
    a(f'<path d="M{cx-w/2:.1f} {by} V{by-26:.1f} M{cx+w/2:.1f} {by} V{by-26:.1f}" stroke="#94a3b8" stroke-width="2"/>')
    a(f'<path d="M{cx-w/2:.1f} {by-14:.1f} H{cx+w/2:.1f}" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="3 3"/>')


def pt_cabin(cx, by, s=1.0, color="#0e7490"):
    """Posto de transformação em cabine."""
    w, h = 54 * s, 62 * s
    x, y = cx - w / 2, by - h
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{3*s:.1f}" fill="{tint(color, .75)}" stroke="{color}" stroke-width="{2*s:.1f}"/>')
    a(f'<path d="M{x-4*s:.1f} {y:.1f} L{cx:.1f} {y-12*s:.1f} L{x+w+4*s:.1f} {y:.1f} Z" fill="{shade(color, .1)}"/>')
    a(f'<rect x="{cx-11*s:.1f}" y="{by-34*s:.1f}" width="{22*s:.1f}" height="{34*s:.1f}" fill="{color}"/>')
    a(f'<path d="M{cx+2*s:.1f} {by-27*s:.1f} l-6 10 h5 l-2 8 l7 -11 h-5 z" fill="#fde047"/>')


def pt_pole(cx, by, h=130, color="#92400e", tank="#0e7490"):
    """Poste com transformador pendurado. Devolve pontos de fixação MT."""
    pts = pole(cx, by, h, color)
    a(f'<rect x="{cx+h*0.04:.1f}" y="{by-h*0.62:.1f}" width="{h*0.20:.1f}" height="{h*0.26:.1f}" rx="4" fill="{tank}" stroke="{shade(tank, .3)}" stroke-width="1.5"/>')
    for k in range(3):
        a(f'<rect x="{cx+h*0.07+k*h*0.055:.1f}" y="{by-h*0.69:.1f}" width="3.4" height="{h*0.07:.1f}" fill="{INSUL}" stroke="#94a3b8" stroke-width="0.6"/>')
    return pts


def wind_turbine(cx, by, h=180, rot=0, color="#e8eef5"):
    """Aerogerador de três pás. h = altura do cubo."""
    a(f'<path d="M{cx-h*0.022:.1f} {by} L{cx-h*0.011:.1f} {by-h:.1f} L{cx+h*0.011:.1f} {by-h:.1f} L{cx+h*0.022:.1f} {by} Z" fill="{color}" stroke="#64748b" stroke-width="1.4"/>')
    hx, hy = cx, by - h
    a(f'<rect x="{hx-h*0.04:.1f}" y="{hy-h*0.025:.1f}" width="{h*0.1:.1f}" height="{h*0.05:.1f}" rx="{h*0.02:.1f}" fill="{color}" stroke="#64748b" stroke-width="1.4"/>')
    L = h * 0.62
    for k in range(3):
        ang = math.radians(rot + k * 120 - 90)
        ex, ey = hx + L * math.cos(ang), hy + L * math.sin(ang)
        nx, ny = -math.sin(ang), math.cos(ang)
        wb = h * 0.022
        a(f'<path d="M{hx+nx*wb:.1f} {hy+ny*wb:.1f} L{ex:.1f} {ey:.1f} L{hx-nx*wb*0.4:.1f} {hy-ny*wb*0.4:.1f} Z" fill="{color}" stroke="#94a3b8" stroke-width="1.2" stroke-linejoin="round"/>')
    a(f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{h*0.03:.1f}" fill="#94a3b8"/>')


def dam(x, by, w, h, color="#94a3b8", water="#60a5fa"):
    """Barragem vista de lado: albufeira à esquerda, central à direita da parede."""
    ww = w * 0.16
    # albufeira
    a(f'<path d="M{x-w*0.55:.1f} {by-h*0.92:.1f} H{x+ww*0.2:.1f} V{by} H{x-w*0.55:.1f} Z" fill="{water}"/>')
    for i in range(3):
        a(f'<path d="M{x-w*0.5+i*w*0.17:.1f} {by-h*0.8:.1f} q8 -5 16 0 t16 0" stroke="#fff" stroke-width="2" fill="none" opacity="0.6"/>')
    # parede
    a(f'<path d="M{x:.1f} {by-h:.1f} H{x+ww:.1f} L{x+w*0.55:.1f} {by} H{x-w*0.05:.1f} Z" fill="{color}" stroke="{shade(color, .3)}" stroke-width="2" stroke-linejoin="round"/>')
    # conduta forçada e central
    a(f'<path d="M{x+ww*0.4:.1f} {by-h*0.7:.1f} L{x+w*0.46:.1f} {by-h*0.14:.1f}" stroke="#334155" stroke-width="{max(5, h*0.05):.1f}" stroke-linecap="round"/>')
    a(f'<rect x="{x+w*0.46:.1f}" y="{by-h*0.26:.1f}" width="{w*0.3:.1f}" height="{h*0.26:.1f}" rx="3" fill="#f1f5f9" stroke="#64748b" stroke-width="2"/>')
    a(f'<path d="M{x+w*0.55:.1f} {by-h*0.1:.1f} l-5 8 h4 l-1 6 l6 -9 h-4 z" fill="#d97706"/>')
    # rio a jusante
    a(f'<path d="M{x+w*0.55:.1f} {by} H{x+w*1.1:.1f} V{by-h*0.06:.1f} H{x+w*0.76:.1f} Z" fill="{water}" opacity="0.85"/>')


def cooling_tower(cx, by, w=90, h=130, color="#e2e8f0", steam=True):
    """Torre de arrefecimento (hiperboloide) com vapor."""
    t = w * 0.30
    a(f'<path d="M{cx-w/2:.1f} {by} C{cx-t:.1f} {by-h*0.45:.1f} {cx-t:.1f} {by-h*0.6:.1f} {cx-w*0.38:.1f} {by-h:.1f} H{cx+w*0.38:.1f} C{cx+t:.1f} {by-h*0.6:.1f} {cx+t:.1f} {by-h*0.45:.1f} {cx+w/2:.1f} {by} Z" fill="{color}" stroke="#94a3b8" stroke-width="2"/>')
    for k in (0.3, 0.55, 0.8):
        a(f'<path d="M{cx-w*0.43+k*8:.1f} {by-h*k:.1f} Q{cx:.1f} {by-h*k+6:.1f} {cx+w*0.43-k*8:.1f} {by-h*k:.1f}" stroke="#cbd5e1" stroke-width="1.4" fill="none"/>')
    if steam:
        for i, (dx, dy, r) in enumerate(((0, 20, 20), (18, 48, 24), (-6, 78, 28), (22, 110, 22))):
            a(f'<circle cx="{cx+dx:.1f}" cy="{by-h-dy*w/90:.1f}" r="{r*w/90:.1f}" fill="#fff" opacity="{0.9-0.15*i:.2f}"/>')


def thermal_plant(cx, by, s=1.0, smoke="#64748b", color="#94a3b8"):
    """Central térmica: edifício, caldeira e chaminé com fumo."""
    a(f'<rect x="{cx-70*s:.1f}" y="{by-56*s:.1f}" width="{110*s:.1f}" height="{56*s:.1f}" fill="#e2e8f0" stroke="{color}" stroke-width="2"/>')
    a(f'<rect x="{cx-58*s:.1f}" y="{by-76*s:.1f}" width="{40*s:.1f}" height="{20*s:.1f}" fill="#cbd5e1" stroke="{color}" stroke-width="2"/>')
    for i in range(3):
        a(f'<rect x="{cx-58*s+i*30*s:.1f}" y="{by-40*s:.1f}" width="{18*s:.1f}" height="{14*s:.1f}" fill="#64748b" opacity="0.6"/>')
    a(f'<path d="M{cx+52*s:.1f} {by} L{cx+56*s:.1f} {by-150*s:.1f} H{cx+72*s:.1f} L{cx+76*s:.1f} {by} Z" fill="#cbd5e1" stroke="{color}" stroke-width="2"/>')
    a(f'<rect x="{cx+56*s:.1f}" y="{by-150*s:.1f}" width="{16*s:.1f}" height="{8*s:.1f}" fill="#dc2626"/>')
    for i, (dx, dy, r) in enumerate(((2, 166, 14), (22, 188, 17), (50, 206, 20), (84, 220, 17))):
        a(f'<circle cx="{cx+64*s+dx*s:.1f}" cy="{by-dy*s:.1f}" r="{r*s:.1f}" fill="{smoke}" opacity="{0.8-0.15*i:.2f}"/>')


def solar_array(cx, by, w=200, h=70, color="#1d4ed8", rows=2, cols=4):
    """Painéis solares inclinados sobre suportes, vistos de lado e de frente."""
    cw = w / cols
    for r in range(rows):
        yb = by - r * h * 0.5
        for c in range(cols):
            x0 = cx - w / 2 + c * cw
            a(f'<path d="M{x0+4:.1f} {yb:.1f} L{x0+cw-4:.1f} {yb:.1f} L{x0+cw-10:.1f} {yb-h*0.5:.1f} L{x0+10:.1f} {yb-h*0.5:.1f} Z" fill="{color}" stroke="#bfdbfe" stroke-width="1.6" stroke-linejoin="round"/>')
            a(f'<path d="M{x0+cw/2:.1f} {yb:.1f} L{x0+cw/2:.1f} {yb-h*0.5:.1f} M{x0+7:.1f} {yb-h*0.25:.1f} H{x0+cw-7:.1f}" stroke="#93c5fd" stroke-width="1" opacity="0.8"/>')
            a(f'<path d="M{x0+cw/2:.1f} {yb:.1f} V{yb+h*0.12:.1f}" stroke="#64748b" stroke-width="2.4"/>')


def sea_turbine(cx, by, w=180, h=120, water="#3b82f6"):
    """Mar com uma turbina de marés no fundo e uma bóia de ondas à superfície."""
    a(f'<rect x="{cx-w/2:.1f}" y="{by-h:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" fill="{water}" opacity="0.35"/>')
    a(f'<path d="M{cx-w/2:.1f} {by-h*0.88:.1f} q12 -9 24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0" stroke="#fff" stroke-width="2.6" fill="none" opacity="0.85"/>')
    a(f'<path d="M{cx-w/2:.1f} {by:.1f} h{w:.1f} v-8 h-{w:.1f} z" fill="#78716c"/>')
    # turbina submarina: pilar e pás
    tx, ty = cx + w * 0.18, by - h * 0.46
    a(f'<rect x="{tx-3:.1f}" y="{ty:.1f}" width="6" height="{by-8-ty:.1f}" fill="#475569"/>')
    for k in range(3):
        ang = math.radians(k * 120 + 20)
        a(f'<path d="M{tx:.1f} {ty:.1f} L{tx+h*0.3*math.cos(ang):.1f} {ty+h*0.3*math.sin(ang):.1f}" stroke="#f1f5f9" stroke-width="7" stroke-linecap="round"/>')
    a(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="7" fill="#475569"/>')
    # bóia de ondas
    bx = cx - w * 0.28
    a(f'<rect x="{bx-9:.1f}" y="{by-h*0.98:.1f}" width="18" height="{h*0.2:.1f}" rx="7" fill="#ea580c"/>')
    a(f'<path d="M{bx:.1f} {by-h*0.78:.1f} V{by-8:.1f}" stroke="#475569" stroke-width="2" stroke-dasharray="4 3"/>')


def logs(cx, by, s=1.0, color="#92400e"):
    """Pilha de troncos."""
    for row, n in enumerate((3, 2)):
        for i in range(n):
            x = cx + (i - (n - 1) / 2) * 24 * s
            y = by - 10 * s - row * 19 * s
            a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{10*s:.1f}" fill="{color}" stroke="{shade(color, .3)}" stroke-width="1.6"/>')
            a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4.5*s:.1f}" fill="none" stroke="#fcd34d" stroke-width="1.2" opacity="0.7"/>')


def steam_vent(cx, by, s=1.0):
    """Fumarola geotérmica: tubo no chão e vapor."""
    a(f'<path d="M{cx-26*s:.1f} {by} Q{cx-10*s:.1f} {by-16*s:.1f} {cx:.1f} {by-30*s:.1f} Q{cx+10*s:.1f} {by-16*s:.1f} {cx+26*s:.1f} {by} Z" fill="#a8a29e" stroke="#78716c" stroke-width="1.6"/>')
    for i, (dx, dy, r) in enumerate(((0, 44, 10), (10, 66, 14), (-4, 92, 17))):
        a(f'<circle cx="{cx+dx*s:.1f}" cy="{by-dy*s:.1f}" r="{r*s:.1f}" fill="#fff" opacity="{0.95-0.2*i:.2f}"/>')


def bulb(cx, cy, r=14, on=True):
    """Lâmpada: acesa (com halo) ou apagada."""
    if on:
        a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*2.1:.1f}" fill="#fde047" opacity="0.25"/>')
    fill = "#fde047" if on else "#e2e8f0"
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="#a16207" stroke-width="{r*0.12:.1f}"/>')
    a(f'<path d="M{cx-r*0.55:.1f} {cy+r*0.8:.1f} h{r*1.1:.1f} v{r*0.9:.1f} h-{r*1.1:.1f} z" fill="#94a3b8"/>')
    if on:
        a(f'<path d="M{cx-r*0.4:.1f} {cy+r*0.2:.1f} l{r*0.4:.1f} -{r*0.5:.1f} l{r*0.4:.1f} {r*0.5:.1f}" fill="none" stroke="#a16207" stroke-width="{r*0.1:.1f}"/>')


def battery(cx, cy, s=1.0, color="#16a34a"):
    """Pilha/bateria com os polos + e -."""
    w, h = 64 * s, 34 * s
    a(f'<rect x="{cx-w/2:.1f}" y="{cy-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{5*s:.1f}" fill="#fff" stroke="{color}" stroke-width="{3*s:.1f}"/>')
    a(f'<rect x="{cx+w/2:.1f}" y="{cy-h*0.22:.1f}" width="{6*s:.1f}" height="{h*0.44:.1f}" rx="2" fill="{color}"/>')
    a(f'<rect x="{cx-w/2+5*s:.1f}" y="{cy-h/2+5*s:.1f}" width="{w*0.55:.1f}" height="{h-10*s:.1f}" rx="{3*s:.1f}" fill="{color}"/>')


def generator_symbol(cx, cy, r=22, color="#d97706", letter="G"):
    """Círculo com sinal ~ (símbolo de gerador)."""
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#fff" stroke="{color}" stroke-width="{r*0.13:.1f}"/>')
    a(f'<path d="M{cx-r*0.6:.1f} {cy:.1f} q{r*0.3:.1f} -{r*0.7:.1f} {r*0.6:.1f} 0 t{r*0.6:.1f} 0" fill="none" stroke="{color}" stroke-width="{r*0.13:.1f}" stroke-linecap="round"/>')


def smart_meter(cx, cy, s=1.0, color="#0e7490"):
    """Contador de eletricidade com visor."""
    w, h = 50 * s, 64 * s
    a(f'<rect x="{cx-w/2:.1f}" y="{cy-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{7*s:.1f}" fill="#f8fafc" stroke="{color}" stroke-width="{2.4*s:.1f}"/>')
    a(f'<rect x="{cx-w*0.36:.1f}" y="{cy-h*0.36:.1f}" width="{w*0.72:.1f}" height="{h*0.26:.1f}" rx="3" fill="#0f172a"/>')
    a(f'<text x="{cx:.1f}" y="{cy-h*0.16:.1f}" font-family="DejaVu Sans Mono, monospace" font-size="{h*0.19:.1f}" font-weight="700" fill="#4ade80" text-anchor="middle">0412</text>')
    a(f'<circle cx="{cx:.1f}" cy="{cy+h*0.14:.1f}" r="{w*0.24:.1f}" fill="none" stroke="{color}" stroke-width="{2*s:.1f}"/>')
    a(f'<path d="M{cx:.1f} {cy+h*0.14:.1f} l{w*0.15:.1f} -{h*0.07:.1f}" stroke="{color}" stroke-width="{2*s:.1f}" stroke-linecap="round"/>')
    a(f'<rect x="{cx-w*0.3:.1f}" y="{cy+h*0.34:.1f}" width="{w*0.6:.1f}" height="{h*0.06:.1f}" rx="2" fill="{color}" opacity="0.5"/>')


def breaker_panel(cx, cy, s=1.0, color="#475569"):
    """Quadro elétrico aberto, com fila de disjuntores."""
    w, h = 90 * s, 70 * s
    a(f'<rect x="{cx-w/2:.1f}" y="{cy-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{5*s:.1f}" fill="#f1f5f9" stroke="{color}" stroke-width="{2.4*s:.1f}"/>')
    a(f'<rect x="{cx-w*0.42:.1f}" y="{cy-h*0.34:.1f}" width="{w*0.84:.1f}" height="{h*0.12:.1f}" rx="2" fill="#cbd5e1"/>')
    for i in range(6):
        bx = cx - w * 0.42 + i * w * 0.14
        col = "#dc2626" if i == 0 else "#334155"
        a(f'<rect x="{bx:.1f}" y="{cy-h*0.12:.1f}" width="{w*0.12:.1f}" height="{h*0.42:.1f}" rx="2" fill="{col}"/>')
        a(f'<rect x="{bx+w*0.03:.1f}" y="{cy+h*0.02 if i % 2 else cy-h*0.04:.1f}" width="{w*0.06:.1f}" height="{h*0.1:.1f}" fill="#f8fafc"/>')
