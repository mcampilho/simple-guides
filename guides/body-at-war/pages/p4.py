"""Part 4: infiltration and alarm (days 0 to 2)."""
from core import *
from illustrations import *
from ..local import *

STEPS = [
    ("Landing", "The virus arrives in droplets and aerosols and lands in the mucus. Cilia sweep the mucus to the throat, where it is swallowed, taking many invaders with it."),
    ("Infiltration", "Some get through the mucus and enter cells through the right lock. They start making copies at once. With COVID-19, the virus can be detected in the throat about 40 hours later."),
    ("The siren sounds", "The infected cell detects foreign genetic material and releases interferons. Its neighbours raise an antiviral shield, making it harder for the virus to get in and multiply."),
    ("First reinforcements", "The alarm summons the first troops from the blood. SARS-CoV-2 can muffle and delay the siren, so it multiplies for longer without being noticed."),
]


def build(path):
    begin()
    header(4, "Infiltration and alarm", "The enemy slips in unnoticed, but the border cells raise the alarm", PINK)
    day_badge("Days 0 to 2", "Infiltration", RED)
    # scene
    region(40, 160, 1110, 650, "#fff", LINE)
    text(68, 198, "INSIDE THE NOSE AND THROAT", 14, 800, MUTED, extra='letter-spacing="2"')
    ex, ey, n, cw = 80, 520, 10, 103
    epithelium(ex, ey, n * cw, 150, n, infected=(4,), shield=(2, 3, 5, 6))
    # invaders arriving
    for k in range(9):
        a(f'<circle cx="{120 + k * 26}" cy="{236 + k * 20}" r="{6 - k * 0.4:.1f}" fill="{BLUE}" fill-opacity="0.25"/>')
    for (x, y, r) in ((260, 300, 22), (380, 380, 18), (520, 250, 20), (210, 492, 13), (700, 330, 15)):
        virus(x, y, r, RED, face=r >= 18)
    text(560, 300, "incoming viruses", 15, 700, RED, style="italic")
    # trapped in mucus and swept away
    arrow(820, 454, 1100, 454, SLATE, 2.5)
    text(960, 440, "cilia sweep the mucus", 14, 700, SLATE, "middle", "italic")
    # infected cell with copies
    icx = ex + 4 * cw + cw / 2
    for k in range(6):
        virus(icx - 26 + (k % 3) * 26, ey + 40 + (k // 3) * 34, 7, RED)
    virus(icx, ey - 18, 12, RED)
    # siren and interferons
    siren(icx, ey - 74, 1.5, PINK)
    for k in range(3):
        r = 80 + k * 62
        a(f'<path d="M{icx - r:.0f},{ey - 10} A{r},{r*0.5:.0f} 0 0 1 {icx + r:.0f},{ey - 10}" fill="none" stroke="{PINK}" stroke-width="2.4" stroke-dasharray="3 9" stroke-linecap="round" opacity="{0.9 - k * 0.25:.2f}"/>')
    text(icx + 150, ey - 96, "interferons", 15, 800, PINK)
    text(ex + 2.5 * cw, ey + 182, "antiviral shield", 14, 700, VIOLET, "middle")
    text(ex + 6 * cw, ey + 182, "antiviral shield", 14, 700, VIOLET, "middle")
    text(icx, ey + 182, "infected", 14, 700, RED, "middle")
    # blood vessel with reinforcements
    vy = 724
    a(f'<rect x="60" y="{vy}" width="1070" height="62" rx="31" fill="{RED}" fill-opacity="0.08" stroke="{RED}" stroke-opacity="0.35" stroke-width="2"/>')
    for k in range(7):
        a(f'<ellipse cx="{120 + k * 140}" cy="{vy + 31}" rx="15" ry="9" fill="{RED}" fill-opacity="0.35"/>')
    soldier("neutrofilo", 566, vy + 32, 21, look=1)
    soldier("macrofago", 650, vy + 32, 22, look=1)
    arrow(700, vy - 4, 880, ey + 158, ORANGE, 2.5)
    text(1110, vy + 38, "blood vessel", 14, 700, RED, "end", "italic")
    # numbers
    for (k, x, y) in ((1, 200, 236), (2, icx + 70, ey + 30), (3, icx - 60, ey - 100), (4, 506, vy + 31)):
        badge(x, y, k, INK, 16, 17)
    # steps
    y = 178
    for i, (t, d) in enumerate(STEPS):
        y = step(i + 1, 1180, y, 700, t, d, PINK if i == 2 else (RED if i < 2 else ORANGE), 15.5)
    card(1180, 650, 700, 160, RED)
    text(1210, 688, "Why don't we feel anything yet?", 18, 800, RED)
    para(1210, 718, "There are few viruses and few troops on the ground. The noise of battle, which causes most symptoms, has barely begun.", 650, 15.5, 400, INK, 1.4)
    feel_panel(40, 832, 1840, 192, [
        ("ok", "Nothing in the first hours", 0),
        ("garganta", "Tickly throat", 1),
        ("espirro", "First sneezes", 1),
        ("cabeca", "Mild headache", 1),
        ("cansaco", "Feeling you're coming down with something", 1),
    ], PINK, note="You may already be contagious: with flu, virus shedding starts about a day before symptoms.")
    footer(4, "Sources: Iwasaki and Pillai 2014; Killingley et al. 2022; Carrat et al. 2008; Eccles 2005")
    end(path)
