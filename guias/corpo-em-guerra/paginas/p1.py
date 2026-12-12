"""Parte 1: os invasores."""
from nucleo import *
from ilustracoes import *
from ..local import *

STEPS = [
    ("Desembarque", "Gotículas e aerossóis de tosse, espirros ou mãos sujas chegam ao nariz e à garganta. O muco tenta prendê-los."),
    ("Entrar pela fechadura", "As espículas do vírus encaixam num recetor da célula, como uma chave numa fechadura. Cada vírus tem a sua chave."),
    ("Sequestrar a fábrica", "Lá dentro, o vírus obriga a célula a fabricar cópias de si próprio, centenas ou milhares de cada vez."),
    ("Invadir as vizinhas", "As cópias saem e atacam as células ao lado. A célula sequestrada acaba muitas vezes destruída."),
]

ENEMIES = [
    ("Constipação", COLD, "Rinovírus (sobretudo) e outros: coronavírus sazonais, adenovírus...",
     "~2 dias", "rinovírus: 1,9 dias",
     "Guerrilha: avança devagar e fica pelo nariz e pela garganta.",
     ["Espirros, nariz a pingar e entupido, garganta irritada", "Febre rara nos adultos", "Mais de cem tipos de rinovírus: por isso voltamos a apanhá-la"]),
    ("Gripe", FLU, "Vírus influenza A e B",
     "1 a 2 dias", "influenza A: 1,4 · B: 0,6 dias",
     "Ataque-relâmpago: chega de repente e com muita força.",
     ["Febre alta, arrepios, dores no corpo e cansaço forte", "Tosse seca; o nariz incomoda menos", "Muda de disfarce todos os anos: a vacina é atualizada"]),
    ("COVID-19", COVID, "Coronavírus SARS-CoV-2",
     "3 a 5 dias", "Omicron: 3,4 · Delta: 4,4 dias",
     "Infiltração silenciosa: abafa a sirene de alarme e ganha tempo.",
     ["Garganta, nariz, tosse, cansaço e por vezes febre", "Pode tirar o olfato (mais nas primeiras variantes)", "Cerca de 4 em cada 10 infeções sem sintomas"]),
]


def mini_cell(x, y, w, h, state):
    """Célula do revestimento para a tira de 4 passos."""
    fill, stroke = ("#fecaca", RED) if state >= 2 else ("#fde2e4", "#f9a8b4")
    if state == 3:
        a(f'<path d="M{x},{y+h} L{x},{y+18} L{x+w*0.3},{y} L{x+w*0.45},{y+22} L{x+w*0.62},{y+4} L{x+w},{y+16} L{x+w},{y+h} Z" fill="#e5e7eb" stroke="#9ca3af" stroke-width="2" stroke-dasharray="5 4"/>')
    else:
        rect(x, y, w, h, fill, stroke, 2.2, 14)
        a(f'<ellipse cx="{x+w*0.5:.1f}" cy="{y+h*0.66:.1f}" rx="{w*0.16:.1f}" ry="{h*0.15:.1f}" fill="#f472b6" fill-opacity="0.55"/>')
        for k in range(7):
            xx = x + w * (0.1 + 0.13 * k)
            a(f'<path d="M{xx:.1f},{y:.1f} q3,-9 0,-16" stroke="#f472b6" stroke-width="1.8" fill="none" stroke-linecap="round"/>')


def build(path):
    begin()
    header(1, "Os invasores", "Os vírus respiratórios e a forma como tomam as células do nariz e da garganta", RED)
    # tira de 4 passos
    text(40, 188, "COMO UM VÍRUS TOMA UMA CIDADE", 15, 800, MUTED, extra='letter-spacing="2"')
    pw, g = 448, 16
    for i, (t, d) in enumerate(STEPS):
        x, y = 40 + i * (pw + g), 204
        card(x, y, pw, 330)
        badge(x + 34, y + 36, i + 1, RED, 20, 20)
        text(x + 66, y + 44, t, 21, 800, INK)
        cx, cy, cw, ch = x + 120, y + 128, 210, 84
        mini_cell(cx, cy, cw, ch, [0, 1, 2, 3][i])
        if i == 0:
            a(f'<path d="M{cx-10},{cy-26} Q{cx+cw/2},{cy-44} {cx+cw+10},{cy-26} L{cx+cw+10},{cy-4} L{cx-10},{cy-4} Z" fill="#a3e635" fill-opacity="0.25"/>')
            for (vx, vy, r) in ((cx + 40, cy - 52, 12), (cx + 120, cy - 34, 10), (cx + 180, cy - 64, 9)):
                virus(vx, vy, r, RED)
            for k in range(5):
                a(f'<circle cx="{cx-60+k*16}" cy="{cy-70+k*9}" r="{4-k*0.5:.1f}" fill="{BLUE}" fill-opacity="0.35"/>')
        elif i == 1:
            virus(cx + cw / 2, cy - 22, 16, RED, rot=10)
            a(f'<rect x="{cx+cw/2-12}" y="{cy-6}" width="24" height="12" rx="3" fill="{AMBER}" stroke="{shade(AMBER, .3)}" stroke-width="1.5"/>')
            text(cx + cw + 16, cy + 2, "recetor", 14, 700, shade(AMBER, .3))
        elif i == 2:
            for k in range(9):
                virus(cx + 34 + (k % 5) * 34, cy + 22 + (k // 5) * 40 + (k % 2) * 6, 7, RED)
        else:
            for (vx, vy) in ((cx + 50, cy - 20), (cx + 110, cy - 40), (cx + 170, cy - 16), (cx - 26, cy + 30), (cx + cw + 26, cy + 36)):
                virus(vx, vy, 8, RED)
            arrow(cx - 6, cy + 20, cx - 44, cy + 46, RED, 2.2)
            arrow(cx + cw + 6, cy + 20, cx + cw + 44, cy + 46, RED, 2.2)
        para(x + 28, y + 258, d, pw - 56, 15.5, 500, INK, 1.35)
    for i in range(3):
        x = 40 + i * (pw + g) + pw
        arrow(x - 10, 374, x + g + 10, 374, MUTED, 2.5)
    # três inimigos
    text(40, 574, "TRÊS INIMIGOS, TRÊS ESTILOS DE ATAQUE", 15, 800, MUTED, extra='letter-spacing="2"')
    ew, g = 600, 20
    for i, (name, c, fam, inc, inc_d, style_, bl) in enumerate(ENEMIES):
        x, y = 40 + i * (ew + g), 590
        card(x, y, ew, 420, c, band=10)
        virus(x + 66, y + 82, 30, c, face=True, rot=i * 12)
        text(x + 126, y + 74, name, 28, 800, c)
        para(x + 126, y + 102, fam, ew - 150, 15, 500, MUTED, 1.3)
        rect(x + 24, y + 150, ew - 48, 76, tint(c, .9), None, 0, 12)
        text(x + 44, y + 182, "Incubação", 15, 700, MUTED)
        text(x + 44, y + 212, inc, 24, 800, INK)
        text(x + ew - 44, y + 182, "mediana", 13, 600, MUTED, "end")
        text(x + ew - 44, y + 208, inc_d, 15, 600, INK, "end")
        yy = para(x + 24, y + 258, style_, ew - 48, 17, 700, INK, 1.3)
        bullets(x + 28, yy + 14, bl, ew - 56, 15.5, INK, c, gap=8)
    footer(1, "Incubação = tempo entre a infeção e os primeiros sintomas. Fontes: Lessler et al. 2009; Wu et al. 2022; Sette e Crotty 2021")
    end(path)
