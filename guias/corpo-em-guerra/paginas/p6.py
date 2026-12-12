"""Parte 6: o contra-ataque (dias 5 a 10)."""
from nucleo import *
from ilustracoes import *
from ..local import *

STEPS = [
    ("O batedor parte", "As células dendríticas capturam pedaços do vírus e viajam pela linfa até ao gânglio linfático, o quartel-general. Por isso os gânglios do pescoço podem inchar.", TEAL),
    ("Escolher os soldados certos", "Entre milhões de células T, só as poucas com o recetor que encaixa no inimigo são ativadas. Essas são clonadas aos milhares.", INDIGO),
    ("Comandos em ação", "As células T CD8 partem para a frente e destroem as células infetadas. Os generais CD4 coordenam e ajudam as células B.", BLUE),
    ("Fábricas de anticorpos", "As células B tornam-se plasmócitos: primeiro anticorpos IgM, depois IgG no sangue e IgA nas mucosas. Na COVID-19, cerca de 90% das pessoas têm anticorpos ao 10.º dia de sintomas.", GREEN),
]


def build(path):
    begin()
    header(6, "O contra-ataque", "Os batedores levam o retrato do inimigo ao quartel-general e a elite entra em ação", BLUE)
    day_badge("Dias 5 a 10", "Contra-ataque", BLUE)
    region(40, 160, 1110, 650, "#fff", LINE)
    text(68, 198, "DA FRENTE AO QUARTEL-GENERAL E DE VOLTA", 14, 800, MUTED, extra='letter-spacing="2"')
    # batedor e linfa
    soldier("dendritica", 150, 330, 28)
    virus(150, 382, 6, RED)
    text(150, 262, "batedor", 15, 800, TEAL, "middle")
    a(f'<path d="M196,330 C280,300 330,360 400,350" fill="none" stroke="{TEAL}" stroke-width="3" stroke-dasharray="7 6"/>')
    arrow(392, 352, 410, 350, TEAL, 3)
    text(300, 300, "pela linfa", 14, 700, TEAL, "middle", "italic")
    # quartel-general
    fort(530, 430, 230, 130, SLATE, flag=BLUE)
    text(530, 462, "gânglio linfático", 15, 800, SLATE, "middle")
    text(530, 482, "o quartel-general", 13, 600, MUTED, "middle")
    soldier("t4", 530, 384, 26)
    # clones CD8
    text(870, 236, "clonados aos milhares", 15, 800, BLUE, "middle")
    for i in range(10):
        cx = 760 + (i % 5) * 54 + (27 if i >= 5 else 0)
        cy = 288 + (i // 5) * 62
        soldier("t8", cx, cy, 17)
    arrow(660, 330, 724, 320, BLUE, 3)
    # frente de batalha
    ex, ey = 70, 670
    epithelium(ex, ey, 440, 110, 4, infected=(1, 2), shield=(3,))
    for k in range(4):
        virus(ex + 160 + (k % 2) * 26, ey + 34 + (k // 2) * 28, 6, RED)
    soldier("t8", 330, 580, 22)
    crosshair(ex + 275, ey + 60, 16, BLUE)
    arrow(800, 430, 380, 560, BLUE, 3, dash="8 6")
    text(250, 534, "comando CD8", 15, 800, BLUE, "middle")
    # fábrica de anticorpos
    factory(960, 770, 200, 110, GREEN)
    text(960, 796, "plasmócitos: fábrica de anticorpos", 15, 800, GREEN, "middle")
    soldier("b", 1070, 560, 22)
    text(1070, 512, "célula B", 15, 800, GREEN, "middle")
    arrow(1050, 590, 1010, 640, GREEN, 2.5)
    for k, (x, y) in enumerate(((760, 700), (700, 660), (640, 690), (590, 640))):
        antibody(x, y, 1.0, TURQUOISE, -70 + k * 6)
    virus(560, 610, 11, RED)
    antibody(578, 594, 0.8, TURQUOISE, -120)
    antibody(544, 594, 0.8, TURQUOISE, 120)
    text(650, 742, "anticorpos", 15, 800, TURQUOISE, "middle")
    y = 178
    for i, (t, d, c) in enumerate(STEPS):
        y = step(i + 1, 1180, y, 700, t, d, c, 15.5)
    card(1180, 650, 700, 160, BLUE)
    text(1210, 688, "Porquê tanto tempo?", 18, 800, BLUE)
    para(1210, 718, "Da primeira vez, é preciso encontrar e multiplicar os poucos soldados certos. Numa reinfeção, ou depois de uma vacina, os veteranos encurtam esta espera.", 650, 15.5, 400, INK, 1.4)
    feel_panel(40, 832, 1840, 192, [
        ("ganglio", "Gânglios do pescoço inchados", 2),
        ("febre", "Febre a baixar", 1),
        ("nariz", "Nariz ainda entupido", 2),
        ("tosse", "Tosse", 2),
        ("cansaco", "Cansaço", 2),
        ("ok", "Começa a sentir-se melhor", 1),
    ], BLUE, note="Primeiro encontro com este inimigo? A elite precisa de 6 a 10 dias para se mobilizar.")
    footer(6, "Fontes: Iwasaki e Pillai 2014; Sette e Crotty 2021")
    end(path)
