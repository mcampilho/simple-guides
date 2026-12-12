"""Spaceflight: rocket, capsule with re-entry plasma, Space Shuttle, space station, astronaut, Sputnik.

All drawings are centred on (cx, cy), scale with `s` and can be rotated (`rot`, degrees, clockwise).
Local coordinates point "up" at the nose, so rot=90 makes the nose point right.
"""
import math

from core.svg import a
from .astronomy import _uid

_FLAME = ("#fbbf24", "#fff7c2")


def _open(cx, cy, s, rot):
    a(f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot:.1f}) scale({s:.3f})">')


def _close():
    a('</g>')


def flame(x, y, w, h, op=1.0):
    """Exhaust flame hanging down from (x, y), in the current local coordinates."""
    a(f'<path d="M{x-w:.1f},{y:.1f} Q{x:.1f},{y+h*1.5:.1f} {x+w:.1f},{y:.1f} Z" fill="{_FLAME[0]}" opacity="{op}"/>')
    a(f'<path d="M{x-w*0.55:.1f},{y:.1f} Q{x:.1f},{y+h:.1f} {x+w*0.55:.1f},{y:.1f} Z" fill="{_FLAME[1]}" opacity="{op}"/>')


def rocket(cx, cy, s=1.0, rot=0, fire=True, body="#f8fafc", accent="#e11d48", boosters=False):
    """Launch vehicle (about 160 units tall)."""
    _open(cx, cy, s, rot)
    if boosters:
        for sx in (-1, 1):
            x = sx * 20
            a(f'<rect x="{x-6:.1f}" y="-20" width="12" height="76" rx="3" fill="{body}" stroke="#94a3b8" stroke-width="1.5"/>')
            a(f'<path d="M{x-6:.1f},-20 Q{x:.1f},-40 {x+6:.1f},-20 Z" fill="{accent}"/>')
            if fire:
                flame(x, 56, 5, 22)
    if fire:
        flame(0, 60, 9, 34)
    a(f'<path d="M-12,38 L-28,68 L-12,60 Z M12,38 L28,68 L12,60 Z" fill="{accent}"/>')
    a(f'<rect x="-12" y="-60" width="24" height="120" rx="3" fill="{body}" stroke="#94a3b8" stroke-width="1.5"/>')
    a(f'<path d="M-12,-60 Q0,-104 12,-60 Z" fill="{accent}"/>')
    a(f'<circle cx="0" cy="-42" r="5" fill="#93c5fd" stroke="#64748b" stroke-width="1.2"/>')
    a('<rect x="-12" y="-6" width="24" height="5" fill="#cbd5e1"/>')
    a('<rect x="-12" y="30" width="24" height="5" fill="#cbd5e1"/>')
    _close()


def booster(cx, cy, s=1.0, rot=0, fire=False, legs=True, body="#f8fafc"):
    """First stage in the style of a reusable booster: slim body, grid fins and landing legs."""
    _open(cx, cy, s, rot)
    if fire:
        flame(0, 70, 8, 40)
    if legs:
        a('<path d="M-9,50 L-32,84 M9,50 L32,84" stroke="#64748b" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
        a('<path d="M-38,84 L-26,84 M26,84 L38,84" stroke="#334155" stroke-width="4" fill="none" stroke-linecap="round"/>')
    a(f'<rect x="-10" y="-70" width="20" height="140" rx="3" fill="{body}" stroke="#94a3b8" stroke-width="1.5"/>')
    a('<rect x="-10" y="-70" width="20" height="14" fill="#1e293b"/>')
    a('<rect x="-17" y="-62" width="7" height="12" fill="#475569"/><rect x="10" y="-62" width="7" height="12" fill="#475569"/>')
    a('<rect x="-10" y="60" width="20" height="10" fill="#334155"/>')
    _close()


def capsule(cx, cy, s=1.0, rot=0, shield=True):
    """Apollo-style capsule, apex up, heat shield at the bottom (about 70 units tall)."""
    _open(cx, cy, s, rot)
    a('<path d="M-9,-36 L9,-36 L30,26 L-30,26 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="2" stroke-linejoin="round"/>')
    a('<rect x="-9" y="-42" width="18" height="7" rx="2" fill="#94a3b8"/>')
    a('<circle cx="0" cy="-6" r="5" fill="#93c5fd" stroke="#64748b" stroke-width="1.5"/>')
    if shield:
        a('<path d="M-31,26 Q0,48 31,26 Z" fill="#44403c" stroke="#292524" stroke-width="1.5"/>')
    _close()


def plasma(cx, cy, s=1.0, rot=0, trail=260):
    """Glowing shock layer in front of a capsule moving "down" (local +y) and its wake behind it."""
    gid = _uid("pl")
    _open(cx, cy, s, rot)
    a(f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
      '<stop offset="0" stop-color="#f97316" stop-opacity="0"/>'
      '<stop offset="0.6" stop-color="#fb923c" stop-opacity="0.55"/>'
      '<stop offset="1" stop-color="#fde68a" stop-opacity="0.95"/></linearGradient></defs>')
    a(f'<path d="M-30,24 L-62,{-trail} L62,{-trail} L30,24 Z" fill="url(#{gid})"/>')
    a(f'<path d="M-18,24 L-30,{-trail*0.6:.1f} L30,{-trail*0.6:.1f} L18,24 Z" fill="url(#{gid})"/>')
    a('<path d="M-52,40 Q0,92 52,40 Q0,70 -52,40 Z" fill="#fde68a" opacity="0.9"/>')
    a('<path d="M-44,34 Q0,76 44,34" fill="none" stroke="#fff7c2" stroke-width="3" opacity="0.9"/>')
    a('<path d="M-62,44 Q0,112 62,44" fill="none" stroke="#f97316" stroke-width="2.5" opacity="0.8" stroke-dasharray="6 5"/>')
    _close()


def parachute(cx, cy, s=1.0, color="#f97316"):
    """Canopy with lines converging on (cx, cy + 70*s)."""
    _open(cx, cy, s, 0)
    a(f'<path d="M-46,0 Q0,-62 46,0 Q30,-8 15,0 Q0,-8 -15,0 Q-30,-8 -46,0 Z" fill="{color}" stroke="#7c2d12" stroke-width="1.5"/>')
    a('<path d="M-46,0 L0,72 M-15,0 L0,72 M15,0 L0,72 M46,0 L0,72" stroke="#475569" stroke-width="1.3" fill="none"/>')
    _close()


def shuttle(cx, cy, s=1.0, rot=0, gear=False):
    """Space Shuttle orbiter, side view, flying to the right (about 130 units long)."""
    _open(cx, cy, s, rot)
    a('<path d="M-52,8 L10,8 L-48,40 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round"/>')
    a('<path d="M-56,-8 L-44,-8 L-50,-36 L-62,-36 Z" fill="#f8fafc" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round"/>')
    a('<path d="M-60,10 L-60,-8 L22,-8 Q56,-6 66,6 L62,10 Z" fill="#f8fafc" stroke="#64748b" stroke-width="1.6" stroke-linejoin="round"/>')
    a('<path d="M-60,5 L63,5 L62,10 L-60,10 Z" fill="#1e293b"/>')
    a('<path d="M30,-6 L46,-5 L52,-1 L34,-1 Z" fill="#93c5fd" stroke="#64748b" stroke-width="1"/>')
    a('<rect x="-30" y="-8" width="46" height="3" fill="#cbd5e1"/>')
    for k in range(3):
        a(f'<path d="M-60,{-5+k*5} L-68,{-7+k*5.5} L-68,{-3+k*5.5} Z" fill="#475569"/>')
    if gear:
        a('<path d="M-20,10 L-20,24 M30,10 L30,24" stroke="#334155" stroke-width="3" fill="none"/><circle cx="-20" cy="26" r="3" fill="#1e293b"/><circle cx="30" cy="26" r="3" fill="#1e293b"/>')
    _close()


def station(cx, cy, s=1.0, rot=0):
    """Space station: central truss, modules and solar arrays (about 220 units wide)."""
    _open(cx, cy, s, rot)
    a('<line x1="-100" y1="0" x2="100" y2="0" stroke="#94a3b8" stroke-width="4"/>')
    for x in (-92, -64, 64, 92):
        for y in (-62, 6):
            a(f'<rect x="{x-8}" y="{y}" width="16" height="56" fill="#1e3a8a" stroke="#93c5fd" stroke-width="1.2"/>')
            a(f'<path d="M{x},{y} L{x},{y+56} M{x-8},{y+19} L{x+8},{y+19} M{x-8},{y+38} L{x+8},{y+38}" stroke="#60a5fa" stroke-width="0.8" fill="none"/>')
    a('<rect x="-34" y="-9" width="68" height="18" rx="5" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>')
    a('<rect x="-6" y="-26" width="12" height="52" rx="4" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>')
    a('<rect x="38" y="-6" width="26" height="12" rx="4" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>')
    a('<circle cx="-22" cy="0" r="4" fill="#fbbf24"/>')
    _close()


def astronaut(cx, cy, s=1.0, rot=0, suit="#f8fafc"):
    """Astronaut in a spacesuit (about 90 units tall)."""
    _open(cx, cy, s, rot)
    a(f'<rect x="-22" y="-26" width="14" height="38" rx="6" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>')
    a(f'<path d="M-14,12 L-16,42 L-6,42 L0,18 L6,42 L16,42 L14,12 Z" fill="{suit}" stroke="#64748b" stroke-width="1.5" stroke-linejoin="round"/>')
    a(f'<rect x="-14" y="-28" width="28" height="44" rx="9" fill="{suit}" stroke="#64748b" stroke-width="1.5"/>')
    a(f'<path d="M12,-20 L30,-6 L25,2 L10,-8 Z" fill="{suit}" stroke="#64748b" stroke-width="1.5" stroke-linejoin="round"/>')
    a(f'<path d="M-12,-20 L-28,-2 L-22,6 L-10,-8 Z" fill="{suit}" stroke="#64748b" stroke-width="1.5" stroke-linejoin="round"/>')
    a(f'<circle cx="0" cy="-42" r="15" fill="{suit}" stroke="#64748b" stroke-width="1.5"/>')
    a('<ellipse cx="3" cy="-42" rx="10" ry="9" fill="#d97706" stroke="#92400e" stroke-width="1.2"/>')
    a('<ellipse cx="0" cy="-45" rx="4" ry="3" fill="#fde68a" opacity="0.7"/>')
    a('<rect x="-7" y="-4" width="14" height="8" rx="2" fill="#dc2626"/>')
    _close()


def sputnik(cx, cy, s=1.0):
    """Sputnik 1: polished sphere with four swept-back antennas."""
    _open(cx, cy, s, 0)
    for dy, ang in ((-8, -12), (-3, -4), (3, 4), (8, 12)):
        a(f'<line x1="0" y1="{dy}" x2="-72" y2="{dy*3+ang*1.2:.1f}" stroke="#cbd5e1" stroke-width="1.6"/>')
    a('<circle cx="0" cy="0" r="22" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/>')
    a('<ellipse cx="-7" cy="-8" rx="8" ry="5" fill="#fff" opacity="0.7"/>')
    _close()


def dog(cx, cy, s=1.0):
    """Simple dog face (Laika, Belka and Strelka)."""
    _open(cx, cy, s, 0)
    a('<path d="M-26,-16 Q-40,-6 -34,24 Q-24,20 -20,6 Z" fill="#78350f"/>')
    a('<path d="M26,-16 Q40,-6 34,24 Q24,20 20,6 Z" fill="#78350f"/>')
    a('<ellipse cx="0" cy="0" rx="26" ry="28" fill="#fde68a" stroke="#92400e" stroke-width="2"/>')
    a('<ellipse cx="0" cy="12" rx="13" ry="10" fill="#fff7ed"/>')
    a('<circle cx="-9" cy="-6" r="3" fill="#1e293b"/><circle cx="9" cy="-6" r="3" fill="#1e293b"/>')
    a('<ellipse cx="0" cy="7" rx="4.5" ry="3.2" fill="#1e293b"/>')
    _close()


def chimp(cx, cy, s=1.0):
    """Simple chimpanzee face (Ham and Enos)."""
    _open(cx, cy, s, 0)
    a('<circle cx="-27" cy="0" r="10" fill="#78350f" stroke="#451a03" stroke-width="1.5"/><circle cx="27" cy="0" r="10" fill="#78350f" stroke="#451a03" stroke-width="1.5"/>')
    a('<ellipse cx="0" cy="0" rx="25" ry="28" fill="#78350f" stroke="#451a03" stroke-width="1.5"/>')
    a('<ellipse cx="0" cy="6" rx="17" ry="19" fill="#fcd9b6"/>')
    a('<circle cx="-7" cy="-4" r="2.8" fill="#1e293b"/><circle cx="7" cy="-4" r="2.8" fill="#1e293b"/>')
    a('<path d="M-6,14 Q0,19 6,14" stroke="#7c2d12" stroke-width="2" fill="none" stroke-linecap="round"/>')
    _close()


def cat(cx, cy, s=1.0):
    """Simple cat face (Félicette)."""
    _open(cx, cy, s, 0)
    a('<path d="M-26,-6 L-24,-34 L-8,-20 Z M26,-6 L24,-34 L8,-20 Z" fill="#475569" stroke="#1e293b" stroke-width="1.5" stroke-linejoin="round"/>')
    a('<ellipse cx="0" cy="0" rx="27" ry="24" fill="#64748b" stroke="#1e293b" stroke-width="1.5"/>')
    a('<ellipse cx="-9" cy="-3" rx="4" ry="5" fill="#bef264"/><ellipse cx="9" cy="-3" rx="4" ry="5" fill="#bef264"/>')
    a('<ellipse cx="-9" cy="-3" rx="1.4" ry="4" fill="#1e293b"/><ellipse cx="9" cy="-3" rx="1.4" ry="4" fill="#1e293b"/>')
    a('<path d="M-3,8 L3,8 L0,12 Z" fill="#f9a8d4"/>')
    a('<path d="M-20,8 L-34,6 M-20,12 L-34,14 M20,8 L34,6 M20,12 L34,14" stroke="#e2e8f0" stroke-width="1.2"/>')
    _close()


def fly(cx, cy, s=1.0):
    """Fruit fly."""
    _open(cx, cy, s, 0)
    a('<ellipse cx="-14" cy="-10" rx="18" ry="8" fill="#e0f2fe" stroke="#7dd3fc" stroke-width="1.2" transform="rotate(-25 -14 -10)"/>')
    a('<ellipse cx="14" cy="-10" rx="18" ry="8" fill="#e0f2fe" stroke="#7dd3fc" stroke-width="1.2" transform="rotate(25 14 -10)"/>')
    a('<ellipse cx="0" cy="6" rx="9" ry="16" fill="#a16207" stroke="#451a03" stroke-width="1.2"/>')
    a('<circle cx="0" cy="-12" r="7" fill="#a16207" stroke="#451a03" stroke-width="1.2"/>')
    a('<circle cx="-3.5" cy="-13" r="2.4" fill="#dc2626"/><circle cx="3.5" cy="-13" r="2.4" fill="#dc2626"/>')
    _close()


def earth_horizon(x, y, w, h, cy, r, glow="#60a5fa"):
    """Big Earth whose curve crosses a panel (x, y, w, h); cy = y of the Earth centre (below the panel)."""
    cid = _uid("hz")
    cx = x + w / 2
    a(f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18"/></clipPath></defs>')
    a(f'<g clip-path="url(#{cid})">')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r+16}" fill="{glow}" opacity="0.18"/>')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r+7}" fill="{glow}" opacity="0.28"/>')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="#2563eb"/>')
    top = cy - r
    for dx, dy, rx, ry, rot in ((-0.22, 0.05, 0.16, 0.035, -8), (0.1, 0.09, 0.2, 0.04, 6), (0.36, 0.2, 0.12, 0.05, 20),
                                (-0.45, 0.28, 0.14, 0.06, -25)):
        a(f'<ellipse cx="{cx+dx*r:.1f}" cy="{top+dy*r:.1f}" rx="{rx*r:.1f}" ry="{ry*r:.1f}" fill="#22a35a" transform="rotate({rot} {cx+dx*r:.1f} {top+dy*r:.1f})"/>')
    for dx, dy, rx, ry in ((-0.05, 0.03, 0.22, 0.012), (0.24, 0.13, 0.16, 0.01), (-0.35, 0.16, 0.18, 0.012), (0.02, 0.2, 0.25, 0.012)):
        a(f'<ellipse cx="{cx+dx*r:.1f}" cy="{top+dy*r:.1f}" rx="{rx*r:.1f}" ry="{ry*r:.1f}" fill="#f1f5f9" opacity="0.8"/>')
    a('</g>')


def arc_point(cx, cy, r, deg):
    """Point on a circle (0 = right, 90 = down), as a tuple."""
    t = math.radians(deg)
    return cx + r * math.cos(t), cy + r * math.sin(t)


def voyager(cx, cy, s=1.0, rot=0):
    """Voyager probe: big dish, instrument boom, generator boom and small antenna (about 150 units wide)."""
    _open(cx, cy, s, rot)
    a('<line x1="0" y1="10" x2="-70" y2="46" stroke="#94a3b8" stroke-width="3"/>')
    a('<line x1="0" y1="10" x2="62" y2="-34" stroke="#94a3b8" stroke-width="3"/>')
    a('<line x1="0" y1="10" x2="40" y2="60" stroke="#94a3b8" stroke-width="3"/>')
    a('<rect x="-84" y="40" width="20" height="14" rx="3" fill="#fbbf24" stroke="#92400e" stroke-width="1.5"/>')
    a('<rect x="58" y="-42" width="16" height="14" rx="3" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>')
    a('<rect x="34" y="56" width="16" height="12" rx="3" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>')
    a('<path d="M-40,-6 Q0,-62 40,-6 Q0,10 -40,-6 Z" fill="#f8fafc" stroke="#64748b" stroke-width="2" stroke-linejoin="round"/>')
    a('<line x1="0" y1="-34" x2="0" y2="-52" stroke="#cbd5e1" stroke-width="2"/><circle cx="0" cy="-54" r="3" fill="#cbd5e1"/>')
    a('<rect x="-12" y="6" width="24" height="16" rx="3" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5"/>')
    _close()
