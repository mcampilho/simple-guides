"""Part 1: rotation (day and night)."""
import math
from core import *
from illustrations import *
from ..local import *


def top_view(cx, cy, r):
    """The Earth seen from above the North Pole, with the Sun on the left."""
    cid = "tvclip"
    a(f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>')
    a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#2563eb"/>')
    a(f'<g clip-path="url(#{cid})">')
    for ang, dist, rx, ry in ((200, 0.55, 0.35, 0.2), (320, 0.6, 0.3, 0.22), (80, 0.62, 0.32, 0.18)):
        x = cx + dist * r * math.cos(math.radians(ang)); y = cy + dist * r * math.sin(math.radians(ang))
        a(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx*r:.1f}" ry="{ry*r:.1f}" fill="#22a35a" transform="rotate({ang+90} {x:.1f} {y:.1f})"/>')
    a('</g>')
    for f in (0.33, 0.66):
        a(f'<circle cx="{cx}" cy="{cy}" r="{r*f:.1f}" fill="none" stroke="#bfdbfe" stroke-width="1.2" stroke-dasharray="5 5" opacity="0.6"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="{r*0.2:.1f}" fill="#f1f5f9"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#e11d48"/>')
    from illustrations.astronomy import _shade_half
    _shade_half(cx, cy, r, 180, "#020617", 0.62)


def build(path):
    begin()
    header(1, "Rotation: day and night", "The Earth spins on its axis, from west to east, once a day", EARTHC)
    # main scene
    space(40, 160, 1120, 520, seed=3)
    label(70, 200, "SEEN FROM ABOVE THE NORTH POLE", DIM, 14, 800)
    sun(180, 430, 80)
    label(180, 548, "Sun", "#fde68a", 16, 800, "middle")
    rays(280, 430, 500, 430, 6, 190, "#fde68a", 0.35, 2)
    cx, cy, r = 700, 430, 170
    top_view(cx, cy, r)
    # rotation arrow (anticlockwise seen from above)
    R = r + 34
    a0, a1 = math.radians(50), math.radians(-50)
    x0, y0 = cx + R * math.cos(a0), cy + R * math.sin(a0)
    x1, y1 = cx + R * math.cos(a1), cy + R * math.sin(a1)
    a(f'<path d="M{x0:.1f} {y0:.1f} A{R} {R} 0 0 0 {x1:.1f} {y1:.1f}" fill="none" stroke="#fde68a" stroke-width="3" marker-end="url(#ah-fde68a)"/>')
    label(x1 + 14, y1 - 10, "direction of rotation", "#fde68a", 13.5, 700, "start")
    # four positions during the day
    marks = [(180, "noon", "the Sun is at its highest"), (90, "sunset", "we move into the shadow"),
             (0, "midnight", "we face away from the Sun"), (270, "sunrise", "we come out of the shadow")]
    for ang, t, sub in marks:
        px, py = cx + r * math.cos(math.radians(ang)), cy + r * math.sin(math.radians(ang))
        a(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="9" fill="#fde68a" stroke="{SPACE}" stroke-width="3"/>')
        if ang == 180:
            continue
        lx = px + (62 if ang == 0 else 0)
        ly = py + (56 if ang == 90 else (-54 if ang == 270 else 0))
        anchor = "start" if ang == 0 else "middle"
        label(lx, ly - 8, t, LIGHT, 16, 800, anchor)
        label(lx, ly + 12, sub, DIM, 13, 600, anchor)
    label(cx - r - 14, cy + 132, "noon", LIGHT, 16, 800, "end")
    label(cx - r - 14, cy + 152, "the Sun is at its highest", DIM, 13, 600, "end")
    label(cx - 60, cy - 18, "DAY", "#fde68a", 20, 800, "middle")
    label(cx + 70, cy - 18, "NIGHT", DIM, 20, 800, "middle")
    para(70, 640, "Half of the Earth is always lit. Rotation carries us from the day side to the night side and back again.", 520, 14.5, 600, LIGHT, 1.4)
    # numbers
    fx = 1180
    fact(fx, 160, 340, 160, "24 h", "solar day: from one noon to the next", EARTHC)
    fact(fx + 360, 160, 340, 160, "23 h 56 min", "sidereal day: one full turn relative to the stars", INDIGO)
    fact(fx, 340, 340, 160, "≈ 1,670 km/h", "speed of a point on the equator", ORANGE)
    fact(fx + 360, 340, 340, 160, "≈ 1,300 km/h", "speed in Lisbon, closer to the axis", TEAL)
    card(fx, 520, 700, 160, INDIGO)
    text(fx + 28, 558, "Why the 4-minute difference?", 18.5, 800, INDIGO)
    para(fx + 28, 586, "While it spins, the Earth also moves along its orbit by about 1 degree a day. To bring the Sun back to the same place in the sky, it has to turn that extra degree: about 4 minutes.", 640, 14.5, 400, INK, 1.42)
    # bottom cards
    y = 700
    info(40, y, 600, 320, AMBER, "The Sun isn't moving: we are",
         "Because the Earth turns from west to east, the Sun, the Moon and the stars appear to rise in the east and set in the west. At night the stars seem to wheel around the Pole Star, which sits almost on the axis.")
    # mini sky with star trails
    sx, sy = 340, 930
    for k, rr in enumerate((24, 44, 64)):
        a(f'<path d="M{sx+rr} {sy} A{rr} {rr} 0 0 0 {sx-rr*0.5:.1f} {sy-rr*0.87:.1f}" fill="none" stroke="{INDIGO}" stroke-width="2.4" opacity="{0.9-0.2*k}"/>')
    a(f'<circle cx="{sx}" cy="{sy}" r="5" fill="{AMBER}"/>')
    text(sx + 80, sy + 5, "Pole Star", 13.5, 700, MUTED)
    info(660, y, 600, 320, TEAL, "Time zones",
         "The Earth turns 360° in 24 hours: 15° an hour. That is why noon arrives earlier further east. The world is divided into zones of about an hour: mainland Portugal uses UTC+0 in winter and the Azores UTC−1.")
    for k in range(9):
        xx = 690 + k * 60
        rect(xx, 940, 54, 50, tint(TEAL, .85 - 0.07 * k), None, 0, 6)
        text(xx + 27, 972, f"{k-4:+d}" if k != 4 else "0", 15, 800, shade(TEAL, .3), "middle", raw=True)
    text(690, 1008, "zones in hours, relative to UTC", 12.5, 600, MUTED)
    info(1280, y, 600, 320, EARTHC, "Why don't we feel the Earth spinning?",
         "The speed is steady, with no braking or sharp turns, and the air turns with us. Proof came in 1851: Foucault's pendulum in Paris slowly changed direction over the day.")
    para(1308, 900, "Days are getting slightly longer: the tides raised by the Moon slow the rotation by about 1.7 milliseconds per century.", 544, 14.5, 700, INK, 1.42)
    footer(1, "Approximate speeds; Lisbon lies at a latitude of about 38.7°.")
    end(path)
