"""Part 9: when it went wrong: fatal accidents and narrow escapes."""
from core import *
from illustrations import *
from ..local import *

ACCIDENTS = [
    ("27 Jan 1967", "Apollo 1", 3, "Gus Grissom, Ed White, Roger Chaffee",
     "A fire started in the pure-oxygen cabin during a launch rehearsal on the pad. The hatch opened inwards and could not be forced open in time.",
     "A hatch that opens quickly outwards, fireproof materials, and a mix of oxygen and nitrogen on the pad."),
    ("24 Apr 1967", "Soyuz 1", 1, "Vladimir Komarov",
     "The craft had many faults from the start. After re-entry the main parachute did not open and the spare one tangled.",
     "The first death in flight. Soyuz was redesigned, and flew again with crews 18 months later."),
    ("30 Jun 1971", "Soyuz 11", 3, "Georgy Dobrovolsky, Vladislav Volkov, Viktor Patsayev",
     "After 23 days on Salyut 1 a valve opened as the capsule separated and the cabin lost its air. The only people to have died in space itself.",
     "Crews wore pressure suits again, so Soyuz carried only two people for years."),
    ("28 Jan 1986", "Challenger", 7, "Dick Scobee, Michael Smith, Ellison Onizuka, Judith Resnik, Ronald McNair, Gregory Jarvis, Christa McAuliffe",
     "On a very cold morning a rubber seal in a solid booster failed. The vehicle broke apart 73 seconds after liftoff.",
     "The boosters were redesigned, and flights stopped for almost three years."),
    ("1 Feb 2003", "Columbia", 7, "Rick Husband, William McCool, Michael Anderson, Kalpana Chawla, David Brown, Laurel Clark, Ilan Ramon",
     "A piece of foam hit the left wing at launch and damaged it. On re-entry hot gas got inside and the orbiter broke up over Texas.",
     "The heat shield is now inspected in orbit, and the Shuttle was retired in 2011."),
]

ESCAPES = [("Apollo 13 · 1970", "An oxygen tank exploded on the way to the Moon, and the crew returned safely."),
           ("Soyuz T-10-1 · 1983", "The escape tower pulled the capsule away seconds before the rocket exploded on the pad."),
           ("Soyuz MS-10 · 2018", "The rocket failed soon after liftoff; the capsule separated and landed safely."),
           ("Shenzhou-20 · 2025", "Debris damaged the capsule; the crew came home in another one.")]


def build(path):
    begin()
    header(9, "When it went wrong", "Spaceflight is still dangerous: five accidents that cost 21 lives, and what each one taught", DANGER)
    cw = (1840 - 4 * 14) / 5
    for k, (date, name, n, crew, what, lesson) in enumerate(ACCIDENTS):
        x = 40 + k * (cw + 14)
        card(x, 160, cw, 480, RED if n > 1 else SLATE)
        text(x + 26, 198, date, 14, 700, MUTED)
        text(x + 26, 238, name, 28, 800, INK)
        pill(x + cw - 62, 228, f"{n} lost" if n > 1 else "1 lost", RED, "#fff", 13, 800, cw=88)
        yy = para(x + 26, 272, crew, cw - 48, 13.5, 700, SLATE, 1.35)
        yy = para(x + 26, yy + 14, what, cw - 48, 16, 400, INK, 1.42)
        rect(x + 14, 498, cw - 28, 128, tint(GREEN, .9), None, 0, 12)
        text(x + 28, 522, "WHAT CHANGED", 11.5, 800, GREEN, extra='letter-spacing="1.5"')
        para(x + 28, 546, lesson, cw - 56, 14, 600, INK, 1.36)
    # ---- narrow escapes
    card(40, 660, 800, 360, ORANGE)
    text(68, 698, "Narrow escapes", 18.5, 800, ORANGE)
    y = 714
    for t, b in ESCAPES:
        rect(68, y, 744, 68, tint(ORANGE, .93), None, 0, 12)
        text(84, y + 28, t, 15.5, 800, shade(ORANGE, .15))
        para(84, y + 52, b, 712, 14, 400, INK, 1.35)
        y += 76
    # ---- numbers
    card(860, 660, 440, 360, RED)
    text(888, 698, "In numbers", 18.5, 800, RED)
    fact(888, 718, 384, 140, "18", "people have died aboard spacecraft, in four accidents", RED, 34)
    fact(888, 872, 384, 132, "3", "more died in the Apollo 1 fire, on the ground", SLATE, 34)
    # ---- lessons
    card(1320, 660, 560, 360, GREEN)
    text(1348, 698, "What we have learned", 18.5, 800, GREEN)
    bullets(1348, 740, ["Every crew vehicle needs a way to abort and escape.",
                        "Check the heat shield and fix what is found, even in orbit.",
                        "Wear pressure suits for launch and return.",
                        "Listen to the engineers: both Shuttle accidents had warning signs that were not acted on."],
            500, 15.5, INK, GREEN, 1.4, 16)
    footer(9, "In memory of everyone lost. Only accidents that killed crew members are counted; test flights and ground accidents with other victims are not.")
    end(path)
