"""Cover."""
from core import *
from core.layout import GUIDE
from illustrations import *
from ..local import *

PARTS = [(1, "The Solar System", "The Sun, eight planets and their moons", SOLAR),
         (2, "Pluto and small bodies", "Dwarf planets, asteroids and comets", SOLAR),
         (3, "Other worlds", "Planets around other stars", EXO),
         (4, "Stars", "How they live and die", STAR),
         (5, "Black holes", "Where gravity wins", HOLE),
         (6, "Galaxies and nebulae", "Islands of stars and clouds of gas", GALAXY),
         (7, "Seeing the invisible", "From radio waves to gamma rays", SPACE_T),
         (8, "Space telescopes", "Hubble, Webb, Chandra, Fermi, Euclid, Roman", SPACE_T),
         (9, "Ground telescopes", "ALMA, VLT, Keck, Rubin, ELT, SKA", GROUND_T),
         (10, "Probes", "To the planets, the Sun, comets and asteroids", PROBE),
         (11, "Landing on Mars", "Landers, rovers and what they found", MARS)]
KEY = [("Exoplanets confirmed", "more than 6,400", EXO), ("Age of the Universe", "13.8 billion years", STAR),
       ("Observable universe", "93 billion light-years", GALAXY), ("Voyager 1", "25.9 billion km away", PROBE)]


def build(path):
    begin()
    a(f'<circle cx="1780" cy="110" r="250" fill="{INDIGO}" fill-opacity="0.05"/>')
    a(f'<circle cx="1590" cy="-40" r="190" fill="{VIOLET}" fill-opacity="0.06"/>')
    title = T(GUIDE["name"]).split(" · ")[0]
    text(64, 96, "ILLUSTRATED ASTRONOMY GUIDE", 16, 800, INDIGO, extra='letter-spacing="3"')
    text(60, 190, title, 88, 800, INK, raw=True)
    text(64, 240, "What we have found in space, and the telescopes and probes that found it", 27, 500, MUTED)
    # scene
    space(40, 276, 1840, 300, seed=77)
    nebula(250, 420, 190, colors=("#ec4899", "#6366f1", "#22d3ee"), seed=12, n=11, stars_n=0)
    spiral_galaxy(330, 420, 250, rot=-18, tilt=0.5, seed=5, n=520)
    world(640, 410, 50, "#f0d9a0", [(-.4, .14, "#d6b97a"), (.1, .16, "#d6b97a"), (.5, .12, "#e5cc8c")], "#e8d3a0", tilt=-15)
    webb(950, 430, 0.95)
    hubble(1240, 420, 0.8, rot=-40)
    black_hole(1520, 425, 42, disk=True, jets=False)
    comet(1770, 400, 0.8, rot=-15)
    world(1725, 470, 20, "#ea580c")
    label(330, 556, "galaxies", DIM, 13.5, 700, "middle")
    label(640, 556, "planets", DIM, 13.5, 700, "middle")
    label(950, 556, "Webb", DIM, 13.5, 700, "middle")
    label(1240, 556, "Hubble", DIM, 13.5, 700, "middle")
    label(1520, 556, "black holes", DIM, 13.5, 700, "middle")
    label(1740, 556, "comets and Mars", DIM, 13.5, 700, "middle")
    # index
    text(64, 610, "IN THIS GUIDE", 15, 800, MUTED, extra='letter-spacing="2"')
    n, g = 6, 14
    cw = (1840 - (n - 1) * g) / n
    for i, (k, t, d, c) in enumerate(PARTS):
        x, y = 40 + (i % n) * (cw + g), 626 + (i // n) * 132
        card(x, y, cw, 118, c, band=7)
        badge(x + 34, y + 44, k, c, 18, 19)
        para(x + 62, y + 38, t, cw - 76, 17.5, 800, INK, 1.2)
        para(x + 20, y + 80, d, cw - 34, 13.5, 500, MUTED, 1.3)
    x = 40 + 5 * (cw + g)
    y = 626 + 132
    rect(x, y, cw, 118, tint(PROBE, .9), None, 0, 14)
    text(x + 18, y + 30, "In honour of Voyager 1", 16, 800, shade(PROBE, .2))
    para(x + 18, y + 52, "One light-day from the Earth since 18 November 2026. Companion to Humans in Space.", cw - 34, 12.5, 500, INK, 1.3)
    rect(40, 896, 1840, 114, "#fff", LINE, 2, 18)
    text(68, 934, "Key values", 20, 800, INK)
    ws = [tw(T(k), 15, 800) + 26 for k, v, c in KEY]
    vs = [tw("= " + T(v), 15.5, 600) for k, v, c in KEY]
    gap = min(70, (1812 - sum(ws) - sum(vs) - 10 * len(KEY)) / (len(KEY) - 1))
    x = 68
    y = 966
    for (k, v, c), wk, wv in zip(KEY, ws, vs):
        rect(x, y - 21, wk, 30, c, None, 0, 15)
        text(x + wk / 2, y - 1, k, 15, 800, "#fff", "middle")
        text(x + wk + 10, y - 1, "= " + T(v), 15.5, 600, INK, raw=True)
        x += wk + 10 + wv + gap
    text(1852, 934, "Every discovery began with someone looking up", 14, 600, MUTED, "end", "italic")
    end(path)
