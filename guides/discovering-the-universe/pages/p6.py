"""Part 6: galaxies and nebulae."""
import random

from core import *
from illustrations import *
from ..local import *

GALAXIES = [("Spiral", "A flat disc with curving arms where new stars are born. Andromeda is a spiral."),
            ("Barred spiral", "The arms start from a bar of stars across the centre. The Milky Way is one."),
            ("Elliptical", "A smooth ball of mostly old stars with little gas. The largest galaxies are of this kind."),
            ("Irregular", "No clear shape, often small and pulled about by gravity, like the Magellanic Clouds beside the Milky Way.")]
NEBULAE = [("Star-forming nebula", "#ec4899", ("#ec4899", "#6366f1", "#22d3ee"), 3,
            "A cloud of gas and dust where stars are born. The Orion Nebula, 1,300 light-years away, can be seen with the naked eye."),
           ("Planetary nebula", "#22d3ee", ("#22d3ee", "#a78bfa"), 4,
            "The shell thrown off by a dying Sun-like star. It has nothing to do with planets: the name is only old. The Ring Nebula is a famous one."),
           ("Supernova remnant", "#f97316", ("#f97316", "#ef4444", "#facc15"), 5,
            "The debris of an exploded star. The Crab Nebula is what was left of the star that blew up in the year 1054."),
           ("Dark nebula", "#475569", ("#78350f", "#334155", "#1e293b"), 6,
            "A dense cloud of dust that blocks the light of the stars behind it. The Horsehead Nebula is shaped like a horse's head.")]
LADDER = [("Earth", "12,742 km wide"), ("Solar System", "Sun to Neptune: 4.5 billion km"), ("Nearest star", "Proxima Centauri: 4.2 light-years"),
          ("Milky Way", "100,000 light-years across"), ("Andromeda galaxy", "2.5 million light-years away"),
          ("Observable universe", "93 billion light-years across")]


def build(path):
    begin()
    header(6, "Galaxies and nebulae", "Billions of stars gathered in galaxies, and the clouds of gas where stars are born and die", GALAXY)
    # galaxies
    px, py, pw, ph = 40, 160, 1840, 330
    space(px, py, pw, ph, seed=31)
    cw = pw / 4
    for i, (name, body) in enumerate(GALAXIES):
        cx = px + cw * i + cw / 2
        cy = py + 118
        if i == 0:
            spiral_galaxy(cx, cy, 200, rot=-20, tilt=0.55, color="#93c5fd", seed=2, arms=2)
        elif i == 1:
            spiral_galaxy(cx, cy, 200, rot=15, tilt=0.9, color="#c4b5fd", seed=7, arms=2)
            a(f'<ellipse cx="{cx}" cy="{cy}" rx="34" ry="8" fill="#fde68a" opacity="0.8" transform="rotate(-25 {cx} {cy})"/>')
        elif i == 2:
            gid = "ell"
            a(f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="#fff7c2"/><stop offset="0.4" stop-color="#fbbf24" stop-opacity="0.6"/>'
              f'<stop offset="1" stop-color="#f97316" stop-opacity="0"/></radialGradient></defs>')
            a(f'<ellipse cx="{cx}" cy="{cy}" rx="96" ry="62" fill="url(#{gid})" transform="rotate(-18 {cx} {cy})"/>')
        else:
            rnd = random.Random(12)
            for _ in range(7):
                gid = f"irr{_}"
                col = rnd.choice(("#67e8f9", "#f9a8d4", "#a5b4fc"))
                a(f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="{col}" stop-opacity="0.7"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient></defs>')
                a(f'<circle cx="{cx + rnd.uniform(-60, 60):.1f}" cy="{cy + rnd.uniform(-42, 42):.1f}" r="{rnd.uniform(24, 46):.1f}" fill="url(#{gid})"/>')
            stars(cx - 80, cy - 60, 160, 120, 40, 5)
        text(cx, py + 262, name, 20, 800, "#fde68a", "middle")
        para(cx, py + 284, body, cw - 70, 13, 400, LIGHT, 1.35, "middle")
        if i:
            a(f'<line x1="{px+cw*i}" y1="{py+30}" x2="{px+cw*i}" y2="{py+ph-30}" stroke="#334155" stroke-width="1.5"/>')
    label(px + 24, py + 32, "GALAXIES", "#fde68a", 14, 800)
    # nebulae
    ny = py + ph + 16
    nh = 252
    n, g = 4, 12
    cw = (1840 - (n - 1) * g) / n
    text(40, ny + 20, "NEBULAE", 15, 800, MUTED, extra='letter-spacing="2"')
    ny += 32
    for i, (name, col, cols, seed, body) in enumerate(NEBULAE):
        x = 40 + i * (cw + g)
        card(x, ny, cw, nh, col, band=7)
        a(f'<defs><clipPath id="nb{i}"><rect x="{x+16}" y="{ny+16}" width="{cw-32}" height="112" rx="12"/></clipPath></defs>')
        rect(x + 16, ny + 16, cw - 32, 112, "#0b1430", None, 0, 12)
        a(f'<g clip-path="url(#nb{i})">')
        stars(x + 16, ny + 16, cw - 32, 112, 22, seed)
        if i == 1:
            a(f'<circle cx="{x+cw/2}" cy="{ny+72}" r="40" fill="none" stroke="#22d3ee" stroke-width="14" opacity="0.4"/>')
            a(f'<circle cx="{x+cw/2}" cy="{ny+72}" r="40" fill="none" stroke="#a78bfa" stroke-width="3" opacity="0.8"/>')
            star_ball(x + cw / 2, ny + 72, 5, "#fff", glow=False)
        else:
            nebula(x + cw / 2, ny + 72, 96, cols, seed=seed, n=10, stars_n=10)
        a('</g>')
        text(x + 22, ny + 160, name, 18.5, 800, shade(col, .15) if i < 3 else "#334155")
        para(x + 22, ny + 184, body, cw - 44, 13.5, 400, INK, 1.38)
    # scale ladder
    ly = ny + nh + 16
    lh = 1020 - ly
    text(40, ly + 4, "WHERE WE ARE IN THE UNIVERSE", 15, 800, MUTED, extra='letter-spacing="2"')
    ly += 16
    lh = 1020 - ly
    lw = 1270
    n6, g6 = 6, 26
    w6 = (lw - (n6 - 1) * g6) / n6
    for i, (name, val) in enumerate(LADDER):
        x = 40 + i * (w6 + g6)
        rect(x, ly, w6, lh, "#fff", LINE, 2, 16)
        a(f'<rect x="{x+12}" y="{ly+12}" width="{w6-24}" height="62" rx="10" fill="#0b1430"/>')
        mx, my = x + w6 / 2, ly + 43
        if i == 0:
            earth(mx, my, 20, axis=False, equator=False)
        elif i == 1:
            sun(mx - 40, my, 10, rays=False)
            for k, (dx, c) in enumerate(((-12, "#a8a29e"), (10, "#fcd34d"), (28, "#2563eb"), (44, "#ea580c"), (62, "#e8c39a"))):
                world(mx + dx, my, 3 if k < 4 else 6, c)
        elif i == 2:
            star_ball(mx, my, 9, "#f87171")
        elif i == 3:
            spiral_galaxy(mx, my, 90, rot=-20, tilt=0.5, seed=3, n=160)
        elif i == 4:
            spiral_galaxy(mx, my, 100, rot=25, tilt=0.35, color="#c4b5fd", seed=9, n=160)
        else:
            rnd = random.Random(3)
            for _ in range(70):
                a(f'<circle cx="{mx + rnd.uniform(-w6/2+14, w6/2-14):.1f}" cy="{my + rnd.uniform(-26, 26):.1f}" r="{rnd.choice((1, 1.4, 2)):.1f}" fill="#bfdbfe" opacity="0.8"/>')
        text(x + w6 / 2, ly + 100, name, 15, 800, INK, "middle")
        para(x + w6 / 2, ly + 122, val, w6 - 20, 12.5, 500, MUTED, 1.3, "middle")
        if i < 5:
            a(f'<path d="M{x+w6+4},{ly+43} L{x+w6+g6-4},{ly+43}" stroke="{GALAXY}" stroke-width="2.5" marker-end="url(#ah-94a3b8)"/>')
    # contents
    cx0 = 40 + lw + 16
    cw2 = 1840 - lw - 16
    card(cx0, ly, cw2, lh, GALAXY, band=7)
    text(cx0 + 28, ly + 34, "What the Universe is made of", 17.5, 800, GALAXY)
    bx, bw = cx0 + 28, cw2 - 56
    parts = [(5, "#2563eb", "Ordinary matter: stars, planets, gas and us"), (27, "#7c3aed", "Dark matter: unseen, known only by its gravity"),
             (68, "#0f172a", "Dark energy: it makes the expansion speed up")]
    xx = bx
    for p, c, t in parts:
        w = bw * p / 100
        rect(xx, ly + 50, w - 2, 20, c, None, 0, 4)
        xx += w
    yy = ly + 96
    for (p, c, t) in parts:
        rect(bx, yy - 11, 12, 12, c, None, 0, 3)
        text(bx + 20, yy, f"{p}%", 14, 800, INK)
        text(bx + 62, yy, t, 13, 500, INK)
        yy += 24
    footer(6, "1 light-year is about 9.5 trillion km. The Universe is about 13.8 billion years old and holds hundreds of billions of galaxies. Shares from the Planck mission.")
    end(path)
