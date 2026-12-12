"""Cover."""
from core import *
from core.layout import GUIDE
from illustrations import *
from ..local import *

PARTS = [(1, "From motion to electricity", "Magnet, coils and turbines", GEN),
         (2, "Power stations and sources", "Water, wind, sun, atom and fuels", GREEN),
         (3, "Direct and alternating", "Why the grid is alternating", ACC),
         (4, "Why high voltage", "Less current, fewer losses", MAT),
         (5, "Voltage levels", "From 400 kV to 230 V", AT),
         (6, "Substations", "Transformers and who does what", MT),
         (7, "Right to our home", "Villages, cities, industries and homes", BT),
         (8, "Balance and numbers", "Generation = demand, every second", TEAL)]
KEY = [("Generator", "15 to 25 kV", GEN), ("Transmission", "400 kV", MAT),
       ("Distribution", "60 kV and 15 kV", MT), ("At home", "230 V", BT)]


def build(path):
    begin()
    a(f'<circle cx="1780" cy="110" r="250" fill="{AMBER}" fill-opacity="0.06"/>')
    a(f'<circle cx="1590" cy="-40" r="190" fill="{RED}" fill-opacity="0.05"/>')
    title = T(GUIDE["name"]).split(" · ")[0]
    text(64, 96, "ILLUSTRATED ENERGY GUIDE", 16, 800, AMBER, extra='letter-spacing="3"')
    text(60, 190, title, 88, 800, INK, raw=True)
    text(64, 240, "From power station to socket: how electricity is generated, transmitted and distributed", 27, 500, MUTED)
    # scene: from generation to the home
    X, Y, WW, HH = 40, 270, 1840, 310
    rect(X, Y, WW, HH, SKY, None, 0, 18)
    cloud_bg(420, 316, 1.3); cloud_bg(1180, 330, 1.1); cloud_bg(1560, 312, 1.4, 0.8)
    gy = 538
    ground(X, gy, WW, 42)
    # generation
    wind_turbine(120, gy, 135, 10); wind_turbine(215, gy, 105, 50)
    dam(320, gy, 150, 120)
    cooling_tower(560, gy, 80, 120)
    solar_array(710, gy, 150, 46)
    # step-up and transmission
    substation(900, gy, 170, TEAL)
    p = [pylon(1010 + i * 200, gy, 220) for i in range(3)]
    wires(p[0], p[1], MAT, 0.03, 2.6); wires(p[1], p[2], MAT, 0.03, 2.6)
    substation(1575, gy, 150, TEAL)
    # distribution
    q = [pole(1690 + i * 50, gy, 110) for i in range(3)]
    wires(q[0], q[1], MT, 0.04, 2); wires(q[1], q[2], MT, 0.04, 2)
    dwelling(1845, gy, 60, 56, "#b45309")
    tag_v(900, 372, "15 → 400 kV", GEN)
    tag_v(1240, 306, "400 kV", MAT)
    tag_v(1560, 386, "400 → 60 kV", AT)
    tag_v(1730, 330, "15 kV", MT)
    tag_v(1845, 440, "230 V", BT)
    # index
    text(64, 612, "IN THIS GUIDE", 15, 800, MUTED, extra='letter-spacing="2"')
    n, g = 8, 14
    cw = (1840 - (n - 1) * g) / n
    for i, (k, t, d, c) in enumerate(PARTS):
        x, y = 40 + i * (cw + g), 628
        card(x, y, cw, 220, c, band=8)
        badge(x + 38, y + 50, k, c, 22, 22)
        yy = para(x + 20, y + 102, t, cw - 34, 18, 800, INK, 1.25)
        para(x + 20, yy + 6, d, cw - 34, 14, 500, MUTED)
    rect(40, 868, 1840, 140, "#fff", LINE, 2, 18)
    text(68, 906, "The voltage along the way", 20, 800, INK)
    for i, (k, v, c) in enumerate(KEY):
        x = 68 + i * 455
        y = 962
        wk = tw(k, 15, 800) + 26
        rect(x, y - 21, wk, 30, c, None, 0, 15)
        text(x + wk / 2, y - 1, k, 15, 800, "#fff", "middle")
        text(x + wk + 10, y - 1, "= " + T(v), 15.5, 600, INK, raw=True)
    end(path)
