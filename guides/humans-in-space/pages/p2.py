"""Part 2: getting off the Earth: speed, stages, g-forces and the risk of the launch."""
import math
from core import *
from illustrations import *
from ..local import *

P = [(150, 884), (210, 560), (380, 330), (1020, 300)]


def bez(t):
    u = 1 - t
    x = u**3 * P[0][0] + 3 * u * u * t * P[1][0] + 3 * u * t * t * P[2][0] + t**3 * P[3][0]
    y = u**3 * P[0][1] + 3 * u * u * t * P[1][1] + 3 * u * t * t * P[2][1] + t**3 * P[3][1]
    return x, y


def heading(t):
    """Rocket rotation (clockwise degrees, nose up = 0) along the curve."""
    x0, y0 = bez(max(0, t - 0.01))
    x1, y1 = bez(min(1, t + 0.01))
    return math.degrees(math.atan2(x1 - x0, -(y1 - y0)))


STAGES = [(0.0, "0 s · Liftoff", "The engines push harder than gravity pulls. The rocket climbs straight up to leave the thick air quickly.", (50, -10)),
          (0.14, "about 1 min · Max-Q", "The strongest push of the air against the rocket (about 12 km up, faster than sound).", (46, -76)),
          (0.40, "about 2.5 min · Staging", "The empty first stage drops away, about 70 km up, and the second stage keeps going.", (46, -20)),
          (0.92, "about 9 min · Orbit", "The engine stops at 7.8 km/s (28,000 km/h). Now the crew is falling around the Earth, always missing it.", (-290, 52))]


def build(path):
    begin()
    header(2, "Getting off the Earth", "Reaching orbit is mostly about speed, not height, and the whole trip takes about nine minutes", ORANGE)
    space(40, 160, 1060, 860, seed=21)
    earth_horizon(40, 160, 1060, 860, 1760, 950)
    # trajectory
    d = f"M{P[0][0]},{P[0][1]} C{P[1][0]},{P[1][1]} {P[2][0]},{P[2][1]} {P[3][0]},{P[3][1]}"
    a(f'<path d="{d}" fill="none" stroke="#fde68a" stroke-width="3" stroke-dasharray="9 7" marker-end="url(#ah-fde68a)"/>')
    a(f'<rect x="{P[0][0]-22}" y="{P[0][1]+6}" width="44" height="8" rx="3" fill="#475569"/>')
    for k, (t, title, body, (dx, dy)) in enumerate(STAGES):
        x, y = bez(t)
        if k < 3:
            rocket(x, y - (30 if k == 0 else 0), 0.42 if k < 2 else 0.34, rot=heading(max(t, 0.02)), fire=True, boosters=(k < 2))
        else:
            capsule(x, y, 0.55, rot=heading(t))
        node(x, y, "#fde68a", 6, "#fde68a") if k else None
        bx, by = x + dx, y + dy
        rect(bx, by, 330, 120, "#0f1d44", "#334155", 1.5, 12)
        text(bx + 16, by + 28, title, 16, 800, "#fde68a")
        para(bx + 16, by + 52, body, 298, 13.5, 400, LIGHT, 1.38)
    # ---- right column
    x0, w = 1120, 760
    fw = (w - 2 * 16) / 3
    facts = [("7.8 km/s", "orbital speed: 28,000 km/h, about 23 times the speed of sound", ORANGE),
             ("about 9 km/s", "total change of speed a rocket must produce, counting gravity and air drag", INDIGO),
             ("3 to 4 g", "what the crew feels at the peak of the climb: three to four times their weight", RED)]
    for k, (big, small, col) in enumerate(facts):
        fact(x0 + k * (fw + 16), 160, fw, 150, big, small, col, 28)
    info(x0, 330, w, 150, ORANGE, "Why it is so hard",
         "Space starts about 100 km up, but to stay there a spacecraft must also travel sideways at 7.8 km/s, or it falls back. Most of that speed has to be bought with fuel.", 17)
    info(x0, 500, w, 150, INDIGO, "A rocket is mostly fuel",
         "More than 85% of the liftoff mass is propellant. Stages are dropped as they empty, so the rest of the rocket does not have to carry dead weight.", 17)
    card(x0, 670, w, 350, RED)
    text(x0 + 28, 708, "Escape systems: what if the rocket fails?", 18.5, 800, RED)
    rows = [("Apollo, Soyuz", "A tower on top of the capsule pulls it away from a failing rocket. In 1983 it saved two Soyuz cosmonauts from a rocket that exploded on the pad.", USSR),
            ("Crew Dragon", "Abort engines are built into the capsule's sides and can push it away at any moment of the climb. They were tested in flight in 2020.", PRIVATE),
            ("Space Shuttle", "No escape was possible during the first two minutes, while the solid boosters burned. This is what was lost with Challenger.", SLATE)]
    y = 734
    for k, (who, body, col) in enumerate(rows):
        rect(x0 + 28, y, w - 56, 84, tint(col, .92), None, 0, 12)
        pill(x0 + 128, y + 42, who, col, "#fff", 14, 800, cw=180)
        para(x0 + 238, y + 30, body, w - 280, 14, 400, INK, 1.38)
        y += 94
    footer(2, "Times and altitudes are typical values; each rocket flies its own profile. 1 g is the weight we feel on the ground.")
    end(path)
