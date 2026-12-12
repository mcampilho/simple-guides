"""Part 2: Pluto, dwarf planets, asteroids and comets."""
import random

from core import *
from illustrations import *
from ..local import *

DWARFS = [("Ceres", "1801", "940 km", "In the asteroid belt. The Dawn probe orbited it in 2015.", 17, "#a8a29e", None),
          ("Pluto", "1930", "2,377 km", "Five moons. New Horizons flew past it in 2015 and found a heart-shaped plain of nitrogen ice.", 29, "#d6b99a", [(.1, .5, "#f1e4d3")]),
          ("Eris", "2005", "2,326 km", "As big as Pluto and a little heavier. Its discovery set off the debate.", 29, "#e7e5e4", None),
          ("Haumea", "2004", "about 1,600 km", "Spins in under 4 hours, so it is stretched like an egg. It has rings and two moons.", 21, "#cbd5e1", None),
          ("Makemake", "2005", "about 1,400 km", "Reddish and icy, one of the brightest objects of the Kuiper belt.", 18, "#c2410c", None)]


def tick(x, y, ok):
    col = GREEN if ok else RED
    a(f'<circle cx="{x}" cy="{y}" r="13" fill="{col}"/>')
    if ok:
        a(f'<path d="M{x-6},{y} L{x-1.5},{y+5} L{x+7},{y-5}" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    else:
        a(f'<path d="M{x-5},{y-5} L{x+5},{y+5} M{x+5},{y-5} L{x-5},{y+5}" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>')


def build(path):
    begin()
    header(2, "Pluto, asteroids and comets", "Beyond the eight planets: the small worlds, the rocks and the icy visitors", SOLAR)
    # map of regions (not to scale)
    px, py, pw, ph = 40, 160, 1840, 262
    space(px, py, pw, ph, seed=9)
    a(f'<defs><clipPath id="sk2"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="18"/></clipPath></defs><g clip-path="url(#sk2)">')
    sun(px + 6, py + 120, 90, rays=True)
    a('</g>')
    cy = py + 120
    for x, r, c in ((210, 5, "#a8a29e"), (255, 8, "#fcd34d"), (300, 9, "#2563eb"), (345, 6, "#ea580c")):
        world(x, cy, r, c)
    rnd = random.Random(6)
    for _ in range(150):                                   # asteroid belt
        a(f'<circle cx="{rnd.uniform(430, 560):.1f}" cy="{cy + rnd.gauss(0, 24):.1f}" r="{rnd.choice((1.2, 1.8, 2.4)):.1f}" fill="#a8a29e" opacity="0.85"/>')
    world(740, cy, 38, "#e8c39a", [(-.4, .2, "#b45309"), (.3, .2, "#b45309")])
    world(850, cy, 32, "#f0d9a0", [(0, .2, "#d6b97a")], "#e8d3a0", tilt=-12)
    world(960, cy, 17, "#67e8f9")
    world(1030, cy, 16, "#3b82f6")
    for _ in range(190):                                   # Kuiper belt
        a(f'<circle cx="{rnd.uniform(1130, 1420):.1f}" cy="{cy + rnd.gauss(0, 34):.1f}" r="{rnd.choice((1, 1.4, 2)):.1f}" fill="#94a3b8" opacity="0.8"/>')
    world(1290, cy - 20, 8, "#d6b99a")
    for _ in range(230):                                   # Oort cloud
        ang, d = rnd.uniform(-1.6, 1.6), rnd.uniform(0.75, 1.0)
        a(f'<circle cx="{1500 + 300 * d * math.cos(ang) + 40:.1f}" cy="{cy + 66 * d * math.sin(ang):.1f}" r="1.2" fill="#bae6fd" opacity="0.7"/>')
    comet(1650, cy + 4, 0.5, rot=-10)
    marks = [(430, 560, "Asteroid belt", "2.2 to 3.2 AU", "between Mars and Jupiter"),
             (1130, 1420, "Kuiper belt", "30 to 50 AU", "Pluto and many icy bodies"),
             (1530, 1860, "Oort cloud", "up to about 100,000 AU", "never seen directly")]
    for x1, x2, t1, t2, t3 in marks:
        xm = (x1 + x2) / 2
        a(f'<path d="M{x1},{py+190} L{x1},{py+198} L{x2},{py+198} L{x2},{py+190}" fill="none" stroke="#94a3b8" stroke-width="1.5"/>')
        label(xm, py + 222, t1, LIGHT, 15, 800, "middle")
        label(xm, py + 241, t2 + " · " + t3, DIM, 12.5, 600, "middle")
    label(px + 150, py + 40, "THE SUN", "#fde68a", 13, 800)
    label(px + pw - 20, py + 34, "not to scale", DIM, 13.5, 600, "end")
    # Pluto and the three tests
    y0 = 440
    lw = 520
    card(40, y0, lw, 372, PURPLE, band=7)
    text(68, y0 + 38, "Why Pluto is not a planet", 20, 800, PURPLE)
    para(68, y0 + 64, "On 24 August 2006 the International Astronomical Union defined a planet. It must pass three tests:", lw - 56, 14.5, 400, INK, 1.4)
    xe, xp = 40 + lw - 120, 40 + lw - 56
    text(xe, y0 + 132, "Earth", 12, 800, MUTED, "middle")
    text(xp, y0 + 132, "Pluto", 12, 800, MUTED, "middle")
    tests = [("Orbits the Sun", True, True), ("Is massive enough to be round", True, True),
             ("Has cleared the neighbourhood around its orbit", True, False)]
    yy = y0 + 148
    for t, e, p in tests:
        rect(68, yy, lw - 56, 46, tint(PURPLE, .92), None, 0, 10)
        para(82, yy + 19, t, 270, 14.5, 700, INK, 1.2)
        tick(xe, yy + 23, e)
        tick(xp, yy + 23, p)
        yy += 54
    para(68, yy + 22, "Pluto shares its orbit with many other icy bodies, so since 2006 it is a dwarf planet.", lw - 56, 14.5, 600, PURPLE, 1.4)
    # dwarf planets
    dx, dw = 40 + lw + 16, 1840 - lw - 16
    n, g = 5, 12
    cw = (dw - (n - 1) * g) / n
    for i, (name, year, size, fact, r, col, bands) in enumerate(DWARFS):
        x = dx + i * (cw + g)
        card(x, y0, cw, 372, PURPLE, band=0)
        world(x + cw / 2, y0 + 70, r, col, bands)
        text(x + cw / 2, y0 + 140, name, 20, 800, shade(PURPLE, .1), "middle")
        text(x + 20, y0 + 176, "Found in", 11.5, 800, MUTED, extra='letter-spacing="0.8"')
        text(x + 20, y0 + 196, year, 15, 700, INK)
        text(x + 20, y0 + 224, "Diameter", 11.5, 800, MUTED, extra='letter-spacing="0.8"')
        text(x + 20, y0 + 244, size, 15, 700, INK)
        para(x + 20, y0 + 276, fact, cw - 36, 13.5, 400, INK, 1.38)
    # asteroids, comets, meteors
    ny, nh = 828, 192
    w3 = (1840 - 2 * 16) / 3
    cards = [("Asteroids", SLATE, "Rocky and metal leftovers from the birth of the Solar System. Most orbit between Mars and Jupiter, yet all of them together weigh less than the Moon. Missions have visited Vesta, Ceres, Bennu and Ryugu."),
             ("Comets", TEAL, "Balls of ice and dust from the Kuiper belt and the Oort cloud. Near the Sun they warm up and grow a tail that always points away from the Sun. Halley's comet returns every 76 years; next in 2061."),
             ("Meteors and impacts", ORANGE, "A meteor is the streak of light of a grain burning in the air; a rock that reaches the ground is a meteorite. An asteroid about 10 km wide hit the Earth 66 million years ago. In 2022 the DART probe pushed a small asteroid off its path, as a test.")]
    for i, (t, col, body) in enumerate(cards):
        x = 40 + i * (w3 + 16)
        info(x, ny, w3, nh, col, t, body, 14.5)
    asteroid(40 + w3 - 56, ny + 36, 26, seed=4)
    comet(40 + 2 * w3 + 16 - 36, ny + 36, 0.38, rot=-8)
    a(f'<path d="M{40+3*w3+32-120},{ny+14} L{40+3*w3+32-66},{ny+54}" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round" opacity="0.5"/>')
    a(f'<circle cx="{40+3*w3+32-64}" cy="{ny+55}" r="6" fill="{ORANGE}"/>')
    footer(2, "Sizes and distances are approximate. 1 AU = 149.6 million km. Dwarf planet sizes are drawn to scale with each other.")
    end(path)