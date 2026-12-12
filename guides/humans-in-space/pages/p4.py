"""Part 4: coming back: re-entry, the hardest part of the trip."""
from core import *
from illustrations import *
from ..local import *

# (x, y, plasma length, parachute?) along the way down; capsule heat shield points along the path
STAGES = [(110, 232, 0), (400, 284, 60), (700, 350, 150), (950, 420, -1)]
CALLOUTS = [("1 · Deorbit burn", "A short engine burn slows the ship a little, and its orbit dips into the air.", (50, 306)),
            ("2 · Entry interface", "About 120 km up the air starts to matter. Speed: 28,000 km/h (40,000 km/h coming back from the Moon).", (345, 380)),
            ("3 · Plasma and blackout", "The air in front is squeezed to over 1,600 °C and glows. Radio is blocked for several minutes.", (520, 172)),
            ("4 · Parachutes", "About 10 km up, parachutes slow the capsule to a gentle splashdown or landing.", (825, 172))]


def build(path):
    begin()
    header(4, "Coming back: re-entry", "Leaving orbit is easy; surviving the way down is the hardest part of the trip", RED)
    space(40, 160, 1100, 620, seed=33)
    earth_horizon(40, 160, 1100, 620, 1320, 900, glow="#fb923c")
    a('<path d="M80,238 C 380,262 700,330 1000,430" fill="none" stroke="#fde68a" stroke-width="2.5" stroke-dasharray="8 7" opacity="0.7"/>')
    for k, (x, y, pl) in enumerate(STAGES):
        if k < 3:
            plasma(x, y, 0.8, rot=-72, trail=pl) if pl else None
            capsule(x, y, 0.8, rot=-72)
        else:
            parachute(x, y - 74, 1.0)
            capsule(x, y, 0.7, rot=8)
    for k, (title, body, (bx, by)) in enumerate(CALLOUTS):
        rect(bx, by, 280, 118, "#0f1d44", "#334155", 1.5, 12)
        text(bx + 16, by + 28, title, 16, 800, "#fde68a")
        para(bx + 16, by + 52, body, 250, 13, 400, LIGHT, 1.38)
    label(70, 756, "Earth and its atmosphere (not to scale)", "#bfdbfe", 13, 700)
    # ---- why it is hard
    x0, w = 1160, 720
    card(x0, 160, w, 620, RED)
    text(x0 + 28, 198, "Why coming back is so hard", 18.5, 800, RED)
    y = 226
    for n, title, body in [(1, "All the speed turns into heat",
                            "Only the air can slow a ship from 28,000 km/h. The heat comes from air squeezed in front of it, not from friction."),
                           (2, "A very narrow door",
                            "The entry angle must fit a corridor only a couple of degrees wide. Too steep: crushing g-forces and too much heat. Too shallow: the ship skips off the air like a stone on water."),
                           (3, "Nobody can help",
                            "The shield cannot be repaired in flight, and for minutes the glowing plasma blocks the radio."),
                           (4, "One chance only",
                            "Once the engine burn is done there is no way back up. Columbia was lost in 2003 because of damage to its heat shield.")]:
        y = step(n, x0 + 28, y, w - 56, title, body, RED, 17) + 6
    # ---- bottom row
    cw = (1840 - 3 * 16) / 4
    cards = [("Ablative shield", ORANGE, "It burns away on purpose, carrying the heat off with it. Used by Apollo, Soyuz, Orion and Dragon. Each shield flies once, or a few times."),
             ("Reusable tiles", AMBER, "The Space Shuttle was covered with about 24,000 silica tiles and carbon panels on the nose and wing edges. They were inspected after every flight."),
             ("Forces on the crew", TEAL, "Shuttle: about 1.5 g. Soyuz: about 4 g. Apollo, back from the Moon: up to 7 g. A backup Soyuz entry can reach 8 or 9 g."),
             ("Landing", BLUE, "Capsules use parachutes and land at sea (Apollo, Dragon, Orion) or on land (Soyuz, with rockets firing 1 m above the ground). The Shuttle glided to a runway, with no engines.")]
    for k, (title, col, body) in enumerate(cards):
        info(40 + k * (cw + 16), 800, cw, 220, col, title, body, 16)
    footer(4, "Temperatures and forces are typical values and depend on the spacecraft and on the trajectory.")
    end(path)
