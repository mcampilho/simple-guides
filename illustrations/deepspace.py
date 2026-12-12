"""Deep space: planets, stars, galaxies, nebulae, black hole, comet, asteroid, telescopes, probes and a rover.

Like `spaceflight`, every drawing is centred on (cx, cy), scales with `s` (or its radius) and, where it makes
sense, can be rotated with `rot` (degrees, clockwise).
"""
import math
import random

from core.svg import a
from .astronomy import _uid
from .spaceflight import _open, _close


def world(cx, cy, r, color="#3b82f6", bands=None, ring=None, light=True, tilt=0):
    """Round planet with a soft light on its upper left. `bands` = list of (offset -1..1, thickness, colour);
    `ring` = colour of a ring (drawn behind and in front)."""
    gid, cid = _uid("pl"), _uid("plc")
    if ring:
        a(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r*2.0:.1f}" ry="{r*0.55:.1f}" fill="none" stroke="{ring}" stroke-width="{r*0.28:.1f}" '
          f'opacity="0.55" transform="rotate({tilt} {cx:.1f} {cy:.1f})"/>')
    a(f'<defs><radialGradient id="{gid}" cx="0.35" cy="0.3" r="0.85"><stop offset="0" stop-color="#fff" stop-opacity="0.55"/>'
      f'<stop offset="0.45" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.35"/></radialGradient>'
      f'<clipPath id="{cid}"><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/></clipPath></defs>')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{color}"/>')
    if bands:
        a(f'<g clip-path="url(#{cid})">')
        for off, th, col in bands:
            a(f'<rect x="{cx-r:.1f}" y="{cy+off*r-th*r/2:.1f}" width="{2*r:.1f}" height="{th*r:.1f}" fill="{col}" opacity="0.8"/>')
        a('</g>')
    if light:
        a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="url(#{gid})"/>')
    if ring:
        a(f'<path d="M{cx-r*2.0:.1f},{cy:.1f} A{r*2.0:.1f},{r*0.55:.1f} 0 0 0 {cx+r*2.0:.1f},{cy:.1f}" fill="none" stroke="{ring}" '
          f'stroke-width="{r*0.28:.1f}" opacity="0.85" transform="rotate({tilt} {cx:.1f} {cy:.1f})"/>')


def star_ball(cx, cy, r, color="#fde68a", glow=True):
    """A star: bright disc with a soft halo."""
    gid = _uid("st")
    if glow:
        a(f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="{color}" stop-opacity="0.75"/>'
          f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>')
        a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*2.4:.1f}" fill="url(#{gid})"/>')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{color}"/>')
    a(f'<circle cx="{cx-r*0.2:.1f}" cy="{cy-r*0.2:.1f}" r="{r*0.55:.1f}" fill="#fff" opacity="0.55"/>')


def spiral_galaxy(cx, cy, w, rot=0, tilt=0.45, color="#93c5fd", seed=3, arms=2, n=420):
    """Spiral galaxy seen at an angle (tilt = height / width)."""
    rnd = random.Random(seed)
    gid = _uid("gx")
    a(f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="#fff7c2" stop-opacity="0.95"/>'
      f'<stop offset="0.35" stop-color="{color}" stop-opacity="0.35"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient></defs>')
    a(f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot:.1f}) scale(1 {tilt})">')
    a(f'<circle cx="0" cy="0" r="{w/2:.1f}" fill="url(#{gid})"/>')
    for i in range(n):
        arm = i % arms
        t = rnd.random() ** 0.8
        ang = arm * 2 * math.pi / arms + t * 4.2 + rnd.gauss(0, 0.16)
        rad = (0.1 + 0.9 * t) * w / 2
        x, y = rad * math.cos(ang), rad * math.sin(ang)
        a(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rnd.choice((0.8, 1.1, 1.5, 2.0)) * w / 330:.2f}" fill="#fff" opacity="{rnd.uniform(.3, .85):.2f}"/>')
    a(f'<ellipse cx="0" cy="0" rx="{w*0.08:.1f}" ry="{w*0.06:.1f}" fill="#fff7c2"/>')
    a('</g>')


def nebula(cx, cy, r, colors=("#ec4899", "#6366f1", "#22d3ee"), seed=5, n=9, stars_n=14):
    """Gas cloud: overlapping soft blobs and a few bright stars."""
    rnd = random.Random(seed)
    for i in range(n):
        c = colors[i % len(colors)]
        gid = _uid("nb")
        a(f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="{c}" stop-opacity="0.6"/>'
          f'<stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>')
        ang, d = rnd.random() * 2 * math.pi, rnd.random() * r * 0.55
        rr = r * rnd.uniform(0.35, 0.6)
        a(f'<ellipse cx="{cx+d*math.cos(ang):.1f}" cy="{cy+d*math.sin(ang)*0.8:.1f}" rx="{rr:.1f}" ry="{rr*0.75:.1f}" fill="url(#{gid})" '
          f'transform="rotate({rnd.uniform(0, 180):.0f} {cx:.1f} {cy:.1f})"/>')
    for _ in range(stars_n):
        ang, d = rnd.random() * 2 * math.pi, rnd.random() * r * 0.8
        a(f'<circle cx="{cx+d*math.cos(ang):.1f}" cy="{cy+d*math.sin(ang)*0.8:.1f}" r="{rnd.choice((1, 1.4, 1.9)):.1f}" fill="#fff" opacity="{rnd.uniform(.5, 1):.2f}"/>')


def black_hole(cx, cy, r, disk=True, jets=False):
    """Black hole with a glowing disc seen at an angle and a bright ring of bent light."""
    gid = _uid("bh")
    a(f'<defs><radialGradient id="{gid}"><stop offset="0.55" stop-color="#fbbf24" stop-opacity="0"/>'
      f'<stop offset="0.75" stop-color="#fb923c" stop-opacity="0.65"/><stop offset="1" stop-color="#f97316" stop-opacity="0"/></radialGradient></defs>')
    if jets:
        for sy in (-1, 1):
            a(f'<path d="M{cx-r*0.45:.1f},{cy:.1f} L{cx-r*0.15:.1f},{cy+sy*r*4.2:.1f} L{cx+r*0.15:.1f},{cy+sy*r*4.2:.1f} L{cx+r*0.45:.1f},{cy:.1f} Z" fill="#7dd3fc" opacity="0.3"/>')
    if disk:
        a(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r*2.6:.1f}" ry="{r*0.8:.1f}" fill="url(#{gid})"/>')
        a(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r*2.0:.1f}" ry="{r*0.5:.1f}" fill="none" stroke="#fbbf24" stroke-width="{r*0.1:.1f}" opacity="0.8"/>')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*1.12:.1f}" fill="none" stroke="#fde68a" stroke-width="{r*0.1:.1f}" opacity="0.9"/>')
    a(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#000"/>')
    if disk:
        a(f'<path d="M{cx-r*2.0:.1f},{cy:.1f} A{r*2.0:.1f},{r*0.5:.1f} 0 0 0 {cx+r*2.0:.1f},{cy:.1f}" fill="none" stroke="#fde68a" '
          f'stroke-width="{r*0.12:.1f}" opacity="0.95"/>')


def comet(cx, cy, s=1.0, rot=0):
    """Comet: the head at the centre and the tail streaming to the left when rot=0 (about 220 units long)."""
    gid = _uid("cm")
    _open(cx, cy, s, rot)
    a(f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7dd3fc" stop-opacity="0"/>'
      f'<stop offset="1" stop-color="#e0f2fe" stop-opacity="0.85"/></linearGradient></defs>')
    a(f'<path d="M-210,-30 L0,-12 L0,12 L-210,30 Z" fill="url(#{gid})"/>')
    a(f'<path d="M-190,6 L0,-4 L0,6 Z" fill="#fde68a" opacity="0.45"/>')
    a('<circle cx="0" cy="0" r="22" fill="#e0f2fe" opacity="0.35"/>')
    a('<circle cx="0" cy="0" r="12" fill="#a8a29e"/><circle cx="-3" cy="-3" r="4" fill="#78716c"/>')
    _close()


def asteroid(cx, cy, r, seed=2, color="#a8a29e"):
    """Lumpy rock with craters."""
    rnd = random.Random(seed)
    pts = []
    for i in range(11):
        ang = i * 2 * math.pi / 11
        rr = r * rnd.uniform(0.72, 1.08)
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang) * 0.82))
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
    a(f'<path d="{d}" fill="{color}" stroke="#57534e" stroke-width="1.2" stroke-linejoin="round"/>')
    for _ in range(3):
        a(f'<circle cx="{cx+rnd.uniform(-.4, .4)*r:.1f}" cy="{cy+rnd.uniform(-.3, .3)*r:.1f}" r="{rnd.uniform(.1, .2)*r:.1f}" fill="#78716c" opacity="0.7"/>')


def hubble(cx, cy, s=1.0, rot=0):
    """Hubble-like telescope: silver tube, open door at the front, two solar panels (about 150 units long)."""
    _open(cx, cy, s, rot)
    a('<rect x="-18" y="-100" width="36" height="22" fill="#1e3a8a" stroke="#1e293b" stroke-width="1.5"/>')
    a('<rect x="-92" y="-98" width="70" height="26" fill="#1d4ed8" stroke="#bfdbfe" stroke-width="1.5"/>')
    a('<rect x="22" y="-98" width="70" height="26" fill="#1d4ed8" stroke="#bfdbfe" stroke-width="1.5"/>')
    for k in range(1, 5):
        a(f'<line x1="{-92+k*14}" y1="-98" x2="{-92+k*14}" y2="-72" stroke="#bfdbfe" stroke-width="1"/>')
        a(f'<line x1="{22+k*14}" y1="-98" x2="{22+k*14}" y2="-72" stroke="#bfdbfe" stroke-width="1"/>')
    a('<rect x="-28" y="-80" width="56" height="150" rx="6" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>')
    a('<rect x="-28" y="-80" width="56" height="26" rx="4" fill="#94a3b8" stroke="#64748b" stroke-width="2"/>')
    a('<path d="M-28,-54 L-46,-72 L-46,-46 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>')
    a('<rect x="-32" y="70" width="64" height="20" rx="4" fill="#fbbf24" stroke="#92400e" stroke-width="1.5"/>')
    _close()


def webb(cx, cy, s=1.0, rot=0):
    """Webb-like telescope: gold hexagonal mirror above a large kite-shaped sunshield (about 190 units wide)."""
    _open(cx, cy, s, rot)
    a('<path d="M-100,60 L0,86 L100,60 L72,10 L0,28 L-72,10 Z" fill="#c4b5fd" stroke="#6d28d9" stroke-width="2" stroke-linejoin="round" opacity="0.95"/>')
    a('<path d="M-100,60 L0,70 L100,60" fill="none" stroke="#ede9fe" stroke-width="2"/>')
    a('<rect x="-12" y="24" width="24" height="46" fill="#64748b" stroke="#334155" stroke-width="1.5"/>')
    a('<line x1="0" y1="24" x2="0" y2="-30" stroke="#94a3b8" stroke-width="4"/>')
    for (hx, hy) in ((-34, -34), (0, -52), (34, -34), (-34, 4), (0, -14), (34, 4), (-17, -4), (17, -4)):
        pts = " ".join(f"{hx+19*math.cos(math.radians(60*k+30)):.1f},{hy-22*math.sin(math.radians(60*k+30)):.1f}" for k in range(6))
        a(f'<polygon points="{pts}" fill="#fbbf24" stroke="#b45309" stroke-width="1.5"/>')
    a('<rect x="-18" y="-96" width="36" height="14" rx="3" fill="#475569"/>')
    _close()


def radio_dish(cx, cy, s=1.0, rot=0):
    """Radio antenna on a mount, looking up and to the right (about 140 units tall)."""
    _open(cx, cy, s, rot)
    a('<path d="M-22,70 L0,10 L22,70 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="2.5" stroke-linejoin="round"/>')
    a('<rect x="-34" y="66" width="68" height="10" rx="3" fill="#94a3b8"/>')
    a('<g transform="translate(0 4) rotate(-35)">')
    a('<path d="M-62,0 Q0,-70 62,0 Q0,16 -62,0 Z" fill="#f8fafc" stroke="#64748b" stroke-width="3" stroke-linejoin="round"/>')
    a('<line x1="0" y1="-14" x2="0" y2="-58" stroke="#94a3b8" stroke-width="3"/><circle cx="0" cy="-60" r="5" fill="#64748b"/>')
    a('</g>')
    _close()


def dome(cx, cy, s=1.0):
    """Observatory dome with an open slit and a telescope tube pointing out of it (about 150 units wide)."""
    _open(cx, cy, s, 0)
    a('<rect x="-70" y="30" width="140" height="42" rx="3" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/>')
    a('<path d="M-66,30 A66,66 0 0 1 66,30 Z" fill="#f1f5f9" stroke="#64748b" stroke-width="2.5"/>')
    a('<path d="M-12,-34 L12,-34 L16,30 L-16,30 Z" fill="#0f172a"/>')
    a('<rect x="-4" y="-18" width="48" height="12" rx="3" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5" transform="rotate(-48 -4 -12)"/>')
    _close()


def probe(cx, cy, s=1.0, rot=0, panels=True):
    """Generic probe: gold body, two solar panels and a dish (about 180 units wide)."""
    _open(cx, cy, s, rot)
    if panels:
        for sx in (-1, 1):
            a(f'<line x1="{sx*20}" y1="0" x2="{sx*34}" y2="0" stroke="#94a3b8" stroke-width="3"/>')
            a(f'<rect x="{34 if sx > 0 else -92}" y="-22" width="58" height="44" fill="#1d4ed8" stroke="#bfdbfe" stroke-width="1.5"/>')
            for k in (1, 2, 3):
                a(f'<line x1="{(34 if sx > 0 else -92)+k*14.5:.1f}" y1="-22" x2="{(34 if sx > 0 else -92)+k*14.5:.1f}" y2="22" stroke="#bfdbfe" stroke-width="1"/>')
    a('<rect x="-20" y="-24" width="40" height="48" rx="4" fill="#fbbf24" stroke="#92400e" stroke-width="2"/>')
    a('<rect x="-20" y="-24" width="40" height="10" fill="#fde68a"/>')
    a('<path d="M-22,-26 Q0,-58 22,-26 Q0,-18 -22,-26 Z" fill="#f8fafc" stroke="#64748b" stroke-width="2" stroke-linejoin="round"/>')
    a('<line x1="0" y1="24" x2="0" y2="40" stroke="#94a3b8" stroke-width="3"/><rect x="-6" y="38" width="12" height="8" fill="#64748b"/>')
    _close()


def rover(cx, cy, s=1.0, rot=0):
    """Six-wheeled Mars rover with a mast and a robotic arm (about 140 units wide)."""
    _open(cx, cy, s, rot)
    a('<rect x="-48" y="-18" width="96" height="30" rx="5" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>')
    a('<rect x="-40" y="-26" width="56" height="10" rx="2" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>')
    a('<line x1="30" y1="-18" x2="30" y2="-52" stroke="#94a3b8" stroke-width="4"/>')
    a('<rect x="22" y="-64" width="22" height="14" rx="3" fill="#475569" stroke="#1e293b" stroke-width="1.5"/>')
    a('<circle cx="34" cy="-57" r="3.5" fill="#93c5fd"/>')
    a('<path d="M48,0 L72,14 L86,6" fill="none" stroke="#94a3b8" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
    a('<line x1="-40" y1="12" x2="-40" y2="26" stroke="#64748b" stroke-width="3"/><line x1="0" y1="12" x2="0" y2="26" stroke="#64748b" stroke-width="3"/>'
      '<line x1="40" y1="12" x2="40" y2="26" stroke="#64748b" stroke-width="3"/>')
    for x in (-54, -6, 40):
        a(f'<circle cx="{x}" cy="32" r="14" fill="#334155" stroke="#94a3b8" stroke-width="2"/><circle cx="{x}" cy="32" r="5" fill="#94a3b8"/>')
    _close()
