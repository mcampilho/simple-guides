from core import *
from illustrations import *
from ..local import *

BROWN = "#92400e"


def ic_twisted(cx, cy, c):
    a(f'<circle cx="{cx}" cy="{cy}" r="38" fill="#fff" stroke="{c}" stroke-width="4"/>')
    cols = ["#f97316", "#22c55e", "#3b82f6", "#92400e"]
    for i, col in enumerate(cols):
        ang = math.pi / 4 + i * math.pi / 2
        px, py = cx + 17 * math.cos(ang), cy + 17 * math.sin(ang)
        a(f'<circle cx="{px-5:.1f}" cy="{py:.1f}" r="6.5" fill="{col}"/><circle cx="{px+5:.1f}" cy="{py:.1f}" r="6.5" fill="#fff" stroke="{col}" stroke-width="2.5"/>')


def ic_fiber(cx, cy, c):
    a(f'<circle cx="{cx}" cy="{cy}" r="38" fill="#1f2937"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="28" fill="#fde68a"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="18" fill="#e0f2fe" stroke="#7dd3fc" stroke-width="2"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#fde047" stroke="#facc15" stroke-width="5" stroke-opacity="0.5"/>')


def ic_coax(cx, cy, c):
    a(f'<circle cx="{cx}" cy="{cy}" r="38" fill="#1f2937"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="30" fill="#cbd5e1" stroke="#94a3b8" stroke-width="5" stroke-dasharray="3 3"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="22" fill="#fff"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#d97706"/>')


def ic_wifi(cx, cy, c):
    a(f'<circle cx="{cx}" cy="{cy}" r="38" fill="{c}" fill-opacity="0.12" stroke="{c}" stroke-width="2"/>')
    wifi(cx, cy + 14, c, 1.15)


def ic_tower(cx, cy, c):
    a(f'<circle cx="{cx}" cy="{cy}" r="38" fill="{c}" fill-opacity="0.12" stroke="{c}" stroke-width="2"/>')
    a(f'<path d="M{cx-14},{cy+26} L{cx},{cy-18} L{cx+14},{cy+26} M{cx-9},{cy+10} L{cx+9},{cy+10} M{cx-5},{cy-2} L{cx+5},{cy-2}" stroke="{c}" stroke-width="3" fill="none" stroke-linejoin="round"/>')
    a(f'<circle cx="{cx}" cy="{cy-20}" r="4" fill="{c}"/>')
    for r in (10, 17):
        a(f'<path d="M{cx-r},{cy-20-r*0.6} A{r},{r} 0 0 0 {cx-r},{cy-20+r*0.6}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" transform="translate({r*0.45},0)"/>')
        a(f'<path d="M{cx+r},{cy-20-r*0.6} A{r},{r} 0 0 1 {cx+r},{cy-20+r*0.6}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" transform="translate({-r*0.45},0)"/>')


def ic_globe(cx, cy, c):
    a(f'<circle cx="{cx}" cy="{cy}" r="38" fill="{c}" fill-opacity="0.12" stroke="{c}" stroke-width="3"/>')
    a(f'<ellipse cx="{cx}" cy="{cy}" rx="16" ry="38" fill="none" stroke="{c}" stroke-width="2"/>')
    a(f'<line x1="{cx-38}" y1="{cy}" x2="{cx+38}" y2="{cy}" stroke="{c}" stroke-width="2"/>')
    a(f'<path d="M{cx-34},{cy-16} Q{cx},{cy-8} {cx+34},{cy-16} M{cx-34},{cy+16} Q{cx},{cy+24} {cx+34},{cy+16}" fill="none" stroke="{c}" stroke-width="2"/>')
    for (px, py) in [(-20, -22), (14, 8), (24, -20)]:
        node(cx + px, cy + py, c, 4)


def bullet_train(x, ty, c, s=1.0):
    a(f'<g transform="translate({x},{ty}) scale({s})">')
    a(f'<path d="M0,-10 L0,-38 L120,-38 Q160,-36 172,-10 Z" fill="{c}" stroke="#0f172a" stroke-opacity="0.3"/>')
    a('<path d="M128,-34 Q150,-32 160,-20 L128,-20 Z" fill="#e0f2fe"/>')
    a('<rect x="8" y="-32" width="110" height="10" rx="3" fill="#e0f2fe"/>')
    a('<rect x="0" y="-18" width="166" height="4" fill="#fff" fill-opacity="0.6"/>')
    for cx in (18, 36, 130, 148):
        a(f'<circle cx="{cx}" cy="-6" r="5" fill="#1f2937"/>')
    a('</g>')
    for k in range(3):
        line(x - 10 - k * 4, ty - 32 + k * 8, x - 50 - k * 8, ty - 32 + k * 8, c, 2.5)


def an_cable(x, y, c):
    track([(x, y + 70), (x + 330, y + 70)], c, 0.8)
    wagon(x + 60, y + 70, c, "Packet", 70, 26, label_size=11)
    wagon(x + 150, y + 70, c, "Packet", 70, 26, label_size=11)
    text(x + 300, y + 46, "≤ 100 m", 13, 800, c, "end")


def an_fiber(x, y, c):
    track([(x, y + 70), (x + 330, y + 70)], c, 0.8)
    bullet_train(x + 110, y + 70, c, 0.95)
    for k in range(4):
        a(f'<rect x="{x+10+k*80}" y="{y+76}" width="34" height="4" rx="2" fill="#fde047"/>')


def an_coax(x, y, c):
    track([(x, y + 70), (x + 330, y + 70)], BROWN, 0.8)
    for i, hx in enumerate((x + 40, x + 150, x + 260)):
        house(hx, y + 40, BROWN)
        line(hx, y + 42, hx, y + 60, BROWN, 2, "3 3")
    wagon(x + 70, y + 70, c, "", 50, 22)
    wagon(x + 190, y + 70, c, "", 50, 22)


def an_wifi(x, y, c):
    a(f'<path d="M{x+10},{y+70} Q{x+165},{y+10} {x+320},{y+70}" fill="none" stroke="{c}" stroke-width="3" stroke-dasharray="7 6"/>')
    wagon(x + 140, y + 38, c, "talking", 70, 24, label_size=11)
    for i in range(2):
        wagon(x + 10 + i * 76, y + 86, GRAY, "waiting", 70, 24, label_size=10)
    rect(x + 300, y + 34, 10, 36, SWITCH, None, 0, 3)
    a(f'<circle cx="{x+305}" cy="{y+28}" r="7" fill="{LAN}"/>')


def an_mobile(x, y, c):
    a(f'<path d="M{x+10},{y+70} Q{x+90},{y+20} {x+165},{y+50}" fill="none" stroke="{c}" stroke-width="3" stroke-dasharray="7 6"/>')
    phone(x + 12, y + 80, c, 0.9)
    a(f'<path d="M{x+170},{y+70} L{x+180},{y+22} L{x+190},{y+70} M{x+174},{y+52} L{x+186},{y+52}" stroke="{c}" stroke-width="3" fill="none"/>')
    track([(x + 196, y + 70), (x + 330, y + 70)], ORANGE, 0.55)
    text(x + 90, y + 92, "radio", 12.5, 700, c, "middle")
    text(x + 262, y + 92, "fibre", 12.5, 700, ORANGE, "middle")


def an_backbone(x, y, c):
    for k in range(4):
        track([(x, y + 22 + k * 20), (x + 330, y + 22 + k * 20)], c, 0.45)
    bullet_train(x + 40, y + 42, c, 0.6)
    bullet_train(x + 190, y + 82, c, 0.6)


COLS = [(40, "Medium"), (420, "Railway analogy"), (790, "How it transmits"), (1110, "Typical speed"),
        (1340, "Range"), (1560, "Typical use")]


def build(path):
    begin()
    header(3, "The tracks", "Cables, radio waves and main lines: the media data travels along", ORANGE)
    rect(1290, 38, 590, 92, ORANGE_L, ORANGE, 2, 16)
    text(1314, 72, "Golden rule", 15, 800, ORANGE)
    para(1314, 98, "A train only goes as fast as the slowest section of its route.", 550, 18, 700, INK)
    for x, t in COLS:
        text(x + (24 if x == 40 else 0), 188, T(t).upper(), 13, 800, MUTED, extra='letter-spacing="1"', raw=True)
    rows = [
        ("Network cable", "Twisted pair · Cat5e/6/6a · RJ45", BLUE, ic_twisted, an_cable, "Regional line: reliable and steady",
         "Electrical pulses on 4 pairs of twisted copper wires (the twisting reduces interference).",
         ["Cat5e: 1 Gbit/s", "Cat6a: 10 Gbit/s"], ["Up to 100 m per section"],
         "Homes and offices: PCs, TVs, consoles, access points. Can carry power (PoE)."),
        ("Optical fibre", "Single-mode · multimode", ORANGE, ic_fiber, an_fiber, "High-speed rail powered by light",
         "Pulses of light in a very thin glass strand. Immune to electrical interference.",
         ["1 Gbit/s to hundreds", "of Gbit/s per fibre"], ["Multimode: hundreds of m", "Single-mode: tens of km"],
         "Provider link to the home (FTTH), data centres and backbones."),
        ("Coaxial cable", "Central conductor + shield", BROWN, ic_coax, an_coax, "An old line converted, shared by the neighbourhood",
         "High-frequency electrical signals in a central conductor protected by a metal shield.",
         ["Hundreds of Mbit/s", "to ~1 Gbit/s (DOCSIS)"], ["Hundreds of metres;", "more with amplifiers"],
         "Cable TV and Internet. The section's capacity is shared between neighbours."),
        ("Wi-Fi", "Radio · 2.4 / 5 / 6 GHz", PINK, ic_wifi, an_wifi, "Shared single line: one at a time",
         "Radio waves through the air. Walls, distance and other devices weaken the signal.",
         ["Tens to hundreds of", "Mbit/s; Wi-Fi 6/7 can", "exceed 1 Gbit/s"], ["Tens of metres", "indoors"],
         "Laptops, mobile phones, tablets and IoT. All devices on a channel share it."),
        ("Mobile network", "4G · 5G", WAN, ic_tower, an_mobile, "A radio branch line to the mast; then fibre",
         "Radio between the device and the mast; the mast connects to the provider by fibre.",
         ["4G: tens of Mbit/s", "5G: hundreds of Mbit/s", "or more"], ["Hundreds of metres to", "several km from the mast"],
         "Mobile phones, tablets and 4G/5G routers where there is no fibre."),
        ("Backbone", "The Internet's spine", ROUTER, ic_globe, an_backbone, "Main lines with many tracks",
         "Many high-capacity fibres; each fibre carries several beams of light (colours) in parallel.",
         ["Terabits per second", "in total"], ["Thousands of km,", "including undersea", "cables"],
         "Linking cities, providers and continents. Providers swap traffic at exchange points (IXPs)."),
    ]
    y0, rh, gap = 204, 132, 6.5
    for i, (name, sub, c, ic, an, an_t, how, speed, reach, use) in enumerate(rows):
        y = y0 + i * (rh + gap)
        card(40, y, 1840, rh, c, r=14)
        ic(100, y + rh / 2, c)
        text(160, y + 56, name, 22, 800, c)
        para(160, y + 80, sub, 230, 13.5, 600, MUTED)
        an(420, y + 4, c)
        text(420, y + 122, an_t, 13.5, 700, c)
        para(790, y + 44, how, 290, 14.5, 500, INK)
        for k, s_ in enumerate(speed):
            text(1110, y + 44 + k * 20, s_, 15, 700 if k == 0 or len(speed) < 3 else 600, INK)
        for k, s_ in enumerate(reach):
            text(1340, y + 44 + k * 20, s_, 15, 600, INK)
        para(1560, y + 44, use, 300, 14.5, 500, INK)
    footer(3, "Mbit/s = millions of bits per second  ·  Gbit/s = billions  ·  Tbit/s = trillions")
    end(path)
