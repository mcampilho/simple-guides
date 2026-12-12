"""Part 7: right to our home."""
from core import *
from illustrations import *
from ..local import *

DARK = "#334155"


def block(cx, by, w, h, color="#94a3b8"):
    """Apartment building with windows."""
    x, y = cx - w / 2, by - h
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" fill="#f1f5f9" stroke="{color}" stroke-width="2.4"/>')
    for r in range(int(h // 34)):
        for c in range(int(w // 30)):
            lit = (r * 3 + c) % 4 != 0
            a(f'<rect x="{x+10+c*30:.1f}" y="{y+12+r*34:.1f}" width="16" height="20" rx="2" fill="{"#fde68a" if lit else "#cbd5e1"}"/>')


def build(path):
    begin()
    header(7, "Right to our home", "From the distribution substation to the socket: the last stretch changes with the place", BT)
    X, Y, WW, HH = 40, 160, 1840, 430
    rect(X, Y, WW, HH, SKY, None, 0, 18)
    cloud_bg(420, 250, 1.1); cloud_bg(1030, 262, 1.2); cloud_bg(1790, 262, 1.0)
    gy = 470
    ground(X, gy, WW, HH - (gy - Y), "#cfe8c9")
    # underground
    rect(X, gy + 24, WW, HH - (gy - Y) - 24, "#e7dccb", None, 0, 0)
    a(f'<path d="M{X} {Y+HH-18} H{X+WW}" stroke="none"/>')
    text(X + WW - 24, Y + HH - 14, "underground", 13, 700, "#a16207", "end")
    # HV entry and substation
    p = pylon(90, gy, 200)
    substation(300, gy, 230, TEAL)
    tag_v(90, 232, "60 kV", AT)
    tag_v(300, 300, "60 → 15 kV", MT)
    # --- village
    text(560, 200, "VILLAGE", 15, 800, MUTED, extra='letter-spacing="2"')
    pill(660, 232, "overhead network", MT, "#fff", 13.5, 800, 12)
    q0 = pole(470, gy, 140)
    q1 = transformer_pole(640, gy, 150)
    wires(q0, q1, MT, 0.04, 2.2)
    for hx in (570, 700, 800):
        dwelling(hx + 10, gy + 4, 84, 70, "#b45309")
    for hx, dx in ((570, 0), (700, 0), (800, 0)):
        a(f'<path d="M{660+20} {gy-80} Q{(660+hx)/2+20} {gy-40} {hx+10} {gy-62}" fill="none" stroke="{DARK}" stroke-width="2"/>')
    tag_v(560, 380, "15 kV", MT)
    tag_v(760, 330, "230 V", BT)
    # link between zones (MV)
    wires([q1[2]], [(880, gy - 120)], MT, 0.03, 2.2)
    pole(880, gy, 120)
    # --- city (underground)
    text(1140, 200, "CITY", 15, 800, MUTED, extra='letter-spacing="2"')
    pill(1240, 232, "underground network", MT, "#fff", 13.5, 800, 12)
    for bx, bh in ((1060, 150), (1160, 190), (1290, 130), (1400, 170)):
        block(bx, gy, 76, bh)
    transformer_cabin(960, gy, 1.2, TEAL)
    a(f'<path d="M880 {gy} V{gy+40} H960 V{gy}" fill="none" stroke="{MT}" stroke-width="3.5" stroke-dasharray="9 5"/>')
    a(f'<path d="M960 {gy} V{gy+60} H1400" fill="none" stroke="{BT}" stroke-width="3.5" stroke-dasharray="9 5"/>')
    for bx in (1060, 1160, 1290, 1400):
        a(f'<path d="M{bx} {gy+60} V{gy}" stroke="{BT}" stroke-width="3.5" stroke-dasharray="9 5"/>')
    tag_v(880, gy + 66, "15 kV", MT)
    tag_v(1180, gy + 82, "400 / 230 V", BT)
    # --- industry and railway
    text(1500, 200, "INDUSTRY", 15, 800, MUTED, extra='letter-spacing="2"')
    pill(1600, 232, "MV connection", MT, "#fff", 13.5, 800, 12)
    r0 = pole(1480, gy, 130)
    wires([(1400, gy - 110)], [r0[0]], MT, 0.03, 2.2)
    factory(1700, gy, 180, 100, SLATE)
    transformer_cabin(1590, gy, 1.2, TEAL)
    wires([r0[1]], [(1590, gy - 76)], MT, 0.04, 2.2)
    a(f'<path d="M1636 {gy-30} H1640" stroke="{BT}" stroke-width="3"/>')
    tag_v(1590, 330, "15 kV", MT)
    # --- bottom row
    y, h, w = 610, 420, 445
    def zone(x, color, title, body, plus, minus, art):
        card(x, y, w, h, color)
        yy = para(x + 28, y + 38, title, w - 56, 18.5, 800, color, 1.25)
        yy = para(x + 28, yy + 8, body, w - 56, 14.5, 400, INK, 1.42) + 14
        for sgn, col, t in (("+", GREEN, plus), ("−", RED, minus)):
            a(f'<circle cx="{x+37}" cy="{yy-4}" r="9" fill="{col}"/>')
            text(x + 37, yy + 1, sgn, 14, 800, "#fff", "middle", raw=True)
            yy = para(x + 55, yy, t, w - 84, 14, 600, INK, 1.35) + 9
        rect(x + 20, y + h - 170, w - 40, 150, SKY, None, 0, 12)
        a(f'<rect x="{x+20}" y="{y+h-38}" width="{w-40}" height="18" fill="#cfe8c9"/>')
        art(x + w / 2, y + h - 38)

    def art1(cx, by):
        transformer_pole(cx - 70, by, 120)
        dwelling(cx + 60, by + 2, 90, 74, "#b45309")

    def art2(cx, by):
        transformer_cabin(cx - 90, by, 1.3, TEAL)
        block(cx - 10, by, 70, 110)
        block(cx + 80, by, 70, 84)

    def art3(cx, by):
        factory(cx + 30, by, 150, 80, SLATE)
        pole(cx - 100, by, 100)
    zone(40, MT, "In the village: overhead lines",
         "The wires run on poles and the transformer sits at the top of one.", "cheap and easy to repair", "exposed to wind, ice and trees", art1)
    zone(40 + 465, TEAL, "In the city: underground cables",
         "Buried cables and stations in cabins or inside buildings. MV forms rings: if a section fails, another path is opened.", "discreet and more reliable", "costly to dig up and repair", art2)
    zone(40 + 2 * 465, SLATE, "Industry and trains",
         "Factories and shopping centres connect at MV or HV, with their own station. The main railway network uses 25 kV through the overhead line.", "power tailored to the customer", "works and connection cost more", art3)
    # house
    x = 40 + 3 * 465
    card(x, y, w, h, BT)
    text(x + 28, y + 38, "At home: from line to panel", 18.5, 800, BT)
    para(x + 28, y + 66, "One phase (230 V) or three phases (400 V) arrive. The contracted power limits the total current, and the residual-current device protects people.", w - 56, 14.5, 400, INK, 1.42)
    for i, (art, lab) in enumerate(((None, "service line"), (smart_meter, "meter"), (breaker_panel, "panel"), (bulb, "sockets"))):
        cx = x + 56 + i * 112
        if art is smart_meter:
            smart_meter(cx, y + 190, 1.0)
        elif art is breaker_panel:
            breaker_panel(cx, y + 190, 0.9)
        elif art is bulb:
            bulb(cx, y + 186, 17, True)
        else:
            a(f'<path d="M{cx-24} {y+160} q24 20 48 0 M{cx} {y+170} V{y+214}" fill="none" stroke="{DARK}" stroke-width="3.5"/>')
        text(cx, y + 250, lab, 14, 800, BT, "middle")
        if i < 3:
            arrow(cx + 38, y + 190, cx + 72, y + 190, BT, 2.5)
    analogy(x + 20, y + 280, w - 40, 124, "The service line is the pipe from the street to the building, the meter measures the flow, the breaker is the safety valve.")
    footer(7, "Simplified diagram: real solutions vary with the area, the power requested and the age of the grid.")
    end(path)
