"""Part 3: the war day by day (timeline)."""
import math

from core import *
from illustrations import *
from ..local import *

X0, DX = 270, 64          # day 0 and width of one day
XM0, XM1 = 1668, 1872     # zone "months"
YT, YB = 232, 520         # top and bottom of the chart

PHASES = [(0, 2, "Infiltration", RED), (2, 5, "Border battle", OCHRE),
          (5, 10, "Counter-attack", BLUE), (10, 21, "Clean-up and repair", GREEN)]

# (icon, label, start, peak start, peak end, end, colour, note)
ROWS = [
    ("espirro", "Can infect others", 0.7, 1.5, 4, 7, RED, "starts before symptoms"),
    ("garganta", "Scratchy throat", 0.8, 1, 3, 5, PINK, "often the first sign"),
    ("espirro", "Sneezing", 1, 1.5, 3, 6, ORANGE, ""),
    ("nariz", "Nose", 1.5, 2, 5, 10, TEAL, "runny at first, then blocked"),
    ("febre", "Fever and chills", 1, 1.5, 4, 5, RED, "mainly with flu: 3 to 4 days"),
    ("dores", "Body aches", 1, 1.5, 4, 6, OCHRE, "and headache"),
    ("cansaco", "Tiredness", 1.5, 2, 6, 16, VIOLET, "can drag on"),
    ("tosse", "Cough", 2.5, 4, 9, 21, BLUE, ""),
    ("olfato", "Smell", 3, 4, 10, 21, PURPLE, ""),
]


def xd(d):
    return X0 + d * DX


def bump(d, p, k):
    if d <= 0:
        return 0.0
    return (d / p) ** k * math.exp(k * (1 - d / p))


CURVES = [
    ("Virus", RED, lambda d: 0.95 * bump(d, 3, 2.5), 0.0, (2.6, -16)),
    ("Innate troops", ORANGE, lambda d: 0.78 * bump(d - 0.4, 3.4, 2.2), 0.0, (6.0, -4)),
    ("T cells", BLUE, lambda d: 0.72 * bump(d, 8.5, 6) + (0.1 if d > 12 else 0.1 * max(0, d - 8) / 4), 0.1, (9.2, -14)),
    ("Antibodies", GREEN, lambda d: 0.9 / (1 + math.exp(-(d - 9) / 1.6)) * (1 - 0.008 * max(0, d - 16)), 0.55, (15.5, -14)),
]


def ypos(v):
    return YB - v * (YB - YT)


def build(path):
    begin()
    header(3, "The war day by day", "The timeline of a typical infection: who fights, when, and what the person feels", INDIGO)
    # phases
    for (d0, d1, name, c) in PHASES:
        rect(xd(d0) + 2, 160, (d1 - d0) * DX - 4, 34, tint(c, .85), None, 0, 10)
        text((xd(d0) + xd(d1)) / 2, 183, name, 14 if d1 - d0 > 2 else 13, 800, shade(c, .15), "middle")
        a(f'<line x1="{xd(d0)}" y1="198" x2="{xd(d0)}" y2="{YB}" stroke="{LINE}" stroke-width="1.5" stroke-dasharray="4 5"/>')
    rect(XM0, 160, XM1 - XM0, 34, tint(BROWN, .85), None, 0, 10)
    text((XM0 + XM1) / 2, 183, "Memory", 14, 800, shade(BROWN, .1), "middle")
    # axes
    line(X0, YB, xd(21) + 20, YB, MUTED, 2)
    line(XM0 - 6, YB, XM1, YB, MUTED, 2)
    for k in (-1, 1):
        a(f'<line x1="{(xd(21)+XM0)/2 + k*6 - 6:.0f}" y1="{YB+10}" x2="{(xd(21)+XM0)/2 + k*6 + 6:.0f}" y2="{YB-10}" stroke="{MUTED}" stroke-width="2"/>')
    for d in range(0, 22):
        if d % 2 == 0 or d == 21:
            text(xd(d), YB + 26, str(d), 14, 700 if d % 7 == 0 else 500, MUTED, "middle", raw=True)
        a(f'<line x1="{xd(d)}" y1="{YB}" x2="{xd(d)}" y2="{YB+6}" stroke="{MUTED}" stroke-width="1.5"/>')
    text((XM0 + XM1) / 2, YB + 26, "months later", 14, 700, MUTED, "middle")
    text(40, YB + 26, "Days since infection", 15, 800, INK)
    text(40, 236, "Who fights", 18, 800, INK)
    para(40, 262, "Relative intensity, schematic", 200, 14, 500, MUTED, 1.3)
    # curves and legend
    for i, (name, c, *_r) in enumerate(CURVES):
        ly = 322 + i * 34
        a(f'<line x1="42" y1="{ly-5}" x2="74" y2="{ly-5}" stroke="{c}" stroke-width="4" stroke-linecap="round"/>')
        text(86, ly, name, 16, 800, c)
    for (name, c, f, mem, (ld, dy)) in CURVES:
        pts = [(xd(i / 10), ypos(f(i / 10))) for i in range(0, 214)]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        a(f'<path d="{d} L{xd(21.3):.1f},{YB} L{xd(0)},{YB} Z" fill="{c}" fill-opacity="0.08"/>')
        a(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="3.5" stroke-linejoin="round"/>')
        if mem:
            a(f'<path d="M{XM0},{ypos(mem):.1f} C{XM0+80},{ypos(mem):.1f} {XM1-80},{ypos(mem*0.8):.1f} {XM1},{ypos(mem*0.8):.1f}" fill="none" stroke="{c}" stroke-width="3.5"/>')
    text(XM0 + 10, ypos(0.55) - 14, "reserve antibodies", 13, 700, GREEN)
    text(XM0 + 10, ypos(0.1) - 12, "memory cells", 13, 700, BLUE)
    # symptoms
    y0, rh = 586, 32
    text(40, y0 - 14, "What the person feels", 18, 800, INK)
    rect(X0 - 6, y0 - 2, xd(21) - X0 + 12, rh * len(ROWS) + 4, "#fff", LINE, 1.5, 8)
    for i, (icon, label, s0, p0, p1, s1, c, note) in enumerate(ROWS):
        y = y0 + i * rh
        if i % 2:
            a(f'<rect x="{X0-4}" y="{y}" width="{xd(21)-X0+8}" height="{rh}" fill="{LINE}" fill-opacity="0.35"/>')
        sym(icon, 58, y + rh / 2, 0.62, c)
        text(82, y + rh / 2 + 5, label, 15, 700, INK)
        rect(xd(s0), y + 8, (s1 - s0) * DX, rh - 16, c, None, 0, 8, op=0.25)
        rect(xd(p0), y + 8, (p1 - p0) * DX, rh - 16, c, None, 0, 8)
        if note:
            text(xd(s1) + 10, y + rh / 2 + 5, note, 13.5, 600, MUTED, style="italic")
    # cough and sense of smell continue
    yt = y0 + 7 * rh + rh / 2
    arrow(xd(21), yt, XM0 - 8, yt, BLUE, 2.5)
    text(XM0, yt + 5, "lasts 17.8 days on average", 13.5, 700, BLUE)
    yo = y0 + 8 * rh + rh / 2
    a(f'<line x1="{xd(21)}" y1="{yo}" x2="{XM0-8}" y2="{yo}" stroke="{PURPLE}" stroke-width="2.5" stroke-dasharray="5 4"/>')
    text(XM0, yo + 5, "mainly COVID-19", 13.5, 700, PURPLE)
    # notes
    notes = [
        (RED, "Contagious before you feel ill", "With flu, virus shedding starts about 1 day before symptoms and peaks on day 2."),
        (OCHRE, "Symptoms are the noise of battle", "Fever, aches and mucus come mostly from the body's own response, not directly from the virus."),
        (BLUE, "Different clocks", "Typical timing for flu and colds. With COVID-19 everything starts 1 to 3 days later and the virus peaks around days 5 to 6."),
    ]
    nw = 600
    for i, (c, t, d) in enumerate(notes):
        x = 40 + i * (nw + 20)
        card(x, 896, nw, 128, c)
        text(x + 30, 930, t, 17, 800, c)
        para(x + 30, 958, d, nw - 54, 14.5, 400, INK, 1.38)
    footer(3, "Diagram based on averages; every person and every virus has its own pace. Sources: Carrat et al. 2008; Eccles 2005; Ebell et al. 2013; Killingley et al. 2022")
    end(path)
