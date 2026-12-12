"""Part 2: the body's army."""
from core import *
from illustrations import *
from ..local import *

INNATE_UNITS = [
    ("barreiras", "Mucus and cilia", "Walls and moats", SLATE,
     "Mucus traps the invaders and the cilia sweep it out, like a conveyor belt."),
    ("sirene", "Interferons", "The alarm siren", PINK,
     "Signals sent out by infected cells: neighbours raise antiviral shields and reinforcements arrive."),
    ("macrofago", "Macrophages", "Heavy infantry", ORANGE,
     "They swallow viruses and cell debris and call in more troops with chemical messengers (cytokines)."),
    ("neutrofilo", "Neutrophils", "Shock troops", OCHRE,
     "They pour in from the blood by the thousand, fight and die quickly. They're part of thick mucus."),
    ("nk", "NK cells", "Special forces", VIOLET,
     "They take out infected cells that have hidden their identity flag."),
    ("dendritica", "Dendritic cells", "Scouts", TEAL,
     "They capture bits of the enemy and carry them to headquarters to train the elite."),
]
ADAPT_UNITS = [
    ("t4", "CD4 T cells", "Generals", INDIGO,
     "They run the war: they activate the CD8 commandos and help B cells make antibodies."),
    ("t8", "CD8 T cells", "Commandos", BLUE,
     "They hunt down infected cells and destroy them, shutting down the virus factories."),
    ("plasmocito", "B cells and plasma cells", "Arms factories", GREEN,
     "The chosen B cells turn into plasma cells, which fire antibodies non-stop."),
    ("anticorpo", "Antibodies", "Guided missiles", TURQUOISE,
     "They grab the virus's spikes, stop it getting into cells and tag it for destruction."),
    ("memoria", "Memory cells", "Veterans", BROWN,
     "They stand guard for months or years. If the same enemy returns, they react much faster."),
    ("info", "One key per lock", "How the elite spots the enemy", INDIGO,
     "Every T or B cell has a different receptor. Only the few that fit the enemy are chosen and cloned by the thousand."),
]


def unit(kind, x, y, w, h, name, alias, color, desc):
    card(x, y, w, h, color)
    ix, iy = x + 78, y + h / 2 + 4
    if kind == "barreiras":
        epithelium(ix - 52, iy - 6, 104, 46, 3, mucus=True)
        virus(ix - 20, iy - 46, 8, RED)
    elif kind == "sirene":
        siren(ix, iy + 10, 1.9, PINK)
    elif kind == "anticorpo":
        for k, (dx, dy, ang) in enumerate(((-26, -24, -20), (18, -30, 15), (-8, 22, 0), (28, 18, 30))):
            antibody(ix + dx, iy + dy, 1.05, TURQUOISE, ang)
    elif kind == "info":
        for k in range(5):
            cell(ix - 36 + k * 18, iy - 30 + (k % 2) * 16, 13, INDIGO if k == 2 else SLATE, op=1 if k == 2 else 0.5)
        for k in range(4):
            cell(ix - 30 + k * 20, iy + 26, 11, INDIGO)
        arrow(ix, iy - 10, ix, iy + 12, INDIGO, 2)
    else:
        r = 34 if kind != "dendritica" else 28
        soldier(kind, ix - (24 if kind == "plasmocito" else 0), iy + 8, r)
    tx = x + 160
    text(tx, y + 44, name, 20, 800, color)
    text(tx, y + 70, alias, 16, 700, MUTED, style="italic")
    para(tx, y + 102, desc, w - 160 - 22, 15, 400, INK, 1.38)


def build(path):
    begin()
    header(2, "The body's army", "Two lines of defence: border troops arrive at once, the elite takes longer but never misses", ORANGE)
    cols = [(40, INNATE, "INNATE IMMUNITY · BORDER TROOPS",
             "Always on duty. They react within minutes to hours, against any invader, but don't know it in detail.", INNATE_UNITS),
            (970, ADAPT, "ADAPTIVE IMMUNITY · ELITE TROOPS",
             "Trained for this particular enemy. The first time they take 6 to 10 days to mobilise, but they remember.", ADAPT_UNITS)]
    for (x0, c, title, sub, units) in cols:
        region(x0, 160, 910, 862, tint(c, .94), tint(c, .6))
        text(x0 + 28, 200, title, 17, 800, c, extra='letter-spacing="1.5"')
        para(x0 + 28, 230, sub, 850, 16, 500, INK, 1.35)
        uw, uh = 427, 236
        for i, u in enumerate(units):
            ux = x0 + 20 + (i % 2) * (uw + 16)
            uy = 282 + (i // 2) * (uh + 12)
            unit(u[0], ux, uy, uw, uh, *u[1:])
    footer(2, "A simplified analogy: the real immune system has many more cell types. Sources: Iwasaki and Pillai 2014; Sette and Crotty 2021")
    end(path)
