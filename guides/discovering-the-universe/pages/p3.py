"""Part 3: planets around other stars."""
from core import *
from illustrations import *
from ..local import *

KINDS = [("Hot Jupiter", AMBER, 38, "#e8c39a", [(-.3, .2, "#b45309"), (.3, .2, "#c2874c")],
          "Giant gas planets very close to their star, with a year of just a few days. They were found first because they are the easiest to detect."),
         ("Super-Earth", TEAL, 25, "#4ade80", [(.1, .5, "#16a34a")],
          "Rocky or watery planets 1.5 to 2 times wider than the Earth. The Solar System has none, but they are common elsewhere."),
         ("Mini-Neptune", BLUE, 31, "#7dd3fc", [(-.2, .25, "#38bdf8")],
          "Between the Earth and Neptune in size, wrapped in a thick layer of gas. Among the most common kinds known."),
         ("Earth-sized", GREEN, 19, "#2563eb", [(-.1, .5, "#22a35a")],
          "Rocky planets about as wide as the Earth. Hard to see around Sun-like stars because the dip in light is tiny.")]
MILES = [("1992", "First planets found, around a pulsar, the core of a dead star"),
         ("1995", "51 Pegasi b: the first planet around a Sun-like star (Nobel Prize 2019)"),
         ("2009", "The Kepler telescope launches and finds thousands of candidates"),
         ("2016", "Proxima b, around the nearest star to the Sun, 4.2 light-years away"),
         ("2022", "Webb reads the air of a planet around another star"),
         ("2025", "The count passes 6,000 confirmed planets")]


def build(path):
    begin()
    header(3, "Planets around other stars", "More than 6,400 worlds are confirmed, and the list grows every week", EXO)
    pw, ph, y0 = (1840 - 32) / 3, 330, 160
    xs = [40 + i * (pw + 16) for i in range(3)]
    for x in xs:
        space(x, y0, pw, ph, seed=int(x))
    # 1. transit
    x = xs[0]
    label(x + 22, y0 + 34, "1 · The transit method", "#fde68a", 17, 800)
    star_ball(x + 190, y0 + 130, 56, "#fde68a")
    a(f'<circle cx="{x+215}" cy="{y0+130}" r="15" fill="#0b1430" stroke="#475569" stroke-width="1.5"/>')
    a(f'<path d="M{x+300},{y0+130} L{x+380},{y0+130}" stroke="#475569" stroke-width="2" stroke-dasharray="4 5"/>')
    world(x + 440, y0 + 130, 15, "#7dd3fc")
    gx, gy, gw = x + 40, y0 + 262, pw - 80
    a(f'<path d="M{gx},{gy-48} L{gx+gw*0.3},{gy-48} L{gx+gw*0.34},{gy-30} L{gx+gw*0.62},{gy-30} L{gx+gw*0.66},{gy-48} L{gx+gw},{gy-48}" fill="none" stroke="#7dd3fc" stroke-width="3" stroke-linejoin="round"/>')
    a(f'<line x1="{gx}" y1="{gy-8}" x2="{gx+gw}" y2="{gy-8}" stroke="#475569" stroke-width="1.5"/>')
    label(gx, gy + 12, "brightness of the star over time", DIM, 12.5, 600)
    para(x + 22, y0 + 62, "A planet that crosses in front of its star blocks a little of the light.", pw - 44, 13.5, 500, LIGHT, 1.35)
    # 2. wobble
    x = xs[1]
    label(x + 22, y0 + 34, "2 · The wobble method", "#fde68a", 17, 800)
    para(x + 22, y0 + 62, "A planet's pull makes its star wobble. The star's colour shifts slightly as it moves.", pw - 44, 13.5, 500, LIGHT, 1.35)
    cx0, cy0 = x + pw / 2, y0 + 170
    a(f'<ellipse cx="{cx0}" cy="{cy0}" rx="170" ry="52" fill="none" stroke="#475569" stroke-width="1.5" stroke-dasharray="5 6"/>')
    star_ball(cx0 - 22, cy0 + 4, 26, "#fde68a", glow=False)
    a(f'<circle cx="{cx0-22}" cy="{cy0+4}" r="26" fill="none" stroke="#94a3b8" stroke-width="1" stroke-dasharray="3 3" opacity="0"/>')
    world(cx0 + 150, cy0 - 14, 9, "#7dd3fc")
    a(f'<path d="M{cx0-80},{cy0+4} L{cx0-110},{cy0+4}" stroke="#60a5fa" stroke-width="3" marker-end="url(#ah-94a3b8)"/>')
    for k in range(6):
        a(f'<rect x="{x+40+k*(pw-80)/6}" y="{y0+268}" width="{(pw-80)/6+1}" height="16" fill="hsl({k*7+215},80%,60%)" opacity="0.9"/>')
    a(f'<line x1="{x+40+(pw-80)*0.28}" y1="{y0+262}" x2="{x+40+(pw-80)*0.28}" y2="{y0+290}" stroke="#fff" stroke-width="3"/>')
    label(x + 40, y0 + 312, "bluer: moving towards us", "#93c5fd", 12.5, 700)
    label(x + pw - 40, y0 + 312, "redder: moving away", "#fca5a5", 12.5, 700, "end")
    # 3. habitable zone
    x = xs[2]
    label(x + 22, y0 + 34, "3 · The habitable zone", "#fde68a", 17, 800)
    a(f'<defs><clipPath id="hz"><rect x="{x}" y="{y0}" width="{pw}" height="{ph}" rx="18"/></clipPath></defs><g clip-path="url(#hz)">')
    hx, hy = x + 70, y0 + 190
    for r, c, w in ((130, "#ef4444", 90), (230, "#22c55e", 110), (340, "#60a5fa", 110)):
        a(f'<circle cx="{hx}" cy="{hy}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}" opacity="0.30"/>')
    a('</g>')
    star_ball(hx, hy, 30, "#fde68a")
    world(hx + 120, hy, 9, "#fcd34d")
    world(hx + 212, hy, 11, "#2563eb", [(-.1, .5, "#22a35a")])
    world(hx + 320, hy, 8, "#ea580c")
    label(hx + 120, hy + 70, "too hot", "#fca5a5", 13, 700, "middle")
    label(hx + 215, hy + 70, "liquid water", "#86efac", 13, 700, "middle")
    label(hx + 320, hy + 70, "too cold", "#93c5fd", 13, 700, "middle")
    para(x + 22, y0 + 62, "Not too hot, not too cold: a planet there could have liquid water.", pw - 44, 13.5, 500, LIGHT, 1.35)
    # other methods
    ty = y0 + ph + 14
    text(40, ty + 22, "OTHER WAYS", 14, 800, MUTED, extra='letter-spacing="2"')
    tx = 190
    for t in ("Direct imaging", "Gravitational microlensing", "Gaia's precise star positions"):
        wk = tw(t, 13.5, 700) + 26
        rect(tx, ty + 4, wk, 26, tint(EXO, .86), None, 0, 13)
        text(tx + wk / 2, ty + 22, t, 13.5, 700, shade(EXO, .25), "middle")
        tx += wk + 10
    # kinds of planets
    ky, kh = ty + 46, 238
    cw = (1840 - 3 * 12) / 4
    for i, (name, col, r, pc, bands, body) in enumerate(KINDS):
        x = 40 + i * (cw + 12)
        card(x, ky, cw, kh, col, band=7)
        world(x + 62, ky + 62, r, pc, bands)
        text(x + 124, ky + 56, name, 20, 800, shade(col, .1))
        para(x + 24, ky + 118, body, cw - 44, 14, 400, INK, 1.4)
    # milestones and worlds
    my = ky + kh + 14
    mh = 1020 - my
    mw = 1130
    card(40, my, mw, mh, EXO, band=7)
    text(68, my + 36, "Milestones", 19, 800, EXO)
    for i, (d, t) in enumerate(MILES):
        cx = 68 + (i // 3) * 555
        cy = my + 62 + (i % 3) * 44
        text(cx, cy + 14, d, 15, 800, shade(EXO, .15))
        para(cx + 56, cy + 14, t, 480, 14, 400, INK, 1.25)
    card(40 + mw + 16, my, 1840 - mw - 16, mh, STAR, band=7)
    text(40 + mw + 44, my + 36, "Worlds worth knowing", 19, 800, shade(STAR, .2))
    yy = my + 62
    for t in ("TRAPPIST-1: seven Earth-sized planets around a small red star, 40 light-years away",
              "WASP-76 b: a scorching giant where iron is thought to rain on the night side",
              "K2-18 b: a sub-Neptune in the habitable zone; signs of molecules are still debated"):
        rect(40 + mw + 44, yy + 6, 6, 6, STAR, None, 0, 3)
        yy = para(40 + mw + 60, yy + 14, t, 1840 - mw - 16 - 90, 13.5, 400, INK, 1.3) + 6
    footer(3, "Count from the NASA Exoplanet Archive, December 2026. 1 light-year is about 9.5 trillion km. The habitable zone is only a starting point: it does not mean a planet is habitable.")
    end(path)
