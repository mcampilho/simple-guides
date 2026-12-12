"""Part 3: axial tilt and the seasons."""
import math
from core import *
from illustrations import *
from ..local import *

TILT = 23.44


def sun_patch(x, y, w, h, ang, color, title, sub):
    """Rays reaching the ground at an angle: the more slanted, the more spread out."""
    rect(x, y, w, h, tint(color, .9), None, 0, 14)
    text(x + 20, y + 34, title, 17, 800, shade(color, .2))
    text(x + 20, y + 56, sub, 13.5, 600, MUTED)
    gy = y + h - 40
    a(f'<rect x="{x+16}" y="{gy}" width="{w-32}" height="22" rx="4" fill="#a3e635" opacity="0.55"/>')
    t = math.radians(ang)
    beam = 64                       # beam width, always the same
    foot = beam / math.sin(t)       # the same light spreads over more ground
    cx = x + w / 2
    L = 95
    dx, dy = -math.cos(t) * L, -math.sin(t) * L
    x0, x1 = cx - foot / 2, cx + foot / 2
    a(f'<polygon points="{x0:.1f},{gy} {x1:.1f},{gy} {x1+dx:.1f},{gy+dy:.1f} {x0+dx:.1f},{gy+dy:.1f}" fill="#fde68a" opacity="0.75"/>')
    for k in range(4):
        f = (k + 0.5) / 4
        xs = x0 + f * foot
        a(f'<line x1="{xs+dx:.1f}" y1="{gy+dy:.1f}" x2="{xs:.1f}" y2="{gy}" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#ah-{AMBER.strip("#")})"/>')
    a(f'<rect x="{x0:.1f}" y="{gy}" width="{foot:.1f}" height="6" fill="{AMBER}"/>')
    text(x1 + 12, gy - 10, f"{ang}°", 22, 800, shade(color, .2), raw=True)


def build(path):
    begin()
    add_marker(AMBER)
    header(3, "Tilt and the seasons", "The Earth's axis is tilted by 23.44° and always points the same way in space", SUMMER)
    space(40, 160, 1840, 500, seed=11)
    label(70, 200, "THE ORBIT SEEN FROM THE SIDE, SLIGHTLY FROM ABOVE · NORTHERN HEMISPHERE", DIM, 14, 800)
    cx, cy, rx, ry = 960, 420, 640, 150
    orbit(cx, cy, rx, ry, "#94a3b8", 2.2, "8 7", 0.85)
    sun(cx, cy, 64)
    pos = [(180, "21 June", "June solstice", "summer in the north, winter in the south", SUMMER),
           (90, "22–23 September", "September equinox", "autumn in the north, spring in the south", AUTUMN),
           (0, "21 December", "December solstice", "winter in the north, summer in the south", WINTER),
           (270, "20 March", "March equinox", "spring in the north, autumn in the south", SPRING)]
    for ang, date, name, sub, col in pos:
        ex, ey = cx + rx * math.cos(math.radians(ang)), cy + ry * math.sin(math.radians(ang))
        sdeg = math.degrees(math.atan2(cy - ey, cx - ex))
        if ang in (90, 270):
            # at the equinoxes we see the Earth facing the Sun (March) or with its back to it (September)
            earth(ex, ey, 44, tilt=TILT, night=False)
            if ang == 90:
                a(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="44" fill="#020617" opacity="0.55"/>')
        else:
            earth(ex, ey, 44, sun_deg=sdeg, tilt=TILT, spin=False)
        if ang in (180, 0):
            lx = ex + (0 if ang == 180 else 0)
            label(lx, ey + 96, name, tint(col, .35), 17, 800, "middle")
            label(lx, ey + 118, date, LIGHT, 14, 700, "middle")
            label(lx, ey + 138, sub, DIM, 13, 600, "middle")
        elif ang == 90:
            label(ex + 70, ey + 42, name, tint(col, .35), 17, 800)
            label(ex + 70, ey + 64, date + " · " + sub, DIM, 13, 600)
        else:
            label(ex + 70, ey - 40, name, tint(col, .35), 17, 800)
            label(ex + 70, ey - 18, date + " · " + sub, DIM, 13, 600)
    # arrows: the axis always points to the Pole Star
    label(1610, 230, "the axis always points", "#fca5a5", 14, 700)
    label(1610, 250, "towards the Pole Star", "#fca5a5", 14, 700)
    para(70, 610, "In June the North Pole leans towards the Sun; in December it is the South Pole. At the equinoxes neither pole leans towards the Sun.", 760, 14.5, 600, LIGHT, 1.4)
    # bottom: the Sun in Lisbon
    y = 680
    card(40, y, 1000, 340, SUMMER)
    text(68, y + 38, "The noon Sun in Lisbon", 18.5, 800, SUMMER)
    para(68, y + 64, "The higher the Sun, the more concentrated its light and the longer it stays in the sky. That is what makes summer warm.", 940, 14.5, 400, INK, 1.4)
    sun_patch(68, y + 110, 300, 210, 75, SUMMER, "June", "day lasts 14 h 50 min")
    sun_patch(388, y + 110, 300, 210, 51, SPRING, "Equinoxes", "day lasts about 12 h")
    sun_patch(708, y + 110, 300, 210, 28, WINTER, "December", "day lasts 9 h 30 min")
    # cards on the right
    info(1060, y, 400, 340, RED, "It isn't the distance",
         "If the seasons came from the distance to the Sun, they would be the same in both hemispheres. They aren't: when it is summer in Lisbon, it is winter in Buenos Aires. And the Earth is actually closest to the Sun in January.")
    for k, (city, season, col) in enumerate((("Lisbon in July", "summer", SUMMER), ("Buenos Aires in July", "winter", WINTER))):
        yy = y + 250 + k * 40
        rect(1088, yy, 344, 32, tint(col, .88), None, 0, 8)
        text(1100, yy + 22, city, 14, 700, INK)
        text(1420, yy + 22, season, 14, 800, shade(col, .2), "end")
    card(1480, y, 400, 340, TEAL)
    text(1508, y + 38, "Lines set by the tilt", 18.5, 800, TEAL)
    yy = y + 76
    for big, t in (("23.44°", "Tropics of Cancer and Capricorn: only between them can the Sun be directly overhead."),
                   ("66.56°", "Polar circles: beyond them there are days when the Sun doesn't set, and others when it doesn't rise.")):
        text(1508, yy + 8, big, 26, 800, shade(TEAL, .15))
        yy = para(1508, yy + 34, t, 344, 14.5, 400, INK, 1.4) + 22
    footer(3, "Rounded values for Lisbon (38.7° N). The dates of solstices and equinoxes shift by a day from year to year.")
    end(path)
