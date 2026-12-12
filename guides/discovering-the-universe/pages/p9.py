"""Part 9: telescopes on the ground."""
import math

from core import *
from illustrations import *
from ..local import *

MIRRORS = [("Human", 1.8), ("Hubble", 2.4), ("Webb", 6.5), ("VLT", 8.2), ("Keck", 10), ("Giant Magellan", 25.4), ("ELT", 39)]

# name, colour, icon, place and date, light, text
SITES = [("ALMA", ORANGE, "dish", "Atacama desert, Chile · since 2013", "Millimetre waves",
          "66 dishes, 5,000 m up in the driest desert, working as a single telescope. It shows cold gas and dust, and planets being born in discs around young stars."),
         ("Very Large Telescope", INDIGO, "dome", "Paranal, Chile · since 1998", "Visible and infrared",
          "Four 8.2 m telescopes that can also combine their light. It took the first picture of a planet around another star (2004)."),
         ("Keck Observatory", TEAL, "dome", "Mauna Kea, Hawaii · since 1993", "Visible and infrared",
          "Two 10 m mirrors, each made of 36 hexagons. Adaptive optics cancel the blur of the air. It tracked the stars that orbit our galaxy's black hole."),
         ("Vera C. Rubin Observatory", VIOLET, "dome", "Cerro Pachón, Chile · first images 2025", "Visible",
          "An 8.4 m telescope with a 3.2-gigapixel camera, the largest ever. It will film the whole southern sky every few nights for ten years."),
         ("Extremely Large Telescope", RED, "dome", "Cerro Armazones, Chile · first light planned 2029", "Visible and infrared",
          "A 39 m mirror of 798 segments, the biggest eye on the sky. The 25 m Giant Magellan Telescope is also being built."),
         ("Square Kilometre Array", GREEN, "dish", "Australia and South Africa · being built", "Radio",
          "More than 130,000 antennas and nearly 200 dishes. It will map the hydrogen of the early Universe and listen for pulsars."),
         ("FAST", AMBER, "dish", "Guizhou, China · since 2016", "Radio",
          "A 500 m dish set in a natural valley, the largest single radio telescope. It has found hundreds of new pulsars."),
         ("LIGO, Virgo and KAGRA", SLATE, "ligo", "USA, Italy and Japan · first detection 2015", "Gravitational waves",
          "Not telescopes of light. Laser beams in 3 to 4 km tunnels feel ripples in space from colliding black holes and neutron stars.")]


def ligo(cx, cy, s=1.0):
    a(f'<g transform="translate({cx} {cy}) scale({s})">')
    a('<path d="M-40,32 L-40,-26 M-40,32 L26,32" stroke="#94a3b8" stroke-width="11" fill="none" stroke-linecap="square"/>')
    a('<path d="M-40,32 L-40,-26 M-40,32 L26,32" stroke="#334155" stroke-width="4" fill="none" stroke-linecap="square"/>')
    a('<path d="M-40,-4 L-40,-24" stroke="#f87171" stroke-width="2.5"/><path d="M-12,32 L24,32" stroke="#f87171" stroke-width="2.5"/>')
    a('<circle cx="-40" cy="32" r="8" fill="#fde68a"/>')
    a('</g>')


def build(path):
    begin()
    header(9, "Telescopes on the ground", "Built on dry, dark mountains and deserts, they are getting bigger every decade", GROUND_T)
    px, py, pw, ph = 40, 160, 1840, 292
    space(px, py, pw, ph, seed=51)
    k = 5.6
    base = py + ph - 52
    x = px + 70
    for name, d in MIRRORS:
        r = d * k / 2
        if name == "Human":
            a(f'<circle cx="{x}" cy="{base-d*k+4}" r="5" fill="#fde68a"/><rect x="{x-3}" y="{base-d*k+10}" width="6" height="{d*k-10}" rx="2" fill="#fde68a"/>')
            w = 36
        else:
            a(f'<circle cx="{x+r}" cy="{base-r}" r="{r}" fill="#e2e8f0" stroke="#94a3b8" stroke-width="2"/>')
            if r > 40:
                for q in range(1, 4):
                    a(f'<circle cx="{x+r}" cy="{base-r}" r="{r*q/4}" fill="none" stroke="#cbd5e1" stroke-width="1" opacity="0.7"/>')
                for q in range(6):
                    ang = math.radians(q * 30)
                    a(f'<line x1="{x+r-r*math.cos(ang)}" y1="{base-r-r*math.sin(ang)}" x2="{x+r+r*math.cos(ang)}" y2="{base-r+r*math.sin(ang)}" stroke="#cbd5e1" stroke-width="1" opacity="0.7"/>')
            w = 2 * r
        label(x + w / 2, base + 22, name, LIGHT, 14, 800, "middle")
        label(x + w / 2, base + 40, f"{d:g} m".replace("1.8 m", "1.8 m"), DIM, 12.5, 600, "middle")
        x += w + 124
    label(px + 24, py + 34, "MIRROR SIZES, TO SCALE", "#fde68a", 14, 800)
    # sites
    n, g = 4, 12
    cw = (1840 - (n - 1) * g) / n
    y0 = py + ph + 16
    ch = (1020 - y0 - g) / 2
    for i, (name, col, icon, where, light, body) in enumerate(SITES):
        x = 40 + (i % n) * (cw + g)
        y = y0 + (i // n) * (ch + g)
        card(x, y, cw, ch, col, band=7)
        a(f'<rect x="{x+18}" y="{y+22}" width="92" height="92" rx="14" fill="#0b1430"/>')
        if icon == "dish":
            radio_dish(x + 64, y + 76, 0.46)
        elif icon == "dome":
            dome(x + 64, y + 82, 0.46)
        else:
            ligo(x + 66, y + 68, 0.9)
        yy = para(x + 126, y + 40, name, cw - 146, 19, 800, shade(col, .1), 1.15)
        yy = para(x + 126, yy + 6, where, cw - 146, 12.5, 600, MUTED, 1.3)
        wk = tw(light, 12.5, 800) + 22
        rect(x + 18, y + 128, wk, 24, tint(col, .86), None, 0, 12)
        text(x + 18 + wk / 2, y + 145, light, 12.5, 800, shade(col, .25), "middle")
        para(x + 18, y + 176, body, cw - 36, 13.5, 400, INK, 1.4)
    footer(9, "Mirror sizes are the diameter of the main mirror. The Thirty Meter Telescope (Hawaii) is still waiting for a green light and is not shown.")
    end(path)
