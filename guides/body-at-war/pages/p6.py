"""Part 6: the counter-attack (days 5 to 10)."""
from core import *
from illustrations import *
from ..local import *

STEPS = [
    ("The scout sets off", "Dendritic cells capture bits of the virus and travel through the lymph to the lymph node, the headquarters. That's why the glands in your neck can swell.", TEAL),
    ("Picking the right soldiers", "Out of millions of T cells, only the few whose receptor fits the enemy are activated. Those are cloned by the thousand.", INDIGO),
    ("Commandos in action", "CD8 T cells head to the front and destroy infected cells. The CD4 generals coordinate and help the B cells.", BLUE),
    ("Antibody factories", "B cells become plasma cells: first IgM antibodies, then IgG in the blood and IgA in the mucous membranes. With COVID-19, about 90% of people have antibodies by day 10 of symptoms.", GREEN),
]


def build(path):
    begin()
    header(6, "The counter-attack", "The scouts take the enemy's portrait to headquarters and the elite goes into action", BLUE)
    day_badge("Days 5 to 10", "Counter-attack", BLUE)
    region(40, 160, 1110, 650, "#fff", LINE)
    text(68, 198, "FROM THE FRONT TO HEADQUARTERS AND BACK", 14, 800, MUTED, extra='letter-spacing="2"')
    # scout and lymph
    soldier("dendritica", 150, 330, 28)
    virus(150, 382, 6, RED)
    text(150, 262, "scout", 15, 800, TEAL, "middle")
    a(f'<path d="M196,330 C280,300 330,360 400,350" fill="none" stroke="{TEAL}" stroke-width="3" stroke-dasharray="7 6"/>')
    arrow(392, 352, 410, 350, TEAL, 3)
    text(300, 300, "via the lymph", 14, 700, TEAL, "middle", "italic")
    # headquarters
    fort(530, 430, 230, 130, SLATE, flag=BLUE)
    text(530, 462, "lymph node", 15, 800, SLATE, "middle")
    text(530, 482, "headquarters", 13, 600, MUTED, "middle")
    soldier("t4", 530, 384, 26)
    # CD8 clones
    text(870, 236, "cloned by the thousand", 15, 800, BLUE, "middle")
    for i in range(10):
        cx = 760 + (i % 5) * 54 + (27 if i >= 5 else 0)
        cy = 288 + (i // 5) * 62
        soldier("t8", cx, cy, 17)
    arrow(660, 330, 724, 320, BLUE, 3)
    # front line
    ex, ey = 70, 670
    epithelium(ex, ey, 440, 110, 4, infected=(1, 2), shield=(3,))
    for k in range(4):
        virus(ex + 160 + (k % 2) * 26, ey + 34 + (k // 2) * 28, 6, RED)
    soldier("t8", 330, 580, 22)
    crosshair(ex + 275, ey + 60, 16, BLUE)
    arrow(800, 430, 380, 560, BLUE, 3, dash="8 6")
    text(250, 534, "CD8 commando", 15, 800, BLUE, "middle")
    # antibody factory
    factory(960, 770, 200, 110, GREEN)
    text(960, 796, "plasma cells: antibody factory", 15, 800, GREEN, "middle")
    soldier("b", 1070, 560, 22)
    text(1070, 512, "B cell", 15, 800, GREEN, "middle")
    arrow(1050, 590, 1010, 640, GREEN, 2.5)
    for k, (x, y) in enumerate(((760, 700), (700, 660), (640, 690), (590, 640))):
        antibody(x, y, 1.0, TURQUOISE, -70 + k * 6)
    virus(560, 610, 11, RED)
    antibody(578, 594, 0.8, TURQUOISE, -120)
    antibody(544, 594, 0.8, TURQUOISE, 120)
    text(650, 742, "antibodies", 15, 800, TURQUOISE, "middle")
    y = 178
    for i, (t, d, c) in enumerate(STEPS):
        y = step(i + 1, 1180, y, 700, t, d, c, 15.5)
    card(1180, 650, 700, 160, BLUE)
    text(1210, 688, "Why so long?", 18, 800, BLUE)
    para(1210, 718, "The first time, the few right soldiers have to be found and multiplied. On reinfection, or after a vaccine, the veterans cut this wait short.", 650, 15.5, 400, INK, 1.4)
    feel_panel(40, 832, 1840, 192, [
        ("ganglio", "Swollen glands in the neck", 2),
        ("febre", "Fever going down", 1),
        ("nariz", "Nose still blocked", 2),
        ("tosse", "Cough", 2),
        ("cansaco", "Tiredness", 2),
        ("ok", "Starting to feel better", 1),
    ], BLUE, note="First time meeting this enemy? The elite needs 6 to 10 days to mobilise.")
    footer(6, "Sources: Iwasaki and Pillai 2014; Sette and Crotty 2021")
    end(path)
