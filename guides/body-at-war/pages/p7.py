"""Part 7: victory and memory."""
import math

from core import *
from illustrations import *
from ..local import *

COLS = [
    ("Ceasefire", GREEN,
     "CD8 commandos and antibodies mop up the last pockets. Then most of the troops are stood down and die off in a programmed way, so they cause no further damage."),
    ("Rebuilding", TEAL,
     "The lining of the nose and airways regenerates and the cilia grow back. Meanwhile the cough can carry on: on average it lasts 17.8 days, far longer than people expect."),
    ("Veterans on guard", BROWN,
     "Memory B and T cells remain. With COVID-19, at 6 months almost everyone had memory B cells, about 90% had memory CD4 cells and about 70% CD8 cells."),
]


def scene(i, x, y, w):
    cx = x + w / 2
    if i == 0:
        for k, (dx, dy) in enumerate(((-120, 20), (-40, -10), (40, 25), (120, -5))):
            virus(cx + dx, y + dy, 16, RED, op=0.45)
            for ang in (-40, 40, 180):
                rad = math.radians(ang - 90)
                antibody(cx + dx + 26 * math.cos(rad), y + dy + 26 * math.sin(rad), 0.7, TURQUOISE, ang + 180)
        a(f'<path d="M{cx-170},{y-40} L{cx+170},{y+60}" stroke="{GREEN}" stroke-width="0"/>')
    elif i == 1:
        epithelium(cx - 180, y - 10, 360, 70, 5, dead=(), mucus=True)
        a(f'<rect x="{cx-180+72*2+6:.0f}" y="{y-10}" width="60" height="70" rx="10" fill="#fff" fill-opacity="0.55"/>')
        text(cx - 180 + 72 * 2 + 36, y + 32, "+", 26, 800, TEAL, "middle", raw=True)
    else:
        for k, dx in enumerate((-110, 0, 110)):
            soldier("memoria", cx + dx, y + 20, 30)


def response_chart(x, y, w, h):
    card(x, y, w, h)
    text(x + 30, y + 40, "Why the second time is different", 19, 800, INK)
    text(x + 30, y + 66, "Antibodies against the same enemy, schematic", 14.5, 500, MUTED)
    px0, px1, py0, py1 = x + 70, x + w - 40, y + h - 60, y + 100
    line(px0, py0, px1, py0, MUTED, 2)
    line(px0, py0, px0, py1, MUTED, 2)
    days = 21

    def X(d):
        return px0 + d / days * (px1 - px0)

    def Y(v):
        return py0 - v * (py0 - py1)

    for d in (0, 7, 14, 21):
        text(X(d), py0 + 22, str(d), 13, 600, MUTED, "middle", raw=True)
    text(px1, py0 + 44, "days after exposure", 13, 700, MUTED, "end")
    first = [(X(d / 10), Y(0.45 / (1 + math.exp(-(d / 10 - 11) / 1.8)))) for d in range(0, 211)]
    second = [(X(d / 10), Y(0.06 + 0.9 / (1 + math.exp(-(d / 10 - 4.5) / 1.0)))) for d in range(0, 211)]
    for pts, c, lab, (lx, ly) in ((first, SLATE, "1st infection: slow and low", (X(12.5), Y(0.42) - 16)),
                                  (second, GREEN, "Rematch: fast and strong", (X(8.5), Y(0.95) - 6))):
        a(f'<path d="M' + " L".join(f"{p:.1f},{q:.1f}" for p, q in pts) + f'" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>')
        text(lx, ly, lab, 15, 800, c)
    text(px0 + 14, Y(0.2), "memory already there", 13, 700, GREEN)


def build(path):
    begin()
    header(7, "Victory and memory", "The enemy is defeated, the town is rebuilt and veterans stay on guard", GREEN)
    day_badge("Days 10 to 21", "and months later", GREEN)
    cw, g = 600, 20
    for i, (t, c, d) in enumerate(COLS):
        x = 40 + i * (cw + g)
        card(x, 160, cw, 376, c, band=10)
        badge(x + 40, 210, i + 1, c, 20, 20)
        text(x + 72, 218, t, 22, 800, c)
        scene(i, x, 300, cw)
        para(x + 30, 408, d, cw - 60, 16, 400, INK, 1.42)
    response_chart(40, 558, 1060, 466)
    feel_panel(1124, 558, 756, 200, [
        ("tosse", "Lingering cough", 2),
        ("cansaco", "Some tiredness", 1),
        ("olfato", "Smell returning (COVID-19)", 1),
        ("ok", "Back to normal", 0),
    ], GREEN)
    card(1124, 778, 756, 246, RED)
    text(1154, 816, "So why do we get ill again?", 18, 800, RED)
    bullets(1158, 850, [
        "There are over a hundred kinds of rhinovirus: each cold may be a new enemy.",
        "Flu and SARS-CoV-2 change their disguise (new strains and variants).",
        "Antibodies in the mucous membranes (IgA) fall faster than those in the blood.",
        "Even when it doesn't prevent infection, memory tends to make the illness milder.",
    ], 700, 15, INK, RED, gap=8)
    footer(7, "Sources: Ebell et al. 2013; Sette and Crotty 2021; Killingley et al. 2022")
    end(path)
