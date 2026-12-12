"""Part 8: grid balance, numbers and sources."""
import math
from core import *
from illustrations import *
from ..local import *


def balance(cx, cy):
    """Balance: generation on one side, demand on the other, frequency in the centre."""
    a(f'<path d="M{cx-34} {cy+130} L{cx} {cy} L{cx+34} {cy+130} Z" fill="#cbd5e1" stroke="#64748b" stroke-width="2.4" stroke-linejoin="round"/>')
    a(f'<rect x="{cx-200}" y="{cy-5}" width="400" height="10" rx="5" fill="#475569"/>')
    for sx in (-1, 1):
        px = cx + sx * 170
        a(f'<path d="M{px} {cy} L{px-44} {cy+64} M{px} {cy} L{px+44} {cy+64}" stroke="#64748b" stroke-width="2"/>')
        a(f'<path d="M{px-52} {cy+64} H{px+52} q-8 22 -26 22 h-0 q-18 0 -26 -22" fill="#94a3b8" stroke="#475569" stroke-width="2" transform="translate(0 0)"/>')
    wind_turbine(cx - 170, cy + 64, 72, 25)
    dwelling(cx + 170, cy + 64, 64, 46, "#b45309")
    a(f'<circle cx="{cx}" cy="{cy-58}" r="36" fill="#fff" stroke="{TEAL}" stroke-width="4"/>')
    text(cx, cy - 56, "50", 24, 800, TEAL, "middle", raw=True)
    text(cx, cy - 36, "Hz", 14, 800, TEAL, "middle", raw=True)
    text(cx - 170, cy + 118, "generation", 15, 800, GEN, "middle")
    text(cx + 170, cy + 118, "demand", 15, 800, BT, "middle")


def demand_graph(x, y, w, h):
    """Illustrative curve of demand over a day, with solar generation."""
    def g(t, m, s):
        return math.exp(-((t - m) ** 2) / (2 * s * s))
    def dem(t):
        return 0.38 + 0.25 * g(t, 9, 2.2) + 0.40 * g(t, 20.5, 2.4)
    def sol(t):
        return 0.62 * g(t, 13, 2.6)
    a(f'<path d="M{x} {y+h} V{y} M{x} {y+h} H{x+w}" stroke="#94a3b8" stroke-width="2" fill="none"/>')
    pts = [(x + t / 24 * w, y + h - dem(t) * h * 1.15) for t in [i * 0.25 for i in range(97)]]
    area = [(px, y + h - sol(t) * h * 1.15) for (px, _), t in zip(pts, [i * 0.25 for i in range(97)])]
    a(f'<polygon points="{x},{y+h} {" ".join(f"{px:.1f},{py:.1f}" for px, py in area)} {x+w},{y+h}" fill="{AMBER}" opacity="0.35"/>')
    a(f'<polyline points="{" ".join(f"{px:.1f},{py:.1f}" for px, py in pts)}" fill="none" stroke="{BT}" stroke-width="4" stroke-linejoin="round"/>')
    for hh in (0, 6, 12, 18, 24):
        text(x + hh / 24 * w, y + h + 20, f"{hh} h", 12.5, 600, MUTED, "middle", raw=True)
    text(x + 4, y - 10, "demand over a day (illustrative)", 13, 700, MUTED)
    pill(x + w * 0.55, y + h * 0.78, "sun", AMBER, "#fff", 12.5, 800, 10)
    pill(x + w * 0.66, y + 14, "evening peak", BT, "#fff", 12.5, 800, 10)


def build(path):
    begin()
    header(8, "Balance, numbers and sources", "The grid hardly stores any energy: what is generated must equal what is consumed", TEAL)
    # --- balance
    card(40, 160, 1000, 470, TEAL)
    text(68, 198, "Generation = demand, every second", 20, 800, TEAL)
    balance(310, 300)
    demand_graph(600, 250, 400, 150)
    sx = 68
    states = [("Demand > generation", "Frequency falls. More generation is switched on or loads are cut.", RED),
              ("Balance", "Frequency at 50 Hz, with a margin of about 0.2 Hz.", GREEN),
              ("Generation > demand", "Frequency rises. Generation is reduced or energy is stored.", BLUE)]
    for i, (t, b, c) in enumerate(states):
        x = sx + i * 316
        rect(x, 482, 300, 128, tint(c, .9), None, 0, 14)
        text(x + 18, 514, t, 16.5, 800, shade(c, .2))
        para(x + 18, 540, b, 266, 14.5, 400, INK, 1.4)
    # --- how it is kept
    card(1060, 160, 820, 470, GEN)
    text(1088, 198, "How the balance is kept", 20, 800, GEN)
    rows = [("Dispatchable stations", "Hydro and gas adjust output within minutes.", BLUE),
            ("Pumped hydro", "With surplus energy, water is pumped uphill; with a shortfall, it generates.", TEAL),
            ("Batteries", "They keep the sun's energy for the night and are increasingly common.", GREEN),
            ("Interconnections", "Portugal trades energy with Spain and, through it, the rest of Europe.", INDIGO),
            ("Flexible demand", "Smart meters and time-of-use tariffs shift consumption to the sunny hours.", ORANGE)]
    for i, (t, b, c) in enumerate(rows):
        yy = 238 + i * 76
        a(f'<circle cx="1112" cy="{yy+10}" r="18" fill="{c}"/>')
        text(1112, yy + 17, str(i + 1), 18, 800, "#fff", "middle")
        text(1148, yy + 6, t, 16.5, 800, shade(c, .15))
        para(1148, yy + 30, b, 700, 14.5, 400, INK, 1.35)
    # --- when it fails
    y, h = 650, 380
    card(40, y, 600, h, RED)
    text(68, y + 38, "When it fails: the blackout", 18.5, 800, RED)
    para(68, y + 66, "If the gap between generation and demand is large and sudden, the frequency leaves its band and protections trip stations and lines one after another.", 520, 14.5, 400, INK, 1.42)
    para(68, y + 148, "In the Iberian blackout of 28 April 2025, almost the whole Peninsula was without electricity for hours.", 520, 14.5, 700, INK, 1.42)
    rect(68, y + 228, 544, 128, tint(RED, .93), None, 0, 12)
    text(84, y + 256, "How power is restored", 15.5, 800, shade(RED, .2))
    para(84, y + 280, "Black start: a station, often hydro, starts without the grid and energises a line. The grid returns in islands that are joined up step by step.", 512, 14, 400, INK, 1.4)
    # --- numbers
    x = 660
    card(x, y, 600, h, TEAL)
    text(x + 28, y + 38, "Numbers to remember", 18.5, 800, TEAL)
    nums = [("Frequency", "50 Hz", ACC), ("At home", "230 V · 400 V", BT), ("Distribution", "60 · 30 · 15 · 10 kV", MT),
            ("Transmission", "400 · 220 · 150 kV", MAT), ("Generator", "15 to 25 kV", GEN)]
    for i, (k, v, c) in enumerate(nums):
        yy = y + 84 + i * 46
        rect(x + 24, yy - 26, 552, 38, tint(c, .92), None, 0, 8)
        text(x + 40, yy, k, 15, 700, INK)
        text(x + 560, yy, v, 17, 800, shade(c, .15), "end")
    para(x + 28, y + 330, "kW measures power; kWh measures energy (1 kW for 1 hour), which is what appears on the bill.", 544, 14, 600, INK, 1.4)
    # --- sources
    x = 1280
    card(x, y, 600, h, SLATE)
    text(x + 28, y + 38, "Sources and further reading", 18.5, 800, SLATE)
    srcs = [("REN", "ren.pt", "transmission grid and generation data"),
            ("E-Redes", "e-redes.pt", "distribution grid and connections"),
            ("ERSE", "erse.pt", "energy regulator in Portugal"),
            ("ENTSO-E", "entsoe.eu", "European grid operators"),
            ("IEA", "iea.org", "world energy statistics")]
    for i, (k, u, d) in enumerate(srcs):
        yy = y + 80 + i * 56
        pill(x + 70, yy - 4, k, SLATE, "#fff", 13, 800, 12, 100)
        text(x + 134, yy - 2, u, 15, 800, INK, raw=True)
        text(x + 134, yy + 18, d, 13.5, 500, MUTED)
    footer(8, "Reference values for mainland Portugal; always check the official sources, which are updated.")
    end(path)
