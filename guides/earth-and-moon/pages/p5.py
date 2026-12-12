"""Part 5: the phases of the Moon."""
import math
from core import *
from illustrations import *
from ..local import *

PHASES = ["New Moon", "Waxing Crescent", "First Quarter", "Waxing Gibbous",
          "Full Moon", "Waning Gibbous", "Last Quarter", "Waning Crescent"]
DAYS = ["day 0", "day 4", "day 7", "day 11", "day 15", "day 18", "day 22", "day 26"]


def build(path):
    begin()
    header(5, "The phases of the Moon", "Half of the Moon is always lit; what changes is how much of that half we see from Earth", INDIGO)
    space(40, 160, 1160, 860, seed=9)
    # Sun on the left
    rays(70, 600, 300, 600, 9, 600, "#fde68a", 0.25, 2)
    label(70, 200, "← SUNLIGHT", "#fde68a", 15, 800)
    label(1170, 200, "SEEN FROM ABOVE THE NORTH POLE", DIM, 14, 800, "end")
    cx, cy, R, R2 = 640, 600, 215, 320
    orbit(cx, cy, R, R, "#94a3b8", 2, "6 6", 0.8)
    earth(cx, cy, 52, sun_deg=180, axis=False, equator=False)
    # orbit arrow (anticlockwise seen from above)
    a0, a1 = math.radians(160), math.radians(115)
    Rr = R - 34
    a(f'<path d="M{cx+Rr*math.cos(a0):.1f} {cy+Rr*math.sin(a0):.1f} A{Rr} {Rr} 0 0 0 {cx+Rr*math.cos(a1):.1f} {cy+Rr*math.sin(a1):.1f}" fill="none" stroke="#fde68a" stroke-width="2.6" marker-end="url(#ah-fde68a)"/>')
    for k in range(8):
        ang = math.radians(180 - 45 * k)
        mx, my = cx + R * math.cos(ang), cy + R * math.sin(ang)
        moon(mx, my, 24, sun_deg=180, night=True)
        ix, iy = cx + R2 * math.cos(ang), cy + R2 * math.sin(ang)
        moon_phase(ix, iy, 40, k / 8)
        # label position
        c, s = math.cos(ang), math.sin(ang)
        if abs(s) > 0.9:                      # top / bottom
            ty = iy + (62 if s > 0 else -76)
            label(ix, ty, PHASES[k], LIGHT, 15, 800, "middle")
            label(ix, ty + 19, DAYS[k], DIM, 13, 600, "middle")
        elif abs(c) > 0.9:                    # left / right
            ty = iy + 64
            label(ix, ty, PHASES[k], LIGHT, 15, 800, "middle")
            label(ix, ty + 19, DAYS[k], DIM, 13, 600, "middle")
        else:
            ty = iy + (62 if s > 0 else -76)
            label(ix, ty, PHASES[k], LIGHT, 15, 800, "middle")
            label(ix, ty + 19, DAYS[k], DIM, 13, 600, "middle")
    para(70, 960, "Inner ring: the Moon seen from space. Outer ring: how we see it from Earth in the northern hemisphere.", 560, 13.5, 600, DIM, 1.4)
    # right column
    x, w = 1220, 660
    card(x, 160, w, 170, INDIGO)
    text(x + 28, 198, "Why the lunar month lasts 29.5 days", 18.5, 800, INDIGO)
    para(x + 28, 226, "The Moon goes around the Earth in 27.3 days. But meanwhile the Earth has moved along its orbit around the Sun, and the Moon needs about 2 more days to line up with the Sun again. From New Moon to New Moon takes 29.5 days.", w - 56, 14.5, 400, INK, 1.42)
    card(x, 350, w, 280, VIOLET)
    text(x + 28, 388, "The D-O-C rule", 18.5, 800, VIOLET)
    para(x + 28, 416, "In the northern hemisphere, a D shape means the Moon is waxing; O is full; a C shape means it is waning.", 330, 14.5, 400, INK, 1.42)
    for k, (p, t1, t2) in enumerate(((0.18, "looks like a D", "and is waxing"), (0.82, "looks like a C", "and is waning"))):
        mx = x + 440 + k * 124
        a(f'<rect x="{mx-56}" y="420" width="112" height="186" rx="12" fill="{SPACE}"/>')
        moon_phase(mx, 494, 34, p)
        text(mx, 556, t1, 12, 700, LIGHT, "middle")
        text(mx, 574, t2, 12, 700, "#c4b5fd", "middle")
    para(x + 28, 520, "In the southern hemisphere it's the other way round, and near the equator the crescent Moon looks like a smile.", 330, 14.5, 400, INK, 1.42)
    card(x, 650, w, 370, TEAL)
    text(x + 28, 688, "When we can see it", 18.5, 800, TEAL)
    rows = [("New Moon", "rises and sets with the Sun: not visible"),
            ("First Quarter", "visible in the afternoon and early evening"),
            ("Full Moon", "rises at sunset and stays all night"),
            ("Last Quarter", "rises around midnight, seen in the morning")]
    yy = 712
    for k, (n, t) in enumerate(rows):
        rect(x + 28, yy, w - 56, 52, tint(TEAL, .9) if k % 2 == 0 else "#fff", None, 0, 8)
        moon_phase(x + 56, yy + 26, 17, (0, 0.25, 0.5, 0.75)[k])
        text(x + 86, yy + 32, n, 15, 800, shade(TEAL, .2))
        text(x + 276, yy + 32, t, 14.5, 400, INK)
        yy += 56
    para(x + 28, yy + 22, "On average the Moon rises about 50 minutes later each day.", w - 56, 14.5, 700, INK, 1.42)
    footer(5, "Days counted from New Moon, rounded. The full cycle (synodic month) lasts 29.53 days on average.")
    end(path)
