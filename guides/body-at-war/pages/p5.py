"""Part 5: the battle at the border (days 2 to 5)."""
from core import *
from illustrations import *
from ..local import *

STEPS = [
    ("The infantry arrives", "Macrophages swallow viruses and dead cells. Neutrophils leave the blood by the thousand; many die in combat and the mucus gets thicker.", ORANGE),
    ("Special forces", "NK cells take out infected cells that have hidden their identity flag. Part of the town is sacrificed to stop the virus factories.", VIOLET),
    ("War messengers", "Cytokines such as IL-1, IL-6 and TNF widen the blood vessels and let fluid leak out: a blocked nose, mucus and a sore throat.", OCHRE),
    ("Orders from the brain", "Cytokines reach the hypothalamus, the body's thermostat, which turns the temperature up: fever and chills. Prostaglandins bring aches and kill the appetite.", RED),
]


def build(path):
    begin()
    header(5, "The battle at the border", "The border troops go into combat and the whole body feels the noise of war", OCHRE)
    day_badge("Days 2 to 5", "Border battle", OCHRE)
    region(40, 160, 1110, 650, "#fff", LINE)
    text(68, 198, "THE FRONT LINE", 14, 800, MUTED, extra='letter-spacing="2"')
    ex, ey, n, cw = 80, 480, 10, 103
    epithelium(ex, ey, n * cw, 130, n, infected=(4, 7), dead=(2, 5))
    # macrophage eating a virus
    soldier("macrofago", 200, 380, 36, look=1)
    virus(250, 404, 12, RED, op=0.85)
    text(200, 312, "macrophage", 15, 800, ORANGE, "middle")
    # loose viruses
    for (x, y, r) in ((320, 250, 14), (700, 400, 11), (640, 290, 16), (980, 410, 12)):
        virus(x, y, r, RED, face=r >= 14)
    # neutrophils leaving the blood
    vy = 690
    a(f'<rect x="60" y="{vy}" width="1070" height="86" rx="43" fill="{RED}" fill-opacity="0.1" stroke="{RED}" stroke-opacity="0.4" stroke-width="2.5"/>')
    for k in range(6):
        a(f'<ellipse cx="{110 + k * 170}" cy="{vy + 43}" rx="15" ry="9" fill="{RED}" fill-opacity="0.35"/>')
    text(1110, vy + 50, "widened vessel", 14, 700, RED, "end", "italic")
    for (x, y) in ((320, vy + 42), (400, vy + 40), (480, vy + 44)):
        soldier("neutrofilo", x, y, 20, look=1)
    soldier("neutrofilo", 350, 390, 22)
    soldier("neutrofilo", 430, 352, 22)
    arrow(400, vy - 6, 400, ey + 140, OCHRE, 2.5)
    text(420, 668, "neutrophils", 15, 800, OCHRE)
    # NK cell against an infected cell
    nk_x = ex + 4 * cw + cw / 2
    soldier("nk", nk_x, 372, 30)
    crosshair(nk_x, ey + 60, 18, VIOLET)
    line(nk_x, 404, nk_x, ey + 38, VIOLET, 2.5, dash="5 4")
    text(nk_x, 318, "NK cell", 15, 800, VIOLET, "middle")
    # cytokines to the brain
    bx, by = 1000, 236
    rect(bx - 90, by - 50, 180, 100, tint(RED, .9), RED, 2, 14)
    sym("febre", bx - 50, by, 1.2, RED)
    text(bx - 20, by - 6, "hypothalamus", 15, 800, RED)
    text(bx - 20, by + 16, "the thermostat", 13, 600, MUTED)
    for k in range(8):
        t = k / 7
        x = 780 + t * 160 + (12 if k % 2 else -8)
        y = 450 - t * 160
        a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{OCHRE}" fill-opacity="{0.4 + 0.07 * k:.2f}"/>')
    text(838, 432, "cytokines", 15, 800, OCHRE)
    y = 178
    for i, (t, d, c) in enumerate(STEPS):
        y = step(i + 1, 1180, y, 700, t, d, c, 15.5)
    card(1180, 640, 700, 170, OCHRE)
    text(1210, 678, "Symptoms don't mean the virus is winning", 18, 800, OCHRE)
    para(1210, 708, "Fever, aches and mucus are your defences at work. Rest and fluids help the troops; fever medicines ease the discomfort but don't get rid of the virus.", 650, 15.5, 400, INK, 1.4)
    feel_panel(40, 832, 1840, 192, [
        ("febre", "Fever and chills", 3),
        ("dores", "Muscle aches", 3),
        ("cabeca", "Headache", 2),
        ("nariz", "Blocked nose and mucus", 3),
        ("garganta", "Sore throat", 2),
        ("apetite", "Poor appetite", 2),
        ("cansaco", "Tired and sleepy", 3),
    ], OCHRE, note="Symptoms peak on days 2 to 3 with colds and flu. With COVID-19 the peak comes a little later.")
    footer(5, "Flu fever usually lasts 3 to 4 days. Sources: Eccles 2005; Iwasaki and Pillai 2014; Carrat et al. 2008")
    end(path)
