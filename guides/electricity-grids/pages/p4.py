"""Part 4: why high voltage."""
import math
from core import *
from illustrations import *
from ..local import *


def build(path):
    begin()
    header(4, "Why high voltage", "For the same power, more voltage means less current and far fewer losses", MAT)
    # --- main panel
    card(40, 160, 1180, 540, MAT)
    text(78, 202, "Carrying 10 MW in three ways", 20, 800, MAT)
    para(78, 226, "Current is power divided by voltage. The copper a cable needs grows with the current.", 1080, 14.5, 500, MUTED, 1.3)
    cols = [("400 V", BT, "25 000 A", 25000, "×1 000 000"), ("20 kV", MT, "500 A", 500, "×400"), ("400 kV", MAT, "25 A", 25, "×1")]
    cw = 360
    for i, (v, c, amp, cur, loss) in enumerate(cols):
        cx = 78 + 30 + i * 380 + cw / 2 - 20
        pill(cx, 276, v, c, "#fff", 18, 800, 18)
        text(cx, 336, amp, 38, 800, shade(c, .15), "middle", raw=True)
        text(cx, 362, "current", 14, 600, MUTED, "middle")
        r = 3.4 * math.sqrt(cur / 25)
        cy = 535
        a(f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="#d97706" stroke="#92400e" stroke-width="2"/>')
        a(f'<circle cx="{cx}" cy="{cy}" r="{max(r*0.55,1.5):.1f}" fill="#f59e0b" opacity="0.7"/>')
        if cur == 25:
            a(f'<path d="M{cx} {cy-10} V{cy-40}" stroke="{MUTED}" stroke-width="1.6"/>')
            text(cx, cy - 48, "a thin wire, almost invisible", 14, 600, MUTED, "middle")
        rect(cx - 150, 652, 300, 38, tint(c, .9), None, 0, 10)
        text(cx - 136, 677, "losses", 14, 600, INK)
        text(cx + 138, 677, loss, 18, 800, shade(c, .15), "end", raw=True)
    text(98, 400, "copper cross-section (area proportional to current)", 13.5, 700, MUTED)
    # --- formulas
    card(1240, 160, 640, 215, MAT)
    text(1268, 200, "Two formulas are enough", 18.5, 800, MAT)
    text(1268, 262, "P = U × I", 46, 800, INK, raw=True)
    text(1540, 252, "power = voltage × current", 15, 600, MUTED)
    text(1268, 320, "Losses = R × I²", 36, 800, RED)
    text(1630, 312, "R is the wire's resistance", 15, 600, MUTED)
    para(1268, 350, "Dividing the current by 1000 divides the losses by a million.", 580, 14.5, 700, INK, 1.4)
    analogy(1240, 390, 640, 150,
            "For the same power you can have a thin pipe with high pressure and little flow, or a huge pipe with low pressure and big flow. Friction in the pipe grows quickly with flow, which is why transport uses high pressure.")
    card(1240, 552, 640, 148, MAT)
    text(1268, 590, "Simplified values", 18.5, 800, MAT)
    para(1268, 616, "On the three-phase grid, P = √3 × U × I; the conclusions are the same. The 20 kV and 400 kV figures are examples.", 580, 14.5, 400, INK, 1.42)
    # --- bottom row
    y, h, w = 720, 310, 600
    x = 40
    info(x, y, w, h, TEAL, "Why not go even higher?",
         "The higher the voltage, the larger the insulators, towers and safety distances must be, and the costlier the transformers. In Portugal the maximum is 400 kV. China has 1100 kV lines.")
    pylon(x + 480, y + h - 14, 170)
    x = 660
    info(x, y, w, h, GEN, "How much is lost?",
         "Even with high voltage, on average 5 to 10 % of electricity is lost between the power station and the home, mostly as heat in the wires. Each large transformer loses under 1 %.")
    fact(x + 28, y + h - 120, 260, 100, "5 to 10 %", "average grid losses", GEN, 28)
    x = 1280
    card(x, y, w, h, WATER)
    text(x + 28, y + 38, "Orders of magnitude", 18.5, 800, WATER)
    for i, (k, v) in enumerate((("A home, at peak", "3 to 7 kW"), ("An onshore wind turbine", "3 to 6 MW"),
                                ("A nuclear reactor", "≈ 1 GW"), ("Portugal, at peak demand", "≈ 9 GW"))):
        yy = y + 84 + i * 52
        rect(x + 24, yy - 26, w - 48, 40, tint(WATER, .92 if i % 2 == 0 else .96), None, 0, 8)
        text(x + 40, yy, k, 15, 700, INK)
        text(x + w - 40, yy, v, 17, 800, shade(WATER, .2), "end")
    text(x + 28, y + h - 22, "1 kW = 1000 W; 1 MW = 1000 kW; 1 GW = 1000 MW", 13, 500, MUTED)
    footer(4, "Cable resistance and power held constant; copper proportional to current.")
    end(path)
