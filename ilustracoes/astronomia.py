"""Astronomia: Sol, Terra (dia e noite, eixo inclinado), Lua (iluminação e fases), estrelas e órbitas."""
import math
import random

from nucleo.svg import a, add_marker, rect
from .biologia import tint, shade

SPACE = "#0b1430"
for _c in ("#fde68a", "#e2e8f0", "#94a3b8"):
    add_marker(_c)
_ids = [0]


def _uid(p):
    _ids[0] += 1
    return f"{p}{_ids[0]}"


def space(x, y, w, h, r=18, seed=1, n=None):
    """Painel de céu escuro com estrelas."""
    rect(x, y, w, h, SPACE, None, 0, r)
    stars(x + 6, y + 6, w - 12, h - 12, n or int(w * h / 2600), seed)


def stars(x, y, w, h, n=60, seed=1):
    rnd = random.Random(seed)
    for _ in range(n):
        sx, sy = x + rnd.random() * w, y + rnd.random() * h
        rr = rnd.choice((0.7, 0.9, 1.1, 1.5))
        a(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{rr}" fill="#fff" opacity="{rnd.uniform(.35, .9):.2f}"/>')


def sun(cx, cy, r, rays=True):
    gid = _uid("sun")
    a(f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="#fff7c2"/><stop offset="0.55" stop-color="#fcd34d"/><stop offset="1" stop-color="#f59e0b"/></radialGradient></defs>')
    if rays:
        a(f'<circle cx="{cx}" cy="{cy}" r="{r*1.45:.1f}" fill="#fbbf24" opacity="0.12"/>')
        a(f'<circle cx="{cx}" cy="{cy}" r="{r*1.2:.1f}" fill="#fbbf24" opacity="0.18"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{gid})"/>')


def _shade_half(cx, cy, r, sun_deg, dark, op):
    """Escurece a metade oposta ao Sol (sun_deg: 0 = Sol à direita, 180 = à esquerda)."""
    cid = _uid("clip")
    a(f'<defs><clipPath id="{cid}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/></clipPath></defs>')
    a(f'<g clip-path="url(#{cid})"><rect x="{cx-r-1:.1f}" y="{cy-r-1:.1f}" width="{r+1:.1f}" height="{2*r+2:.1f}" fill="{dark}" opacity="{op}" transform="rotate({sun_deg:.1f} {cx:.1f} {cy:.1f})"/></g>')


def earth(cx, cy, r, sun_deg=180, tilt=0, axis=True, night=True, equator=True, spin=False):
    """Terra com continentes simplificados, lado noturno, eixo inclinado (tilt em graus, + = topo para a direita)."""
    cid = _uid("ec")
    a(f'<defs><clipPath id="{cid}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/></clipPath></defs>')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#2563eb"/>')
    a(f'<g clip-path="url(#{cid})" transform="rotate({tilt} {cx:.1f} {cy:.1f})">')
    for dx, dy, rx, ry, rot in ((-0.42, -0.3, 0.32, 0.22, -20), (-0.25, 0.25, 0.18, 0.32, 15), (0.25, -0.28, 0.38, 0.2, 10),
                                (0.32, 0.18, 0.2, 0.3, -10), (0.65, 0.5, 0.16, 0.1, 0)):
        a(f'<ellipse cx="{cx+dx*r:.1f}" cy="{cy+dy*r:.1f}" rx="{rx*r:.1f}" ry="{ry*r:.1f}" fill="#22a35a" transform="rotate({rot} {cx+dx*r:.1f} {cy+dy*r:.1f})"/>')
    a(f'<ellipse cx="{cx:.1f}" cy="{cy-r*0.93:.1f}" rx="{r*0.45:.1f}" ry="{r*0.16:.1f}" fill="#f1f5f9"/>')
    a(f'<ellipse cx="{cx:.1f}" cy="{cy+r*0.95:.1f}" rx="{r*0.5:.1f}" ry="{r*0.14:.1f}" fill="#f1f5f9"/>')
    if equator:
        a(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r:.1f}" ry="{r*0.16:.1f}" fill="none" stroke="#fde68a" stroke-width="{max(1, r*0.03):.1f}" stroke-dasharray="{r*0.1:.1f} {r*0.06:.1f}" opacity="0.8"/>')
    a('</g>')
    if night:
        _shade_half(cx, cy, r, sun_deg, "#020617", 0.62)
    if axis:
        t = math.radians(tilt)
        dx, dy = math.sin(t) * r * 1.35, -math.cos(t) * r * 1.35
        a(f'<line x1="{cx-dx:.1f}" y1="{cy-dy:.1f}" x2="{cx+dx:.1f}" y2="{cy+dy:.1f}" stroke="#e11d48" stroke-width="{max(1.5, r*0.04):.1f}" stroke-linecap="round"/>')
        a(f'<circle cx="{cx+dx:.1f}" cy="{cy+dy:.1f}" r="{max(2, r*0.05):.1f}" fill="#e11d48"/>')
        if spin:
            # seta curva de rotação perto do polo norte (sentido anti-horário visto de cima)
            px, py = cx + dx * 0.88, cy + dy * 0.88
            rr = r * 0.28
            a(f'<g transform="rotate({tilt} {px:.1f} {py:.1f})"><path d="M{px+rr:.1f} {py:.1f} A{rr:.1f} {rr*0.38:.1f} 0 1 1 {px-rr*0.7:.1f} {py+rr*0.3:.1f}" fill="none" stroke="#fde68a" stroke-width="{max(1.5, r*0.035):.1f}" marker-end="url(#ah-fde68a)"/></g>')


def moon(cx, cy, r, sun_deg=180, night=True, mark=False):
    """Lua vista do espaço, com crateras e lado noturno. mark=True pinta a face virada para a Terra."""
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#d6d3d1"/>')
    for dx, dy, rr in ((-0.3, -0.25, 0.2), (0.25, 0.1, 0.25), (-0.1, 0.4, 0.14), (0.35, -0.4, 0.1)):
        a(f'<circle cx="{cx+dx*r:.1f}" cy="{cy+dy*r:.1f}" r="{rr*r:.1f}" fill="#a8a29e" opacity="0.7"/>')
    if night:
        _shade_half(cx, cy, r, sun_deg, "#020617", 0.68)


def moon_phase(cx, cy, r, p, south=False, dark="#334155", lit="#f5f5f4"):
    """Lua como se vê da Terra. p: 0 nova, 0.25 quarto crescente, 0.5 cheia, 0.75 quarto minguante.
    No hemisfério norte a parte iluminada cresce pela direita."""
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{dark}"/>')
    p = p % 1.0
    if abs(p) < 1e-3:
        a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="none" stroke="#64748b" stroke-width="1.2"/>')
        return
    waxing = p < 0.5
    right = waxing != south          # lado iluminado
    k = math.cos(2 * math.pi * p)    # 1 nova, 0 quarto, -1 cheia
    rx = abs(k) * r
    top, bot = (cx, cy - r), (cx, cy + r)
    # meia-lua do lado iluminado
    s1 = 1 if right else 0
    # terminador: elipse; crescente (k>0) curva para o lado iluminado, gibosa (k<0) para o lado escuro
    gibbous = k < 0
    s2 = (0 if right else 1) if not gibbous else (1 if right else 0)
    if rx < 0.5:
        d = f"M{top[0]:.1f} {top[1]:.1f} A{r:.1f} {r:.1f} 0 0 {s1} {bot[0]:.1f} {bot[1]:.1f} Z"
    else:
        d = f"M{top[0]:.1f} {top[1]:.1f} A{r:.1f} {r:.1f} 0 0 {s1} {bot[0]:.1f} {bot[1]:.1f} A{rx:.1f} {r:.1f} 0 0 {s2} {top[0]:.1f} {top[1]:.1f} Z"
    a(f'<path d="{d}" fill="{lit}"/>')
    for dx, dy, rr in ((-0.3, -0.2, 0.17), (0.2, 0.15, 0.2), (-0.05, 0.45, 0.11)):
        a(f'<circle cx="{cx+dx*r:.1f}" cy="{cy+dy*r:.1f}" r="{rr*r:.1f}" fill="#94a3b8" opacity="0.18"/>')


def orbit(cx, cy, rx, ry, color="#94a3b8", w=2, dash="7 6", op=0.8):
    a(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="none" stroke="{color}" stroke-width="{w}" stroke-dasharray="{dash}" opacity="{op}"/>')


def rays(x1, y1, x2, y2, n=5, spread=40, color="#fde68a", op=0.5, w=2):
    """Feixe de raios de luz paralelos de (x1,y1) para (x2,y2)."""
    ang = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(ang), math.cos(ang)
    for k in range(n):
        o = (k - (n - 1) / 2) * spread / max(1, n - 1)
        a(f'<line x1="{x1+nx*o:.1f}" y1="{y1+ny*o:.1f}" x2="{x2+nx*o:.1f}" y2="{y2+ny*o:.1f}" stroke="{color}" stroke-width="{w}" opacity="{op}"/>')
