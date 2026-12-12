"""Biologia: vírus, células, anticorpos e o revestimento das vias respiratórias."""
import math

from nucleo.svg import a


def tint(color, f):
    """Mistura a cor com branco (f=0 cor original, f=1 branco)."""
    c = color.lstrip("#")
    r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % tuple(int(v + (255 - v) * f) for v in (r, g, b))


def shade(color, f):
    """Escurece a cor (f=0 original, f=1 preto)."""
    c = color.lstrip("#")
    r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % tuple(int(v * (1 - f)) for v in (r, g, b))


def virus(cx, cy, r, color, spikes=12, face=False, op=1.0, rot=0):
    """Partícula viral: esfera com espículas. face=True desenha uma cara zangada."""
    o = f' opacity="{op}"' if op != 1 else ""
    a(f'<g{o}>')
    for k in range(spikes):
        ang = math.radians(rot + 360 * k / spikes)
        x1, y1 = cx + r * 0.9 * math.cos(ang), cy + r * 0.9 * math.sin(ang)
        x2, y2 = cx + r * 1.32 * math.cos(ang), cy + r * 1.32 * math.sin(ang)
        a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{shade(color, .25)}" stroke-width="{max(1.2, r*0.12):.1f}" stroke-linecap="round"/>')
        a(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="{max(1.6, r*0.16):.1f}" fill="{color}"/>')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{tint(color, .15)}" stroke="{shade(color, .25)}" stroke-width="{max(1.2, r*0.09):.1f}"/>')
    if face and r >= 9:
        e = r * 0.3
        for sx in (-1, 1):
            a(f'<circle cx="{cx+sx*e:.1f}" cy="{cy-r*0.02:.1f}" r="{r*0.17:.1f}" fill="#fff"/>')
            a(f'<circle cx="{cx+sx*e:.1f}" cy="{cy+r*0.03:.1f}" r="{r*0.08:.1f}" fill="#1f2937"/>')
            a(f'<line x1="{cx+sx*e*1.9:.1f}" y1="{cy-r*0.32:.1f}" x2="{cx+sx*e*0.3:.1f}" y2="{cy-r*0.16:.1f}" stroke="#1f2937" stroke-width="{max(1.2, r*0.1):.1f}" stroke-linecap="round"/>')
        a(f'<path d="M{cx-r*0.28:.1f},{cy+r*0.45:.1f} Q{cx:.1f},{cy+r*0.28:.1f} {cx+r*0.28:.1f},{cy+r*0.45:.1f}" fill="none" stroke="#1f2937" stroke-width="{max(1.2, r*0.08):.1f}" stroke-linecap="round"/>')
    else:
        for (dx, dy) in ((-.3, -.2), (.25, -.3), (.05, .3), (-.35, .3), (.38, .15)):
            a(f'<circle cx="{cx+dx*r:.1f}" cy="{cy+dy*r:.1f}" r="{r*0.11:.1f}" fill="{shade(color, .1)}" fill-opacity="0.6"/>')
    a('</g>')


def antibody(cx, cy, s, color, angle=0):
    """Anticorpo em forma de Y (s ≈ altura/30). angle roda em graus (0 = braços para cima)."""
    a(f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({angle}) scale({s})">')
    a(f'<path d="M0,14 L0,1 M0,1 L-9,-11 M0,1 L9,-11" stroke="{color}" stroke-width="4.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    a(f'<path d="M-9,-11 L-12,-15 M9,-11 L12,-15" stroke="{tint(color, .45)}" stroke-width="4.4" fill="none" stroke-linecap="round"/>')
    a('</g>')


def cell(cx, cy, r, color, nucleus=True, op=1.0):
    """Célula genérica: membrana e núcleo."""
    o = f' opacity="{op}"' if op != 1 else ""
    a(f'<g{o}><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{tint(color, .82)}" stroke="{color}" stroke-width="2.2"/>')
    if nucleus:
        a(f'<circle cx="{cx+r*0.12:.1f}" cy="{cy+r*0.08:.1f}" r="{r*0.38:.1f}" fill="{tint(color, .45)}"/>')
    a('</g>')


def epithelium(x, y, w, h, n, color="#e11d48", infected=(), shield=(), mucus=True, cilia=True, dead=()):
    """Revestimento das vias respiratórias visto em corte.

    x, y = canto superior esquerdo das células; w, h = tamanho da fila; n células.
    infected / shield / dead = índices das células infetadas, protegidas (estado antiviral) ou destruídas.
    """
    cw = w / n
    if mucus:
        a(f'<path d="M{x},{y-34} ' + " ".join(
            f'Q{x+cw*(i+0.5):.1f},{y-46 if i % 2 else y-26} {x+cw*(i+1):.1f},{y-34}' for i in range(n)) +
          f' L{x+w},{y-4} L{x},{y-4} Z" fill="#a3e635" fill-opacity="0.22"/>')
    for i in range(n):
        cx0 = x + i * cw
        if i in dead:
            a(f'<rect x="{cx0+4:.1f}" y="{y+h*0.45:.1f}" width="{cw-8:.1f}" height="{h*0.55:.1f}" rx="8" fill="#e5e7eb" stroke="#9ca3af" stroke-width="1.5" stroke-dasharray="4 4"/>')
            continue
        fill = "#fde2e4" if i not in infected else "#fecaca"
        stroke = "#f9a8b4" if i not in infected else "#dc2626"
        a(f'<rect x="{cx0+2:.1f}" y="{y:.1f}" width="{cw-4:.1f}" height="{h:.1f}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        a(f'<ellipse cx="{cx0+cw/2:.1f}" cy="{y+h*0.62:.1f}" rx="{cw*0.2:.1f}" ry="{h*0.15:.1f}" fill="{"#f472b6" if i not in infected else "#ef4444"}" fill-opacity="0.55"/>')
        if cilia and i not in infected:
            for k in range(5):
                xx = cx0 + cw * (0.18 + 0.16 * k)
                a(f'<path d="M{xx:.1f},{y:.1f} q3,-8 0,-15" stroke="#f472b6" stroke-width="1.8" fill="none" stroke-linecap="round"/>')
        if i in shield:
            a(f'<rect x="{cx0+2:.1f}" y="{y:.1f}" width="{cw-4:.1f}" height="{h:.1f}" rx="10" fill="none" stroke="#7c3aed" stroke-width="3.5" stroke-dasharray="7 4"/>')
