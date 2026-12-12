"""Part 4: stars, how they live and die."""
import math

from core import *
from illustrations import *
from ..local import *

CLASSES = [("O", "above 30,000 K", "#93c5fd", 1.0), ("B", "10,000 to 30,000 K", "#bfdbfe", 1.2), ("A", "7,500 to 10,000 K", "#e2e8f0", 1.2),
           ("F", "6,000 to 7,500 K", "#fef9c3", 1.3), ("G", "5,200 to 6,000 K · the Sun", "#fde68a", 1.6), ("K", "3,700 to 5,200 K", "#fdba74", 1.4),
           ("M", "below 3,700 K", "#f87171", 1.3)]

CARDS = [("Red dwarfs", RED,
          "The most common stars, about 3 out of 4. Small, cool and dim, they burn so slowly that they can shine for trillions of years. Proxima Centauri is one."),
         ("White dwarfs", SLATE,
          "The hot core left by a Sun-like star: as big as the Earth, yet a teaspoon would weigh several tonnes. This is how the Sun will end, in about 5 billion years."),
         ("Brown dwarfs", BROWN,
          "Too small to be stars: they never start to burn hydrogen. Between a giant planet and a star, they glow faintly in infrared light."),
         ("Neutron stars", VIOLET,
          "The collapsed core of a supernova: more than a Sun squeezed into a ball about 20 km wide. Some spin hundreds of times a second and are seen as pulsars.")]


def stage(x, y, kind, name, sub):
    """One stage of a star's life, centred on (x, y)."""
    if kind == "nebula":
        nebula(x, y, 62, seed=8)
    elif kind == "proto":
        a(f'<circle cx="{x}" cy="{y}" r="34" fill="#fb923c" opacity="0.25"/>')
        star_ball(x, y, 16, "#fb923c")
    elif kind == "blue":
        star_ball(x, y, 21, "#93c5fd")
    elif kind == "sun":
        star_ball(x, y, 18, "#fde68a")
    elif kind == "reddwarf":
        star_ball(x, y, 11, "#f87171")
    elif kind == "supergiant":
        star_ball(x, y, 42, "#f87171")
    elif kind == "giant":
        star_ball(x, y, 32, "#fb923c")
    elif kind == "supernova":
        a(f'<g transform="translate({x} {y})">' + "".join(
            f'<path d="M0,0 L{34*math.cos(math.radians(k*30)):.1f},{34*math.sin(math.radians(k*30)):.1f}" stroke="#fde68a" stroke-width="3" stroke-linecap="round"/>'
            for k in range(12)) + '</g>')
        a(f'<circle cx="{x}" cy="{y}" r="24" fill="#fff7c2" opacity="0.85"/><circle cx="{x}" cy="{y}" r="14" fill="#fff"/>')
    elif kind == "pnebula":
        a(f'<circle cx="{x}" cy="{y}" r="36" fill="none" stroke="#67e8f9" stroke-width="12" opacity="0.4"/>')
        a(f'<circle cx="{x}" cy="{y}" r="36" fill="none" stroke="#f9a8d4" stroke-width="3" opacity="0.8"/>')
        star_ball(x, y, 6, "#fff", glow=False)
    elif kind == "dwarf":
        star_ball(x, y, 8, "#f1f5f9")
    elif kind == "remnant":
        star_ball(x - 30, y, 5, "#c4b5fd", glow=True)
        black_hole(x + 24, y, 12, disk=False)
    label(x, y + 66, name, LIGHT, 14.5, 800, "middle")
    if sub:
        para(x, y + 84, sub, 270, 12, 500, DIM, 1.25, "middle")


def build(path):
    begin()
    header(4, "Stars: how they live and die", "A star's mass decides how it shines, how long it lives and how it ends", STAR)
    px, py, pw, ph = 40, 160, 1840, 480
    space(px, py, pw, ph, seed=14)
    # common start
    stage(150, 400, "nebula", "Gas cloud", "gravity pulls it together")
    stage(330, 400, "proto", "Protostar", "it heats up and ignites")
    arrow = lambda x1, y1, x2, y2: a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round" marker-end="url(#ah-94a3b8)"/>')
    arrow(228, 400, 290, 400)
    xs = [540, 850, 1160, 1480]
    lanes = [(270, "More than 8 Suns", "#93c5fd",
              [("blue", "Blue star", "more than 8 Suns; lives a few million years"), ("supergiant", "Red supergiant", "swells to hundreds of Suns"),
               ("supernova", "Supernova", "the core collapses and the star explodes"), ("remnant", "Neutron star or black hole", "")]),
             (400, "About 0.5 to 8 Suns", "#fde68a",
              [("sun", "Sun-like star", "0.5 to 8 Suns; lives billions of years"), ("giant", "Red giant", "swells and throws off its outer layers"),
               ("pnebula", "Planetary nebula", "a glowing shell of gas"), ("dwarf", "White dwarf", "the cooling core")]),
             (530, "Less than 0.5 Suns", "#f87171",
              [("reddwarf", "Red dwarf", "less than 0.5 Suns; lives trillions of years"), None, None, ("dwarf", "White dwarf", "none has had time to get here yet")])]
    for ly, title, col, steps in lanes:
        arrow(375, 400, xs[0] - 58, ly)
        for k, st in enumerate(steps):
            if st:
                stage(xs[k], ly, *st)
            if k < 3:
                x1, x2 = xs[k] + (52 if st else 0), xs[k + 1] - 56
                if st is None:
                    continue
                if steps[k + 1] is None:
                    x2 = xs[3] - 56
                    a(f'<line x1="{x1}" y1="{ly}" x2="{x2}" y2="{ly}" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="3 7" stroke-linecap="round" marker-end="url(#ah-94a3b8)"/>')
                    label((x1 + x2) / 2, ly - 12, "trillions of years", DIM, 12.5, 700, "middle")
                else:
                    arrow(x1, ly, x2, ly)
    label(px + pw - 24, py + 34, "sizes and times are not to scale", DIM, 13.5, 600, "end")
    # colours
    y1 = py + ph + 14
    rect(40, y1, 1840, 112, "#fff", LINE, 2, 18)
    text(68, y1 + 34, "Stars have colours, and each colour means a temperature", 19, 800, STAR)
    sx, sw = 68, 1840 - 56
    tot = sum(c[3] for c in CLASSES)
    xx = sx
    for k, (cl, temp, col, wgt) in enumerate(CLASSES):
        w = sw * wgt / tot
        rect(xx, y1 + 50, w - 3, 34, col, None, 0, 8 if k in (0, 6) else 3)
        text(xx + 14, y1 + 74, cl, 19, 800, "#1e293b")
        text(xx + 14 + 24, y1 + 74, temp, 12.5, 700, "#1e293b")
        xx += w
    label(sx, y1 + 100, "hotter, bluer, brighter, shorter life", "#64748b", 12.5, 700)
    label(sx + sw - 4, y1 + 100, "cooler, redder, dimmer, longer life", "#64748b", 12.5, 700, "end")
    # small stars
    cy0 = y1 + 112 + 14
    ch = 1020 - cy0
    cw = (1840 - 3 * 12) / 4
    for i, (name, col, body) in enumerate(CARDS):
        x = 40 + i * (cw + 12)
        card(x, cy0, cw, ch, col, band=7)
        a(f'<rect x="{x+cw-98}" y="{cy0+14}" width="78" height="58" rx="10" fill="#0b1430"/>')
        if i == 0:
            star_ball(x + cw - 59, cy0 + 43, 9, "#f87171")
        elif i == 1:
            star_ball(x + cw - 59, cy0 + 43, 7, "#f1f5f9")
        elif i == 2:
            a(f'<circle cx="{x+cw-59}" cy="{cy0+43}" r="13" fill="#7c2d12"/><circle cx="{x+cw-62}" cy="{cy0+40}" r="5" fill="#c2410c" opacity="0.7"/>')
        else:
            star_ball(x + cw - 59, cy0 + 43, 4, "#c4b5fd")
        text(x + 24, cy0 + 40, name, 20, 800, shade(col, .1))
        para(x + 24, cy0 + 66 + 24, body, cw - 48, 14, 400, INK, 1.4)
    footer(4, "K = kelvin, a temperature scale: 0 K is about -273 °C, and the Sun's surface is about 5,800 K. Masses are given in Suns (1 Sun = the mass of our star).")
    end(path)
