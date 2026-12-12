"""Part 2: revolution (the year)."""
import math
from core import *
from illustrations import *
from ..local import *


def build(path):
    begin()
    header(2, "Revolution: the year", "The Earth goes once around the Sun every 365 and a quarter days", EARTHC)
    space(40, 160, 1120, 660, seed=7)
    label(70, 200, "SEEN FROM ABOVE THE NORTH POLE · DISTANCES NOT TO SCALE", DIM, 14, 800)
    cx, cy, rx, ry = 600, 470, 410, 210
    sx = cx - 60          # Sun slightly off-centre (exaggerated)
    orbit(cx, cy, rx, ry, "#94a3b8", 2.2, "8 7", 0.85)
    sun(sx, cy, 62)
    label(sx, cy + 98, "Sun", "#fde68a", 16, 800, "middle")
    # direction of revolution (anticlockwise seen from above)
    for ang in (125, 305):
        t0, t1 = math.radians(ang), math.radians(ang - 22)
        x0, y0 = cx + (rx + 26) * math.cos(t0), cy + (ry + 26) * math.sin(t0)
        x1, y1 = cx + (rx + 26) * math.cos(t1), cy + (ry + 26) * math.sin(t1)
        a(f'<path d="M{x0:.1f} {y0:.1f} A{rx+26} {ry+26} 0 0 0 {x1:.1f} {y1:.1f}" fill="none" stroke="#fde68a" stroke-width="3" marker-end="url(#ah-fde68a)"/>')
    # Earth positions
    pts = [(180, "early January", "perihelion: 147.1 million km"),
           (0, "early July", "aphelion: 152.1 million km"),
           (90, "April", ""), (270, "October", "")]
    for ang, t, sub in pts:
        ex, ey = cx + rx * math.cos(math.radians(ang)), cy + ry * math.sin(math.radians(ang))
        sdeg = math.degrees(math.atan2(cy - ey, sx - ex))
        earth(ex, ey, 30, sun_deg=sdeg, axis=False, equator=False)
        if ang == 180:
            label(ex + 4, ey - 66, t, LIGHT, 16, 800, "middle"); label(ex + 4, ey - 46, sub, "#fde68a", 13.5, 700, "middle")
        elif ang == 0:
            label(ex - 4, ey - 66, t, LIGHT, 16, 800, "middle"); label(ex - 4, ey - 46, sub, "#fde68a", 13.5, 700, "middle")
        elif ang == 90:
            label(ex, ey + 56, t, DIM, 15, 700, "middle")
        else:
            label(ex, ey - 46, t, DIM, 15, 700, "middle")
    # distance lines
    line(sx - 70, cy, cx - rx + 34, cy, "#fde68a", 1.6, "4 5")
    line(sx + 70, cy, cx + rx - 34, cy, "#fde68a", 1.6, "4 5")
    para(70, 772, "In reality the orbit is almost a circle: the distance to the Sun varies by only 3%. The difference is exaggerated here so it can be seen.", 1040, 14.5, 600, LIGHT, 1.4)
    # numbers
    fx = 1180
    fact(fx, 160, 340, 140, "365.2422 days", "one year: a full circuit measured by the seasons", EARTHC, 30)
    fact(fx + 360, 160, 340, 140, "≈ 107,000 km/h", "average orbital speed: about 30 km per second", ORANGE, 30)
    fact(fx, 320, 340, 140, "149.6 million km", "average distance to the Sun: 1 astronomical unit (AU)", AMBER, 30)
    fact(fx + 360, 320, 340, 140, "8 min 20 s", "the time sunlight takes to reach us", INDIGO, 30)
    card(fx, 480, 700, 340, TEAL)
    text(fx + 28, 518, "Why are there leap years?", 18.5, 800, TEAL)
    yy = para(fx + 28, 546, "The year isn't a whole number of days: almost 6 hours are left over. Every 4 years they add up to an extra day, 29 February.", 644, 14.5, 400, INK, 1.42)
    yy = para(fx + 28, yy + 8, "But 6 hours is slightly too much (the real figure is 5 h 49 min). So century years are only leap years if they divide by 400: 2000 was, 2100 won't be.", 644, 14.5, 400, INK, 1.42)
    # strip of years
    yrs = [(2024, True), (2025, False), (2026, False), (2027, False), (2028, True), (2100, False)]
    for k, (yr, leap) in enumerate(yrs):
        xx = fx + 28 + k * 108
        rect(xx, 744, 98, 46, TEAL if leap else tint(TEAL, .86), None, 0, 8)
        text(xx + 49, 774, str(yr), 16, 800, "#fff" if leap else shade(TEAL, .3), "middle", raw=True)
    # bottom cards
    y = 840
    info(40, y, 600, 180, BLUE, "Closest to the Sun in January",
         "Curiously, the Earth is closest to the Sun during the northern winter and furthest away in summer. The distance changes so little that it barely warms or cools the planet.")
    info(660, y, 600, 180, VIOLET, "The night sky changes through the year",
         "At night we look away from the Sun. As the Earth moves along its orbit, that side points at different stars through the year: Orion is a winter constellation and Scorpius a summer one.")
    info(1280, y, 600, 180, ORANGE, "Fast, but we don't feel it",
         "Every second the Earth travels about 30 km. One full lap is about 940 million km. The orbit is so large that over one day the path is almost a straight line.")
    footer(2, "Average values. The Earth is fastest at perihelion (30.3 km/s) and slowest at aphelion (29.3 km/s).")
    end(path)
