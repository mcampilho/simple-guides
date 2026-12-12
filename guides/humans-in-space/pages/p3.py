"""Part 3: living in space: weightlessness, radiation, life support and isolation."""
from core import *
from illustrations import *
from ..local import *

BODY = [("Head and eyes", "Fluids shift towards the head: a puffy face and, on long stays, changes in vision.", 150, TEAL),
        ("Inner ear", "Without up or down, most people feel sick during the first days: space motion sickness.", 235, INDIGO),
        ("Heart", "It has less work to do and shrinks a little, so standing up after return can cause fainting.", 355, RED),
        ("Muscles", "Muscles waste away when they carry nothing, mainly in the back and legs.", 470, ORANGE),
        ("Bones", "Bones lose about 1% of their density every month, because they are not loaded.", 590, AMBER),
        ("Immune system", "It becomes weaker and some dormant viruses wake up, such as the one that causes shingles.", 705, PURPLE)]


def build(path):
    begin()
    header(3, "Living in space", "Weightlessness, radiation and the machinery that keeps people alive", TEAL)
    # ---- left: the body
    card(40, 160, 1010, 860, TEAL)
    text(68, 198, "What weightlessness does to the body", 18.5, 800, TEAL)
    space(70, 220, 240, 770, seed=8)
    astronaut(190, 560, 3.9, rot=0)
    for k, (name, body, y, col) in enumerate(BODY):
        yy = 232 + k * 126
        rect(330, yy, 696, 114, tint(col, .92), None, 0, 12)
        text(350, yy + 32, name, 18, 800, shade(col, .1))
        para(350, yy + 58, body, 656, 15, 400, INK, 1.4)
    # ---- right
    x0, w = 1070, 810
    card(x0, 160, w, 250, ORANGE)
    text(x0 + 28, 198, "Radiation", 18.5, 800, ORANGE)
    para(x0 + 28, 226, "On the ground the atmosphere and the magnetic field of the Earth shield us. In low orbit the shield still helps; beyond it, the dose grows and a solar storm can be dangerous.", 460, 15, 400, INK, 1.42)
    fact(x0 + 520, 180, 270, 100, "80 mSv", "on the ISS in six months", ORANGE, 26)
    fact(x0 + 520, 292, 270, 100, "2.4 mSv", "a year on the ground, on average", INDIGO, 26)
    card(x0, 430, w, 330, TEAL)
    text(x0 + 28, 468, "Life support: what the crew needs", 18.5, 800, TEAL)
    items = [("Air", "Oxygen is made from water by electricity, and the carbon dioxide the crew breathes out is removed.", TEAL),
             ("Water", "On the ISS more than 90% of the water is recycled, including sweat and urine.", BLUE),
             ("Food", "Packed meals, with no crumbs, since crumbs float into the equipment and the eyes.", AMBER),
             ("Exercise", "About two hours a day on a treadmill, a bike and a resistance machine to fight the loss of muscle and bone.", GREEN)]
    for k, (n, b, col) in enumerate(items):
        xx = x0 + 28 + (k % 2) * 380
        yy = 490 + (k // 2) * 130
        pill(xx + 40, yy + 16, n, col, "#fff", 14, 800, cw=80)
        para(xx, yy + 48, b, 350, 14.5, 400, INK, 1.4)
    card(x0, 780, w, 240, SLATE)
    text(x0 + 28, 818, "Mind and distance", 18.5, 800, SLATE)
    rows = [("1.3 s", "radio delay to the Moon, one way", SLATE),
            ("3 to 22 min", "radio delay to Mars, one way: the crew has to solve problems alone", INDIGO),
            ("437 days", "the longest single stay, Valeri Polyakov on Mir (1994 to 1995)", TEAL)]
    for k, (big, small, col) in enumerate(rows):
        fact(x0 + 28 + k * 258, 840, 244, 160, big, small, col, 25)
    footer(3, "Values are typical or approximate. mSv = millisievert, a unit of radiation dose.")
    end(path)
