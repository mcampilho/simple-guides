"""Cover."""
from core import *
from core.layout import GUIDE
from illustrations import *
from ..local import *

PARTS = [(1, "The invaders", "Colds, flu and COVID-19: how they get in and multiply", RED),
         (2, "The body's army", "Border troops and elite troops: who's who", ORANGE),
         (3, "The war day by day", "The timeline of the infection and its symptoms", INDIGO),
         (4, "Infiltration and alarm", "Days 0 to 2: the virus gets in and the siren sounds", PINK),
         (5, "The battle at the border", "Days 2 to 5: inflammation, fever and aches", OCHRE),
         (6, "The counter-attack", "Days 5 to 10: T cells and antibodies go into action", BLUE),
         (7, "Victory and memory", "Repairs, a lingering cough and veterans on guard", GREEN),
         (8, "Three enemies side by side", "Comparison, vaccines and warning signs", PURPLE)]
KEY = [("Invader", "the virus", RED), ("Border towns", "cells of the nose and throat", PINK),
       ("Siren", "interferons@@the", PINK), ("Infantry", "macrophages and neutrophils", ORANGE),
       ("Scouts", "dendritic cells", TEAL), ("Headquarters", "the lymph nodes", SLATE),
       ("Generals and commandos", "CD4 and CD8 T cells", INDIGO), ("Guided missiles", "antibodies@@the", TURQUOISE)]


def build(path):
    begin()
    a(f'<circle cx="1780" cy="110" r="250" fill="{RED}" fill-opacity="0.05"/>')
    a(f'<circle cx="1590" cy="-40" r="190" fill="{BLUE}" fill-opacity="0.05"/>')
    title = T(GUIDE["name"]).split(" · ")[0]
    text(64, 96, "AN ILLUSTRATED GUIDE TO THE IMMUNE SYSTEM", 16, 800, RED, extra='letter-spacing="3"')
    text(60, 190, title, 88, 800, INK, raw=True)
    text(64, 240, "How the body fights respiratory viruses, from the first sneeze to recovery", 27, 500, MUTED)
    # battle scene
    ey = 462
    epithelium(40, ey, 1840, 84, 26, infected=(4, 5, 6), shield=(9, 10, 11, 12), dead=(3,))
    for (x, y, r, rot) in ((120, 318, 26, 0), (250, 360, 20, 15), (380, 300, 23, 8), (210, 430, 12, 0),
                           (520, 350, 18, 20), (640, 410, 11, 5), (300, 470, 9, 0)):
        virus(x, y, r, RED, face=r >= 18, rot=rot)
    for k in range(4):
        antibody(760 + k * 46, 330 + (k % 2) * 34, 1.0, TURQUOISE, -70)
    units = [("macrofago", 980), ("neutrofilo", 1105), ("nk", 1225), ("t8", 1345), ("t4", 1465),
             ("b", 1590), ("dendritica", 1745)]
    for kind, x in units:
        soldier(kind, x, 356, 34, look=-1)
    text(1880, 272, "the body's army", 15, 700, MUTED, "end", "italic")
    text(40, 272, "the invader", 15, 700, RED, style="italic")
    # index
    text(64, 586, "IN THIS GUIDE", 15, 800, MUTED, extra='letter-spacing="2"')
    cw, g = 217.75, 14
    for i, (n, t, d, c) in enumerate(PARTS):
        x, y = 40 + i * (cw + g), 602
        card(x, y, cw, 238, c, band=8)
        badge(x + 40, y + 50, n, c, 24, 24)
        yy = para(x + 22, y + 104, t, cw - 40, 18, 800, INK, 1.25)
        para(x + 22, yy + 6, d, cw - 40, 14, 500, MUTED)
    # analogy key
    rect(40, 856, 1840, 150, "#fff", LINE, 2, 18)
    text(68, 892, "The analogy in eight pieces", 20, 800, INK)
    for i, (k, v, c) in enumerate(KEY):
        x = 68 + (i % 4) * 455
        y = 936 + (i // 4) * 48
        wk = tw(k, 15, 800) + 26
        rect(x, y - 21, wk, 30, c, None, 0, 15)
        text(x + wk / 2, y - 1, k, 15, 800, "#fff", "middle")
        text(x + wk + 10, y - 1, "= " + T(v), 15.5, 500, INK, raw=True)
    text(W / 2, 1040, "An educational guide. It does not replace advice from a health professional.", 14, 500, MUTED, "middle", "italic")
    end(path)
