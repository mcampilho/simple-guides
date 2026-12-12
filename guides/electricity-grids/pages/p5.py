"""Part 5: the voltage levels."""
from core import *
from illustrations import *
from ..local import *

LEVELS = [
    ("Extra-high voltage (EHV)", "over 110 kV", "400 · 220 · 150 kV", MAT,
     "The motorways of electricity: they link the big power stations, the main substations and the interconnections with Spain.",
     "hundreds of km", "REN"),
    ("High voltage (HV)", "45 to 110 kV", "60 kV", AT,
     "Carries energy from the transmission grid to each region's substations and feeds large industries.",
     "tens of km", "E-Redes"),
    ("Medium voltage (MV)", "1 to 45 kV", "30 · 15 · 10 kV", MT,
     "It runs through municipalities and parishes and links transformer stations, mid-sized factories, hospitals and shopping centres.",
     "a few to tens of km", "E-Redes"),
    ("Low voltage (LV)", "up to 1 kV", "400 / 230 V", BT,
     "The street network: it connects each home, shop and small office to the nearest transformer station.",
     "up to a few hundred metres", "E-Redes"),
]


def icon(i, cx, by):
    if i == 0:
        pylon(cx, by, 112)
    elif i == 1:
        pylon(cx, by, 92, "#7c8a9d")
    elif i == 2:
        p = pole(cx, by, 108)
        wires([(cx - 70, p[0][1] + 6)], [p[0]], MT, 0.0, 2.2)
    else:
        p = pole(cx, by, 84, "#92400e")
        a(f'<path d="M{cx} {by-70} q40 10 80 0" fill="none" stroke="#334155" stroke-width="2.4"/>')
        a(f'<path d="M{cx} {by-64} q-40 10 -80 0" fill="none" stroke="#334155" stroke-width="2.4"/>')


def build(path):
    begin()
    header(5, "The voltage levels", "Electricity steps down, like water through ever smaller pipes", AT)
    rh, gap = 148, 14
    for i, (name, rng, volts, c, usage, reach_txt, op) in enumerate(LEVELS):
        y = 160 + i * (rh + gap)
        card(40, y, 1840, rh, c)
        rect(52, y + 12, 220, rh - 24, tint(c, .92), None, 0, 12)
        icon(i, 162, y + rh - 22)
        yy = para(300, y + 46, name, 340, 20, 800, c, 1.2)
        text(300, yy + 6, rng, 16, 600, MUTED)
        text(670, y + 40, "VOLTAGES IN PORTUGAL", 12, 800, MUTED, extra='letter-spacing="1.5"')
        text(670, y + 88, volts, 27, 800, shade(c, .15), raw=True)
        para(1030, y + 46, usage, 450, 15, 400, INK, 1.42)
        text(1520, y + 40, "TYPICAL REACH", 12, 800, MUTED, extra='letter-spacing="1.5"')
        para(1520, y + 66, reach_txt, 330, 15.5, 700, INK, 1.3)
        text(1520, y + 108, "OPERATOR", 12, 800, MUTED, extra='letter-spacing="1.5"')
        pill(1520 + (38 if op == "REN" else 45), y + 128, op, c, "#fff", 13, 800, 12, 76 if op == "REN" else 90)
    # --- who does what
    y, h = 826, 204
    card(40, y, 1230, h, TEAL)
    text(68, y + 36, "Who does what in Portugal", 18.5, 800, TEAL)
    boxes = [("Producers", "power stations of every kind", GEN), ("REN", "carries at EHV", MAT),
             ("E-Redes", "distributes at HV, MV and LV", MT), ("Customers", "homes, shops and factories", BT)]
    bw, gp = 250, 56
    for i, (t, s, c) in enumerate(boxes):
        x = 68 + i * (bw + gp)
        rect(x, y + 58, bw, 84, tint(c, .9), c, 2, 14)
        text(x + bw / 2, y + 94, t, 20, 800, shade(c, .15), "middle")
        text(x + bw / 2, y + 120, s, 14, 600, INK, "middle")
        if i < 3:
            arrow(x + bw + 6, y + 100, x + bw + gp - 6, y + 100, c, 3)
    rect(68, y + 156, 1174, 34, "#f8fafc", LINE, 2, 10, dash=True)
    text(655, y + 179, "The supplier is the company that sells the energy and sends the bill; the electricity always flows through the same grids.", 14, 600, MUTED, "middle")
    # --- analogy
    rect(1290, y, 590, h, tint(WATER, .9), None, 0, 18)
    a(f'<path d="M1322 {y+24} q-11,15 -11,22 a11,11 0 0 0 22,0 q0,-7 -11,-22 z" fill="{WATER}"/>')
    text(1348, y + 44, "IN THE WATER ANALOGY", 12.5, 800, shade(WATER, .2), extra='letter-spacing="1.5"')
    for i, (c, k, v) in enumerate(((MAT, "EHV", "big trunk mains between regions"), (AT, "HV", "regional mains"),
                                   (MT, "MV", "town and city networks"), (BT, "LV", "service pipes and household taps"))):
        yy = y + 84 + i * 29
        pill(1340, yy - 4, k, c, "#fff", 13, 800, 10, 54)
        text(1384, yy, v, 15, 600, INK)
    footer(5, "Voltage classification used in Portuguese regulation (REN: national transmission grid; E-Redes: national distribution grid).")
    end(path)
