"""Part 5: black holes."""
from core import *
from illustrations import *
from ..local import *

SIZES = [("Stellar", "3 to about 100 Suns", "the end of a massive star",
          "Left behind when a massive star collapses. There may be tens of millions of them in the Milky Way. The nearest known, Gaia BH1, is about 1,560 light-years away.", 6),
         ("Intermediate", "hundreds to 100,000 Suns", "the missing link",
          "Rare and hard to find. Evidence has been building for a few, such as one of about 8,000 Suns in the star cluster Omega Centauri.", 12),
         ("Supermassive", "millions to billions of Suns", "the heart of galaxies",
          "Sit at the centre of almost every large galaxy. Ours holds Sagittarius A*, with 4 million Suns. The one in the galaxy M87 weighs 6.5 billion.", 22)]

PROOFS = [("Stars in orbit", "Since the 1990s", INDIGO,
           "Telescopes followed stars whipping around an invisible point at the centre of the Milky Way: 4 million Suns packed into a tiny space. Nobel Prize in Physics 2020."),
          ("Ripples in space", "14 September 2015", TEAL,
           "The LIGO detectors felt gravitational waves from two black holes merging 1.3 billion light-years away. Nobel Prize in Physics 2017."),
          ("The first pictures", "2019 and 2022", ORANGE,
           "The Event Horizon Telescope imaged the shadow of the black hole in galaxy M87 (2019) and then the one in our own galaxy (2022)."),
          ("A hidden partner", "2022", VIOLET,
           "Gaia spotted a Sun-like star circling something dark. The invisible companion is the nearest black hole known.")]


def callout(x, y, w, h, title, body, tx, ty, side):
    """Box with a title and text, joined by a line to the point (tx, ty)."""
    sx = x + w if side == "r" else (x if side == "l" else x + w / 2)
    sy = y + h / 2 if side in "rl" else y + h
    a(f'<line x1="{sx}" y1="{sy}" x2="{tx}" y2="{ty}" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 4"/>')
    a(f'<circle cx="{tx}" cy="{ty}" r="4" fill="#fde68a"/>')
    rect(x, y, w, h, "#111c3f", "#334155", 1.5, 10)
    text(x + 14, y + 26, title, 15.5, 800, "#fde68a")
    para(x + 14, y + 46, body, w - 28, 12.5, 400, LIGHT, 1.35)


def build(path):
    begin()
    header(5, "Black holes", "Regions of space where gravity is so strong that nothing, not even light, can get out", HOLE)
    px, py, pw, ph = 40, 160, 920, 590
    space(px, py, pw, ph, seed=21)
    a(f'<defs><clipPath id="bh5"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="18"/></clipPath></defs><g clip-path="url(#bh5)">')
    cx, cy = 500, 455
    black_hole(cx, cy, 58, disk=True, jets=True)
    a('</g>')
    callout(70, 186, 280, 100, "Jets", "Beams of particles thrown out near the poles at almost the speed of light.", 480, 270, "r")
    callout(650, 350, 290, 104, "Accretion disc", "Hot gas spiralling in. It glows in X-rays long before it is swallowed.", 620, 475, "l")
    callout(70, 500, 290, 106, "Event horizon", "The point of no return. Inside it, escaping would need to be faster than light.", 454, 465, "r")
    callout(430, 622, 330, 100, "Singularity", "At the centre, all the mass is thought to be crushed to a single point.", 500, 462, "t")
    label(px + pw - 20, py + 32, "artist's view, not to scale", DIM, 13.5, 600, "end")
    # three sizes
    x0, w0 = 976, 904
    ch = (ph - 2 * 16) / 3
    for i, (name, mass, role, body, r) in enumerate(SIZES):
        y = py + i * (ch + 16)
        card(x0, y, w0, ch, HOLE, band=7)
        a(f'<rect x="{x0+24}" y="{y+22}" width="110" height="{ch-44}" rx="12" fill="#0b1430"/>')
        black_hole(x0 + 79, y + ch / 2, r, disk=False)
        text(x0 + 158, y + 42, name, 21, 800, shade(HOLE, .1))
        text(x0 + w0 - 24, y + 42, mass, 15, 700, MUTED, "end")
        text(x0 + 158, y + 66, role.upper(), 12.5, 800, shade(HOLE, .3), extra='letter-spacing="1.5"')
        para(x0 + 158, y + 94, body, w0 - 190, 14.5, 400, INK, 1.4)
    # how we know
    text(40, 782, "HOW WE KNOW THEY EXIST", 15, 800, MUTED, extra='letter-spacing="2"')
    n, g = 4, 14
    cw = (1840 - (n - 1) * g) / n
    y1, h1 = 796, 224
    for i, (t, when, col, body) in enumerate(PROOFS):
        x = 40 + i * (cw + g)
        card(x, y1, cw, h1, col, band=7)
        badge(x + 38, y1 + 42, i + 1, col, 18, 19)
        text(x + 66, y1 + 48, t, 20, 800, shade(col, .1))
        text(x + 24, y1 + 88, when, 15, 800, MUTED)
        para(x + 24, y1 + 118, body, cw - 46, 14.5, 400, INK, 1.42)
    footer(5, "A black hole is not a cosmic vacuum cleaner: if the Sun became one of the same mass, the planets would keep orbiting as they do now.")
    end(path)
