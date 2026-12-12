"""Cover."""
from core import *
from core.layout import GUIDE
from illustrations import *
from ..local import *

PARTS = [(1, "The first travellers", "Sputnik, Laika, Gagarin and the Space Race", INDIGO),
         (2, "Getting off the Earth", "Launch: speed, g-forces and risk", ORANGE),
         (3, "Living in space", "Weightlessness, radiation and life support", TEAL),
         (4, "Coming back", "Re-entry: heat, g-forces and landing", RED),
         (5, "To the Moon", "Apollo 11, Apollo 13 and Artemis", USA),
         (6, "Shuttle and stations", "Space Shuttle, Mir and the ISS", TURQUOISE),
         (7, "Space programmes", "USA, Russia, Europe, China, India and Japan", INDIA),
         (8, "The private era", "SpaceX, reusable rockets and new players", PRIVATE),
         (9, "When it went wrong", "Fatal accidents and narrow escapes", SLATE),
         (10, "How far we have gone", "Distances, Voyager 1 and sources", OCHRE)]
KEY = [("Orbital speed", "7.8 km/s", ORANGE), ("Station altitude", "about 400 km", TEAL),
       ("First human in space", "12 April 1961", INDIGO), ("Farthest from Earth", "406,771 km (2026)", USA)]


def build(path):
    begin()
    a(f'<circle cx="1780" cy="110" r="250" fill="{INDIGO}" fill-opacity="0.05"/>')
    a(f'<circle cx="1590" cy="-40" r="190" fill="{ORANGE}" fill-opacity="0.06"/>')
    title = T(GUIDE["name"]).split(" · ")[0]
    text(64, 96, "ILLUSTRATED SPACEFLIGHT GUIDE", 16, 800, INDIGO, extra='letter-spacing="3"')
    text(60, 190, title, 88, 800, INK, raw=True)
    text(64, 240, "How people leave the Earth, live in space and come back", 27, 500, MUTED)
    # scene
    space(40, 276, 1840, 300, seed=11)
    earth_horizon(40, 276, 1840, 300, 1060, 620)
    moon(1700, 350, 34, sun_deg=180)
    station(820, 350, 0.74)
    shuttle(1230, 330, 0.9, rot=-12)
    rocket(300, 392, 1.0, rot=0)
    plasma(1500, 420, 0.8, rot=-28, trail=150)
    capsule(1500, 420, 0.8, rot=-28)
    astronaut(1030, 352, 0.62, rot=-20)
    label(300, 552, "launch", DIM, 13.5, 700, "middle")
    label(820, 430, "the International Space Station", DIM, 13.5, 700, "middle")
    label(1230, 392, "Space Shuttle", DIM, 13.5, 700, "middle")
    label(1500, 548, "return capsule", DIM, 13.5, 700, "middle")
    # index
    text(64, 610, "IN THIS GUIDE", 15, 800, MUTED, extra='letter-spacing="2"')
    n, g = 5, 14
    cw = (1840 - (n - 1) * g) / n
    for i, (k, t, d, c) in enumerate(PARTS):
        x, y = 40 + (i % n) * (cw + g), 626 + (i // n) * 132
        card(x, y, cw, 118, c, band=7)
        badge(x + 34, y + 44, k, c, 18, 19)
        yy = para(x + 62, y + 38, t, cw - 76, 17.5, 800, INK, 1.2)
        para(x + 20, y + 80, d, cw - 34, 13.5, 500, MUTED, 1.3)
    rect(40, 896, 1840, 114, "#fff", LINE, 2, 18)
    text(68, 934, "Key values", 20, 800, INK)
    for i, (k, v, c) in enumerate(KEY):
        x = 68 + i * 455
        y = 966
        wk = tw(k, 15, 800) + 26
        rect(x, y - 21, wk, 30, c, None, 0, 15)
        text(x + wk / 2, y - 1, k, 15, 800, "#fff", "middle")
        text(x + wk + 10, y - 1, "= " + T(v), 15.5, 600, INK, raw=True)
    text(1852, 934, "In memory of every person lost in the conquest of space", 14, 600, MUTED, "end", "italic")
    end(path)
