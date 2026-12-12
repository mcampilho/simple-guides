"""Part 1: a tour of the Solar System."""
from core import *
from illustrations import *
from ..local import *

# name, kind, colour, planet drawing (x, radius, colour, bands, ring), distance, year, moons, fact
PLANETS = [
    ("Mercury", "rocky", ORANGE, (290, 5, "#a8a29e", None, None),
     "0.39 AU · 58 million km", "88 days", "none", "The smallest planet. It swings from about -180 °C at night to 430 °C by day."),
    ("Venus", "rocky", ORANGE, (370, 12, "#fcd34d", None, None),
     "0.72 AU · 108 million km", "225 days", "none", "The hottest planet: 465 °C under thick clouds of carbon dioxide."),
    ("Earth", "rocky", ORANGE, (450, 12.5, "#2563eb", [(-.1, .5, "#22a35a")], None),
     "1 AU · 150 million km", "365 days", "1", "The only world known to have life, and liquid water on its surface."),
    ("Mars", "rocky", ORANGE, (530, 7, "#ea580c", None, None),
     "1.52 AU · 228 million km", "687 days", "2", "A cold desert with dry river beds and Olympus Mons, a volcano about 22 km tall."),
    ("Jupiter", "gas giant", AMBER, (760, 112, "#e8c39a", [(-.55, .16, "#b45309"), (-.2, .12, "#c2874c"), (.25, .18, "#b45309"), (.62, .1, "#c2874c")], None),
     "5.2 AU · 778 million km", "11.9 years", "more than 95", "The largest planet. Its Great Red Spot is a storm bigger than the Earth."),
    ("Saturn", "gas giant", AMBER, (1130, 94, "#f0d9a0", [(-.4, .14, "#d6b97a"), (.1, .16, "#d6b97a"), (.5, .12, "#e5cc8c")], "#e8d3a0"),
     "9.6 AU · 1.4 billion km", "29.5 years", "more than 270", "Its rings are made of ice and are only tens of metres thick."),
    ("Uranus", "ice giant", TEAL, (1440, 41, "#67e8f9", None, "#a5f3fc"),
     "19.2 AU · 2.9 billion km", "84 years", "29", "It spins on its side, tilted by 98°. Found in 1781 by William Herschel."),
    ("Neptune", "ice giant", BLUE, (1690, 40, "#3b82f6", [(-.3, .1, "#60a5fa")], None),
     "30.1 AU · 4.5 billion km", "165 years", "16", "Winds above 2,000 km/h. Predicted by calculation, then seen in 1846."),
]


def build(path):
    begin()
    header(1, "A tour of the Solar System", "The Sun, eight planets and their moons: sizes to scale, distances not", SOLAR)
    # sky with the Sun cut by the left edge
    px, py, pw, ph = 40, 160, 1840, 310
    space(px, py, pw, ph, seed=4)
    a(f'<defs><clipPath id="sk"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="18"/></clipPath></defs><g clip-path="url(#sk)">')
    sun(px + 10, py + ph / 2, 150, rays=True)
    a('</g>')
    label(250, py + 34, "THE SUN", "#fde68a", 14, 800)
    para(250, py + 52, "109 times wider than the Earth", 200, 12.5, 600, "#fde68a", 1.3)
    cy = py + ph / 2 - 12
    for name, kind, col, (x, r, pc, bands, ring), dist, year, moons, fact in PLANETS:
        world(x, cy, r, pc, bands, ring, tilt=-12 if ring else 0)
        label(x, py + ph - 26, name, LIGHT, 15, 700, "middle")
    label(px + pw - 24, py + 34, "planet sizes are to scale", DIM, 13.5, 600, "end")
    # cards
    n, g = 8, 12
    cw = (1840 - (n - 1) * g) / n
    y0, ch = 486, 384
    for i, (name, kind, col, _, dist, year, moons, fact) in enumerate(PLANETS):
        x = 40 + i * (cw + g)
        card(x, y0, cw, ch, col, band=7)
        text(x + 22, y0 + 38, name, 21, 800, shade(col, .1))
        wk = tw(kind, 12.5, 800) + 22
        rect(x + 22, y0 + 52, wk, 24, tint(col, .84), None, 0, 12)
        text(x + 22 + wk / 2, y0 + 68, kind, 12.5, 800, shade(col, .25), "middle")
        yy = y0 + 106
        for lab, val in (("Distance from the Sun", dist), ("One year", year), ("Moons", moons)):
            text(x + 22, yy, lab, 11.5, 800, MUTED, extra='letter-spacing="0.8"')
            yy = para(x + 22, yy + 20, val, cw - 40, 15, 700, INK, 1.3) + 14
        rect(x + 22, yy - 4, cw - 44, 1.5, LINE, None, 0, 0)
        para(x + 22, yy + 22, fact, cw - 42, 13.5, 400, INK, 1.38)
    # notes
    ny, nh = 886, 134
    w3 = (1840 - 2 * 16) / 3
    info(40, ny, w3, nh, SOLAR, "The astronomical unit",
         "1 AU is the distance from the Earth to the Sun: about 150 million km. Light takes 8 minutes to cross it. Voyager 1 is now about 173 AU away.")
    info(40 + w3 + 16, ny, w3, nh, AMBER, "Rocky planets and giants",
         "The four inner planets are small and rocky. Beyond the asteroid belt come two gas giants and two ice giants, far larger, with rings and many moons.")
    info(40 + 2 * (w3 + 16), ny, w3, nh, TEAL, "Counting moons",
         "New moons are still being found, mostly tiny ones around the giant planets, so the numbers for Jupiter, Saturn, Uranus and Neptune keep growing.")
    footer(1, "Distances are averages from the Sun. 1 AU = 149.6 million km. Moon counts are as known in 2025 and change as new ones are found.")
    end(path)
