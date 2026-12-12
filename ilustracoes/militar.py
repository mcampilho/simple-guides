"""Elementos militares genéricos: capacete, estrelas, sirene, quartel, fábrica, medalha, mira."""
from nucleo.svg import a

OLIVE = "#4d5b2e"


def helmet(cx, top, w, band=None, color=OLIVE):
    """Capacete militar. top = altura da cúpula; w = largura da aba."""
    h = w * 0.42
    a(f'<path d="M{cx-w*0.42:.1f},{top+h:.1f} Q{cx-w*0.42:.1f},{top:.1f} {cx:.1f},{top:.1f} Q{cx+w*0.42:.1f},{top:.1f} {cx+w*0.42:.1f},{top+h:.1f} Z" fill="{color}" stroke="#2f3a1c" stroke-width="1.5"/>')
    a(f'<rect x="{cx-w/2:.1f}" y="{top+h-w*0.03:.1f}" width="{w:.1f}" height="{w*0.09:.1f}" rx="{w*0.04:.1f}" fill="#3d4825"/>')
    if band:
        a(f'<path d="M{cx-w*0.4:.1f},{top+h*0.72:.1f} L{cx+w*0.4:.1f},{top+h*0.72:.1f}" stroke="{band}" stroke-width="{w*0.08:.1f}"/>')
    a(f'<path d="M{cx-w*0.22:.1f},{top+h*0.3:.1f} Q{cx-w*0.1:.1f},{top+h*0.08:.1f} {cx+w*0.05:.1f},{top+h*0.12:.1f}" stroke="#fff" stroke-opacity="0.25" stroke-width="{w*0.05:.1f}" fill="none" stroke-linecap="round"/>')


def star(cx, cy, r, color="#facc15"):
    import math
    pts = []
    for k in range(10):
        ang = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append(f"{cx+rr*math.cos(ang):.1f},{cy+rr*math.sin(ang):.1f}")
    a(f'<polygon points="{" ".join(pts)}" fill="{color}" stroke="#a16207" stroke-width="0.8"/>')


def siren(cx, cy, s, color="#db2777"):
    """Sirene de alarme com ondas."""
    a(f'<g transform="translate({cx:.1f},{cy:.1f}) scale({s})">')
    a(f'<rect x="-16" y="4" width="32" height="8" rx="2" fill="#334155"/>')
    a(f'<path d="M-12,4 L-12,-6 Q-12,-18 0,-18 Q12,-18 12,-6 L12,4 Z" fill="{color}"/>')
    a('<rect x="-6" y="-12" width="5" height="10" rx="2" fill="#fff" fill-opacity="0.5"/>')
    for k, r in enumerate((20, 28)):
        a(f'<path d="M{-r},{-8-k*3} Q{-r-4},{-16} {-r+2},{-24-k*3}" stroke="{color}" stroke-width="2.4" fill="none" stroke-linecap="round" opacity="{0.9-k*0.3}"/>')
        a(f'<path d="M{r},{-8-k*3} Q{r+4},{-16} {r-2},{-24-k*3}" stroke="{color}" stroke-width="2.4" fill="none" stroke-linecap="round" opacity="{0.9-k*0.3}"/>')
    a('</g>')


def fort(cx, by, w, h, color, flag=None):
    """Quartel-general: edifício com ameias e bandeira. by = base."""
    x, y = cx - w / 2, by - h
    m = w / 9
    pts = [f"{x},{by}", f"{x},{y}"]
    for k in range(9):
        xx = x + k * m
        if k % 2 == 0:
            pts += [f"{xx},{y}", f"{xx},{y-m*0.7}", f"{xx+m},{y-m*0.7}", f"{xx+m},{y}"]
    pts += [f"{x+w},{y}", f"{x+w},{by}"]
    a(f'<polygon points="{" ".join(pts)}" fill="{color}" fill-opacity="0.14" stroke="{color}" stroke-width="2.5" stroke-linejoin="round"/>')
    a(f'<path d="M{cx-w*0.1:.1f},{by} L{cx-w*0.1:.1f},{by-h*0.38:.1f} Q{cx:.1f},{by-h*0.55:.1f} {cx+w*0.1:.1f},{by-h*0.38:.1f} L{cx+w*0.1:.1f},{by} Z" fill="{color}" fill-opacity="0.5"/>')
    if flag:
        fx = cx + w * 0.3
        a(f'<line x1="{fx:.1f}" y1="{y-m*0.7:.1f}" x2="{fx:.1f}" y2="{y-m*0.7-h*0.5:.1f}" stroke="#334155" stroke-width="2.2"/>')
        a(f'<path d="M{fx:.1f},{y-m*0.7-h*0.5:.1f} l{h*0.32:.1f},{h*0.08:.1f} l-{h*0.32:.1f},{h*0.08:.1f} Z" fill="{flag}"/>')


def factory(cx, by, w, h, color):
    """Fábrica com telhado em serra e chaminé. by = base."""
    x, y = cx - w / 2, by - h
    a(f'<path d="M{x},{by} L{x},{y} L{x+w*0.25},{y-h*0.3} L{x+w*0.25},{y} L{x+w*0.5},{y-h*0.3} L{x+w*0.5},{y} L{x+w*0.75},{y-h*0.3} L{x+w*0.75},{y} L{x+w},{y} L{x+w},{by} Z" fill="{color}" fill-opacity="0.15" stroke="{color}" stroke-width="2.5" stroke-linejoin="round"/>')
    a(f'<rect x="{x+w*0.82:.1f}" y="{y-h*0.6:.1f}" width="{w*0.1:.1f}" height="{h*0.6:.1f}" fill="{color}"/>')
    for k in range(3):
        a(f'<rect x="{x+w*(0.1+k*0.25):.1f}" y="{y+h*0.3:.1f}" width="{w*0.14:.1f}" height="{h*0.3:.1f}" rx="2" fill="{color}" fill-opacity="0.55"/>')


def medal(cx, cy, r, color="#ca8a04", ribbon="#2563eb"):
    a(f'<path d="M{cx-r*0.6:.1f},{cy-r*2.2:.1f} L{cx-r*0.1:.1f},{cy-r*0.8:.1f} L{cx+r*0.1:.1f},{cy-r*0.8:.1f} L{cx+r*0.6:.1f},{cy-r*2.2:.1f} Z" fill="{ribbon}"/>')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#facc15" stroke="{color}" stroke-width="2"/>')
    star(cx, cy, r * 0.55, "#fff7ae")


def crosshair(cx, cy, r, color):
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="{color}" stroke-width="2.2"/>')
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        a(f'<line x1="{cx+dx*r*0.45:.1f}" y1="{cy+dy*r*0.45:.1f}" x2="{cx+dx*r*1.35:.1f}" y2="{cy+dy*r*1.35:.1f}" stroke="{color}" stroke-width="2.2" stroke-linecap="round"/>')
