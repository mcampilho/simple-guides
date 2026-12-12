"""Part 4: the Moon, its rotation and the face we never see."""
import math
from core import *
from illustrations import *
from ..local import *


def marked_moon(cx, cy, r, face_deg):
    """Moon with a red mark on the face pointing to face_deg (0 = right, 90 = down)."""
    moon(cx, cy, r, sun_deg=180, night=True)
    t = math.radians(face_deg)
    mx, my = cx + math.cos(t) * r * 0.62, cy + math.sin(t) * r * 0.62
    a(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="{r*0.3:.1f}" fill="#e11d48" stroke="#fff" stroke-width="2"/>')


def scene(x0, w, rotating):
    cx, cy, R, mr = x0 + w / 2, 430, 165, 30
    orbit(cx, cy, R, R, "#94a3b8", 2, "6 6", 0.8)
    earth(cx, cy, 46, sun_deg=180, axis=False, equator=False)
    for k, ang in enumerate((0, 90, 180, 270)):
        mx, my = cx + R * math.cos(math.radians(ang)), cy + R * math.sin(math.radians(ang))
        face = ang + 180 if rotating else 0
        marked_moon(mx, my, mr, face)
        sees = rotating or ang == 180
        col = "#86efac" if sees else "#fca5a5"
        # Earth's line of sight
        line(cx + 52 * math.cos(math.radians(ang)), cy + 52 * math.sin(math.radians(ang)),
             mx - (mr + 6) * math.cos(math.radians(ang)), my - (mr + 6) * math.sin(math.radians(ang)), col, 1.6, "3 5")
    # orbit arrow
    a0, a1 = math.radians(320), math.radians(250)
    Rr = R + 48
    x0_, y0_ = cx + Rr * math.cos(a0), cy + Rr * math.sin(a0)
    x1_, y1_ = cx + Rr * math.cos(a1), cy + Rr * math.sin(a1)
    a(f'<path d="M{x0_:.1f} {y0_:.1f} A{Rr} {Rr} 0 0 0 {x1_:.1f} {y1_:.1f}" fill="none" stroke="#fde68a" stroke-width="2.6" marker-end="url(#ah-fde68a)"/>')


def build(path):
    begin()
    header(4, "The Moon and the face we never see", "The Moon spins on its axis at exactly the same rate as it goes around the Earth", MOONC)
    space(40, 160, 1840, 520, seed=5)
    a(f'<line x1="960" y1="190" x2="960" y2="650" stroke="#334155" stroke-width="2"/>')
    label(80, 205, "IF THE MOON DIDN'T SPIN", "#fca5a5", 16, 800)
    para(80, 232, "The mark would always point the same way in space. From Earth we would see the whole Moon over the month.", 380, 13.5, 600, DIM, 1.4)
    label(1000, 205, "WHAT ACTUALLY HAPPENS", "#86efac", 16, 800)
    para(1000, 232, "One spin for every trip around the Earth: the mark always faces us.", 380, 13.5, 600, DIM, 1.4)
    scene(480, 480, False)
    scene(1400, 480, True)
    label(560, 660, "the mark faces the Earth in only one position", "#fca5a5", 13.5, 700, "middle")
    label(1480, 660, "the mark always faces the Earth", "#86efac", 13.5, 700, "middle")
    # Sun on the left (indication)
    label(80, 640, "← sunlight", "#fde68a", 14, 700)
    # numbers
    y = 700
    fw = 445
    facts = [("27.3 days", "one trip around the Earth and, at the same time, one spin on its axis", MOONC),
             ("384,400 km", "average distance: about 30 Earths would fit in between", INDIGO),
             ("3,474 km", "the Moon's diameter, just over a quarter of the Earth's (12,742 km)", TEAL),
             ("3.8 cm/year", "the Moon is slowly drifting away, measured by laser since 1969", ORANGE)]
    for k, (big, small, col) in enumerate(facts):
        fact(40 + k * (fw + 20), y, fw, 130, big, small, col, 30)
    y = 850
    info(40, y, 600, 170, MOONC, "How it got this way: tidal locking",
         "The Earth's gravity slightly stretched the young Moon, which spun faster then. That strain slowed it down over millions of years, until its rotation matched its orbit.", 14)
    info(660, y, 600, 170, VIOLET, "We see a bit more than half: 59%",
         "The orbit isn't a perfect circle and it is tilted. The Moon seems to rock slightly (libration) and, over time, lets us peek at part of the hidden face.", 14)
    info(1280, y, 600, 170, AMBER, "The hidden face isn't dark",
         "It gets as much sunlight as the other side: it is lit at New Moon, when we can't see it. It was first photographed in 1959 by the Luna 3 probe.", 14)
    footer(4, "Diagram not to scale. The red mark is imaginary and only tracks the same face of the Moon.")
    end(path)
