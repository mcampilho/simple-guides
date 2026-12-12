"""Part 6: substations and transformers."""
import math
from core import *
from illustrations import *
from ..local import *

STEPS = [
    ("Step-up substation", "15–25 kV → 400 kV", GEN, "Next to the power station: raises the voltage for transmission."),
    ("Interconnection substation", "400 kV ↔ 220 kV", MAT, "A node of the transmission grid; also links to Spain."),
    ("EHV/HV substation", "400 kV → 60 kV", AT, "Hand-over from the transmission grid to the distribution grid."),
    ("Distribution substation", "60 kV → 15 kV", MT, "Feeds a region through several MV lines."),
    ("Transformer station", "15 kV → 400/230 V", BT, "Last step: feeds a few dozen homes."),
]


def core_diagram(x0, y0):
    """Schematic transformer: iron core and two coils."""
    L, T_, Wd, Ht, th = x0 + 90, y0, 480, 270, 62
    a(f'<path fill-rule="evenodd" d="M{L} {T_} h{Wd} v{Ht} h-{Wd} z M{L+th} {T_+th} h{Wd-2*th} v{Ht-2*th} h-{Wd-2*th} z" fill="#94a3b8" stroke="#64748b" stroke-width="3"/>')
    # flow
    a(f'<path d="M{L+th/2} {T_+th/2} H{L+Wd-th/2} V{T_+Ht-th/2} H{L+th/2} Z" fill="none" stroke="#bfdbfe" stroke-width="4" stroke-dasharray="9 7" marker-end="url(#ah-2563eb)" opacity="0.95"/>')
    text(L + Wd / 2, T_ + Ht / 2 + 6, "magnetic flux", 14, 700, WATER, "middle")
    # coils: left (many turns) and right (few)
    for cxl, n, col in ((L + th / 2, 9, RED), (L + Wd - th / 2, 3, GREEN)):
        top = T_ + 40
        for k in range(n):
            yy = top + k * (190 / n)
            a(f'<rect x="{cxl-27:.1f}" y="{yy:.1f}" width="54" height="{190/n-3:.1f}" rx="5" fill="#f59e0b" stroke="{shade(col, .2)}" stroke-width="2.4"/>')
    # wires
    a(f'<path d="M{L+th/2-27} {T_+50} H{x0+30} M{L+th/2-27} {T_+220} H{x0+30}" stroke="{RED}" stroke-width="5" fill="none"/>')
    a(f'<path d="M{L+Wd-th/2+27} {T_+50} H{x0+Wd+150} M{L+Wd-th/2+27} {T_+220} H{x0+Wd+150}" stroke="{GREEN}" stroke-width="5" fill="none"/>')
    pill(x0 + 30, T_ - 14, "400 kV", MAT, "#fff", 15, 800, 14)
    pill(x0 + Wd + 150, T_ - 14, "60 kV", AT, "#fff", 15, 800, 14)
    text(L + th / 2, T_ + Ht + 28, "primary", 15, 800, RED, "middle")
    text(L + th / 2, T_ + Ht + 48, "many turns", 13.5, 600, MUTED, "middle")
    text(L + Wd - th / 2, T_ + Ht + 28, "secondary", 15, 800, GREEN, "middle")
    text(L + Wd - th / 2, T_ + Ht + 48, "few turns", 13.5, 600, MUTED, "middle")


def build(path):
    begin()
    header(6, "Substations and transformers", "At each step, a transformer trades voltage for current, or the reverse", MT)
    # --- the transformer
    card(40, 160, 700, 520, MT)
    text(68, 198, "The transformer", 20, 800, MT)
    core_diagram(60, 244)
    text(390, 606, "U₁ / U₂ = N₁ / N₂", 24, 800, INK, "middle", raw=True)
    para(68, 632, "Alternating current in the primary creates a varying flux in the iron, which induces voltage in the secondary. Fewer turns, less voltage.", 620, 14, 400, INK, 1.36)
    # --- the voltage's journey
    w, g = 212, 15
    for i, (name, volt, c, body) in enumerate(STEPS):
        x = 760 + i * (w + g)
        card(x, 160, w, 520, c)
        badge(x + 38, 206, i + 1, c, 17, 18)
        yy = para(x + 64, 202, name, w - 76, 16.5, 800, c, 1.2)
        pill(x + w / 2, 292, volt, c, "#fff", 13.5, 800, 10, w - 28)
        para(x + 18, 342, body, w - 36, 14, 400, INK, 1.4)
        by = 654
        rect(x + 12, 420, w - 24, 246, SKY, None, 0, 12)
        a(f'<rect x="{x+12}" y="640" width="{w-24}" height="26" fill="#cfe8c9"/>')
        a(f'<clipPath id="s{i}"><rect x="{x+12}" y="420" width="{w-24}" height="246" rx="12"/></clipPath><g clip-path="url(#s{i})">')
        if i == 0:
            generator_symbol(x + 54, 500, 22, GEN)
            a(f'<path d="M{x+76} 500 H{x+110} V600" fill="none" stroke="{GEN}" stroke-width="3"/>')
            transformer(x + 126, 640, 0.7, TEAL)
        elif i == 1:
            p = [pylon(x + 58, 640, 170), pylon(x + 152, 640, 170)]
            wires(p[0], p[1], MAT, 0.05, 2)
        elif i == 2:
            substation(x + w / 2, 640, 170, TEAL)
        elif i == 3:
            substation(x + w / 2, 640, 170, "#0f766e")
            pole(x + 190, 640, 90)
        else:
            transformer_cabin(x + 66, 640, 1.2, TEAL)
            transformer_pole(x + 152, 640, 130)
        a('</g>')
    # --- bottom row
    y, h = 700, 330
    card(40, y, 760, h, TEAL)
    text(68, y + 38, "What is inside a substation", 18.5, 800, TEAL)
    comps = [("Transformer", "changes the voltage"), ("Circuit breaker", "cuts the current, even in a short circuit"),
             ("Disconnector", "isolates a section with no current, for maintenance"), ("Surge arrester", "diverts lightning and voltage spikes to earth"),
             ("Busbars", "copper or aluminium bars where the lines connect"), ("Protection relays", "measure voltages and currents and order a trip")]
    for i, (k, v) in enumerate(comps):
        yy = y + 76 + i * 40
        a(f'<circle cx="{82}" cy="{yy-5}" r="5" fill="{TEAL}"/>')
        text(98, yy, k, 15.5, 800, INK)
        text(255, yy, v, 14.5, 400, INK)
    x = 820
    card(x, y, 520, h, MT)
    text(x + 28, y + 38, "Transformer stations", 18.5, 800, MT)
    transformer_cabin(x + 100, y + 190, 1.3, TEAL)
    transformer_pole(x + 280, y + 190, 120)
    text(x + 100, y + 212, "in a cabin", 14, 700, MUTED, "middle")
    text(x + 300, y + 212, "on a pole", 14, 700, MUTED, "middle")
    para(x + 28, y + 246, "Cities and industrial areas have cabins and stations in buildings or underground; in villages, the transformer goes up a pole.", 464, 14.5, 400, INK, 1.4)
    x = 1360
    analogy(x, y, 520, 160, "A transformer is a pressure-reducing valve with no moving parts: water enters at high pressure and low flow and leaves at lower pressure and higher flow.")
    info(x, y + 176, 520, 154, TEAL, "Almost lossless",
         "Large transformers are over 99 % efficient. Heat leaves through radiators and oil, and the hum is at 100 Hz.")
    footer(6, "Example voltages from the Portuguese grid; exact values vary from substation to substation.")
    end(path)
