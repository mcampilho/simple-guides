"""Part 8: three enemies side by side."""
from core import *
from illustrations import *
from ..local import *

ENEMIES = [("Common cold", COLD), ("Flu", FLU), ("COVID-19", COVID)]
ROWS = [
    ("Incubation", "~2 days", "1 to 2 days", "3 to 5 days"),
    ("Onset", "gradual", "sudden", "gradual"),
    ("Fever", "rare in adults", "common and high, 3 to 4 days", "possible"),
    ("Body aches", "mild@@plural", "severe@@plural", "common@@plural"),
    ("Tiredness", "mild", "severe", "common, can last"),
    ("Nose", "badly affected", "sometimes", "common"),
    ("Throat", "scratchy at first", "common", "common, early on"),
    ("Cough", "mild to moderate", "common, dry", "common"),
    ("Smell", "only from a blocked nose", "rarely affected", "can be lost"),
    ("Typical length", "7 to 10 days", "about 1 week", "1 to 2 weeks"),
    ("No symptoms", "common@@often", "about 1 in 3", "about 4 in 10"),
]
SOURCES = [
    "Lessler et al. 2009, Lancet Infect Dis · doi:10.1016/S1473-3099(09)70069-6",
    "Wu et al. 2022, JAMA Netw Open · doi:10.1001/jamanetworkopen.2022.28008",
    "Killingley et al. 2022, Nat Med · doi:10.1038/s41591-022-01780-9",
    "Carrat et al. 2008, Am J Epidemiol · doi:10.1093/aje/kwm375",
    "Eccles 2005, Lancet Infect Dis · doi:10.1016/S1473-3099(05)70270-X",
    "Ebell et al. 2013, Ann Fam Med · doi:10.1370/afm.1430",
    "Iwasaki and Pillai 2014, Nat Rev Immunol · doi:10.1038/nri3665",
    "Sette and Crotty 2021, Cell · doi:10.1016/j.cell.2021.01.007",
]


def build(path):
    begin()
    header(8, "Three enemies side by side", "How to tell them apart, how to train the army and when to call for reinforcements", PURPLE)
    # table
    tx, ty, lw, cw, rh = 40, 160, 220, 300, 52
    tw_ = lw + 3 * cw
    rect(tx, ty, tw_, 76 + rh * len(ROWS) + 10, "#fff", LINE, 2, 16)
    for j, (name, c) in enumerate(ENEMIES):
        x = tx + lw + j * cw
        virus(x + 34, ty + 40, 15, c, face=True)
        text(x + 62, ty + 48, name, 21, 800, c)
    for i, (label, *vals) in enumerate(ROWS):
        y = ty + 76 + i * rh
        if i % 2 == 0:
            a(f'<rect x="{tx+8}" y="{y}" width="{tw_-16}" height="{rh}" rx="8" fill="{LINE}" fill-opacity="0.45"/>')
        text(tx + 24, y + rh / 2 + 6, label, 15.5, 800, INK)
        for j, v in enumerate(vals):
            text(tx + lw + j * cw + 14, y + rh / 2 + 6, v, 15.5, 500, INK)
    # vaccines
    rx, rw = 1200, 680
    card(rx, 160, rw, 300, GREEN, band=10)
    text(rx + 30, 212, "Training without a war: vaccines", 21, 800, GREEN)
    para(rx + 30, 244, "A vaccine shows the army a portrait of the enemy without the war. Veterans are formed before the first attack.", rw - 60, 15.5, 400, INK, 1.4)
    bullets(rx + 34, 318, [
        "Flu: a yearly vaccine, because the virus changes its disguise.",
        "COVID-19: vaccines updated for recent variants.",
        "Common cold: no vaccine, as there are too many kinds of virus.",
    ], rw - 70, 15.5, INK, GREEN, gap=8)
    # help
    card(rx, 480, rw, 336, RED, band=10)
    text(rx + 30, 532, "When to call in medical reinforcements", 21, 800, RED)
    bullets(rx + 34, 568, [
        "Shortness of breath, or chest pain or pressure",
        "Confusion, being hard to wake, bluish lips",
        "Fever lasting more than 3 days, or that improves and comes back",
        "Signs of dehydration (passing little urine, dizziness)",
        "Babies, older people, pregnant women and people with long-term conditions: seek help sooner",
    ], rw - 70, 15.5, INK, RED, gap=7)
    rect(rx + 30, 756, rw - 60, 44, tint(RED, .9), None, 0, 10)
    text(rx + rw / 2, 784, "In the UK: NHS 111 · Emergencies: 999 or 112", 15.5, 800, RED, "middle")
    # sources
    rect(40, 836, 1840, 188, "#fff", LINE, 2, 16)
    text(64, 868, "Sources", 17, 800, INK)
    for i, s in enumerate(SOURCES):
        x = 64 + (i % 2) * 910
        y = 904 + (i // 2) * 30
        text(x, y, s, 14, 500, MUTED)
    footer(8, "An educational guide. If in doubt, talk to a health professional.")
    end(path)
