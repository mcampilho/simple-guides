"""Part 3: direct and alternating current."""
import math
from core import *
from illustrations import *
from ..local import *


def wave(x, y, w, amp, color, cycles=2, phase=0.0, sw=3.5):
    pts = [f"{x+i/160*w:.1f},{y-amp*math.sin(2*math.pi*(cycles*i/160+phase)):.1f}" for i in range(161)]
    a(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"/>')


def axes(x, y, w, h_up, h_down, label_t="time"):
    a(f'<path d="M{x} {y-h_up} V{y+h_down}" stroke="#94a3b8" stroke-width="2"/>')
    a(f'<path d="M{x} {y} H{x+w}" stroke="#94a3b8" stroke-width="2" marker-end="url(#ah-94a3b8)"/>')
    text(x + w, y + 22, label_t, 12.5, 600, MUTED, "end")


def conv_row(x, y, w, left, lcol, mid, midcol, right, rcol, art_l, art_r):
    """Source -> converter -> destination, with the kind of current on each link."""
    bx = [x + 10, x + w / 2 - 70, x + w - 130]
    for b in bx:
        rect(b, y, 120, 96, "#f8fafc", LINE, 2, 12)
    art_l(bx[0] + 60, y + 52)
    clabel(bx[1] + 60, y, 96, mid, 100, 17, midcol, 800)
    art_r(bx[2] + 60, y + 52)
    for xa, xb, c, lab in ((bx[0] + 120, bx[1], lcol, left), (bx[1] + 120, bx[2], rcol, right)):
        arrow(xa + 6, y + 48, xb - 6, y + 48, c, 3)
        text((xa + xb) / 2, y + 36, lab, 15, 800, c, "middle")


def build(path):
    begin()
    header(3, "Direct and alternating current", "Generators give alternating current; batteries and solar panels give direct current", ACC)
    # --- main panel: two waves
    card(40, 160, 1130, 370, ACC)
    # direct
    text(78, 202, "Direct (DC)", 20, 800, DCC)
    text(78, 226, "the voltage holds steady, always in the same direction", 14.5, 500, MUTED)
    axes(90, 400, 450, 150, 20)
    a(f'<path d="M90 300 H530" stroke="{DCC}" stroke-width="4"/>')
    text(540, 296, "12 V", 15, 800, DCC)
    battery(150, 262, 0.9, DCC)
    text(90, 440, "cells, batteries, solar panels, chargers", 13.5, 600, MUTED)
    # alternating
    text(620, 202, "Alternating (AC)", 20, 800, ACC)
    text(620, 226, "the voltage rises, falls and reverses, non-stop", 14.5, 500, MUTED)
    axes(630, 340, 470, 120, 100)
    wave(630, 340, 420, 92, ACC, 2)
    a(f'<path d="M630 248 H1090 M630 432 H1090" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="5 5"/>')
    text(1100, 253, "+325 V", 13, 800, ACC)
    text(1100, 437, "−325 V", 13, 800, ACC)
    a(f'<path d="M630 456 V466 H850 V456" fill="none" stroke="{INK}" stroke-width="2"/>')
    text(740, 487, "1 cycle = 20 ms", 14, 800, INK, "middle")
    text(1100, 487, "50 cycles per second = 50 Hz", 14, 800, ACC, "end")
    generator_symbol(1130, 202, 17, ACC)
    text(78, 518, "In the water analogy: direct is a river; alternating is water sloshing back and forth in a pipe.", 13.5, 600, shade(WATER, .2))
    # --- why alternating
    card(1190, 160, 690, 370, ACC)
    text(1218, 198, "Why is the grid alternating?", 18.5, 800, ACC)
    y = 224
    y = step(1, 1218, y, 640, "The generator already makes it", "A spinning rotor naturally gives a wave that rises and falls. Nothing is needed to convert it.", ACC)
    y = step(2, 1218, y, 640, "The transformer only works with varying current", "It raises and lowers voltage with no moving parts and over 99 % efficiency (page 6).", ACC)
    step(3, 1218, y, 640, "It is easier to interrupt", "The current passes through zero 100 times a second, which helps circuit breakers put out the electric arc.", ACC)
    # --- bottom row
    y0, h0, w0 = 550, 480, 600
    # three-phase
    x = 40
    card(x, y0, w0, h0, TEAL)
    text(x + 28, y0 + 38, "Three-phase: three shifted waves", 18.5, 800, TEAL)
    axes(x + 40, y0 + 180, 520, 85, 85)
    for k, c in enumerate((RED, AMBER, BLUE)):
        wave(x + 40, y0 + 180, 460, 70, c, 2, -k / 3, 3)
    para(x + 28, y0 + 316, "The grid uses three wires (phases) with waves shifted by a third of a turn. Power arrives without pulsing and motors start better.", w0 - 56, 14.5, 400, INK, 1.42)
    rect(x + 28, y0 + 392, w0 - 56, 62, tint(TEAL, .9), None, 0, 10)
    text(x + 44, y0 + 418, "At home: 1 phase = 230 V", 15, 800, shade(TEAL, .2))
    text(x + 44, y0 + 442, "Between two phases: 400 V (three-phase)", 15, 800, shade(TEAL, .2))
    # conversions
    x = 660
    card(x, y0, w0, h0, AMBER)
    text(x + 28, y0 + 38, "Going from one to the other", 18.5, 800, AMBER)

    def art_sun(cx, cy):
        solar_array(cx, cy + 18, 84, 32, rows=1, cols=2)

    def art_house(cx, cy):
        dwelling(cx, cy + 30, 66, 54, "#b45309")

    def art_socket(cx, cy):
        smartplug(cx, cy, INK, 0.9)

    def art_phone(cx, cy):
        phone(cx, cy, INK, 0.9)
    conv_row(x + 24, y0 + 72, w0 - 48, "DC", DCC, "Inverter", ACC, "AC", ACC, art_sun, art_house)
    conv_row(x + 24, y0 + 214, w0 - 48, "AC", ACC, "Rectifier", DCC, "DC", DCC, art_socket, art_phone)
    para(x + 28, y0 + 350, "A solar panel inverter turns DC into AC. A phone charger does the opposite: it rectifies the AC from the socket and lowers the voltage.", w0 - 56, 14.5, 400, INK, 1.42)
    # history and HVDC
    x = 1280
    card(x, y0, w0, h0, MAT)
    text(x + 28, y0 + 38, "The war of the currents", 18.5, 800, MAT)
    yy = y0 + 64
    for yr, t in (("1882", "Edison switches on the first direct-current grid, in New York."),
                  ("1888", "Tesla and Westinghouse back alternating current and transformers."),
                  ("1895", "Niagara chooses alternating: it won because it could raise the voltage.")):
        wy = pill(x + 70, yy + 12, yr, MAT, "#fff", 14, 800, 12)
        yy = para(x + 128, yy + 18, t, w0 - 156, 14.5, 400, INK, 1.4) + 14
    rect(x + 28, y0 + 270, w0 - 56, 150, tint(MAT, .92), None, 0, 12)
    text(x + 44, y0 + 300, "Direct current is back at high voltage (HVDC)", 15.5, 800, shade(MAT, .2))
    para(x + 44, y0 + 326, "In submarine cables and lines thousands of km long, direct current loses less. It also links grids with different frequencies. It needs costly converters at each end.", w0 - 88, 14, 400, INK, 1.4)
    footer(3, "The 230 V figure is the RMS value (the DC equivalent); the wave reaches about 325 V at its peak.")
    end(path)
