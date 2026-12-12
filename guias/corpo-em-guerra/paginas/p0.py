"""Capa."""
from nucleo import *
from nucleo.layout import GUIDE
from ilustracoes import *
from ..local import *

PARTS = [(1, "Os invasores", "Constipação, gripe e COVID-19: como entram e se multiplicam", RED),
         (2, "O exército do corpo", "Tropas de fronteira e tropas de elite: quem é quem", ORANGE),
         (3, "A guerra dia a dia", "A linha do tempo da infeção e dos sintomas", INDIGO),
         (4, "Infiltração e alarme", "Dias 0 a 2: o vírus entra e soa a sirene", PINK),
         (5, "A batalha na fronteira", "Dias 2 a 5: inflamação, febre e dores", OCHRE),
         (6, "O contra-ataque", "Dias 5 a 10: células T e anticorpos entram em ação", BLUE),
         (7, "Vitória e memória", "Reparação, tosse que demora e veteranos de guarda", GREEN),
         (8, "Três inimigos lado a lado", "Comparação, vacinas e sinais de alerta", PURPLE)]
KEY = [("Invasor", "o vírus", RED), ("Cidades da fronteira", "células do nariz e garganta", PINK),
       ("Sirene", "os interferões", PINK), ("Infantaria", "macrófagos e neutrófilos", ORANGE),
       ("Batedores", "células dendríticas", TEAL), ("Quartel-general", "os gânglios linfáticos", SLATE),
       ("Generais e comandos", "células T CD4 e CD8", INDIGO), ("Mísseis teleguiados", "os anticorpos", TURQUOISE)]


def build(path):
    begin()
    a(f'<circle cx="1780" cy="110" r="250" fill="{RED}" fill-opacity="0.05"/>')
    a(f'<circle cx="1590" cy="-40" r="190" fill="{BLUE}" fill-opacity="0.05"/>')
    title = T(GUIDE["name"]).split(" · ")[0]
    text(64, 96, "GUIA ILUSTRADO DO SISTEMA IMUNITÁRIO", 16, 800, RED, extra='letter-spacing="3"')
    text(60, 190, title, 88, 800, INK, raw=True)
    text(64, 240, "Como o corpo combate os vírus respiratórios, do primeiro espirro à recuperação", 27, 500, MUTED)
    # cena de batalha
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
    text(1880, 272, "o exército do corpo", 15, 700, MUTED, "end", "italic")
    text(40, 272, "o invasor", 15, 700, RED, style="italic")
    # índice
    text(64, 586, "NESTE GUIA", 15, 800, MUTED, extra='letter-spacing="2"')
    cw, g = 217.75, 14
    for i, (n, t, d, c) in enumerate(PARTS):
        x, y = 40 + i * (cw + g), 602
        card(x, y, cw, 238, c, band=8)
        badge(x + 40, y + 50, n, c, 24, 24)
        yy = para(x + 22, y + 104, t, cw - 40, 18, 800, INK, 1.25)
        para(x + 22, yy + 6, d, cw - 40, 14, 500, MUTED)
    # chave da analogia
    rect(40, 856, 1840, 150, "#fff", LINE, 2, 18)
    text(68, 892, "A analogia em oito peças", 20, 800, INK)
    for i, (k, v, c) in enumerate(KEY):
        x = 68 + (i % 4) * 455
        y = 936 + (i // 4) * 48
        wk = tw(k, 15, 800) + 26
        rect(x, y - 21, wk, 30, c, None, 0, 15)
        text(x + wk / 2, y - 1, k, 15, 800, "#fff", "middle")
        text(x + wk + 10, y - 1, "= " + T(v), 15.5, 500, INK, raw=True)
    text(W / 2, 1040, "Guia educativo. Não substitui o aconselhamento de um profissional de saúde.", 14, 500, MUTED, "middle", "italic")
    end(path)
