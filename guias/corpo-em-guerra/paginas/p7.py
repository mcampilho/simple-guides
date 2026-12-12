"""Parte 7: vitória e memória."""
import math

from nucleo import *
from ilustracoes import *
from ..local import *

COLS = [
    ("Cessar-fogo", GREEN,
     "Comandos CD8 e anticorpos limpam os últimos focos. Depois, a maior parte das tropas é desmobilizada e morre de forma programada, para não causar mais estragos."),
    ("Reconstrução", TEAL,
     "O revestimento do nariz e dos brônquios regenera-se e os cílios voltam a crescer. Enquanto isso, a tosse pode continuar: em média dura 17,8 dias, bem mais do que se espera."),
    ("Veteranos de guarda", BROWN,
     "Ficam células de memória B e T. Na COVID-19, aos 6 meses quase todos tinham células B de memória, cerca de 90% células CD4 de memória e cerca de 70% células CD8."),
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
    text(x + 30, y + 40, "Porque é que a segunda vez é diferente", 19, 800, INK)
    text(x + 30, y + 66, "Anticorpos contra o mesmo inimigo, em esquema", 14.5, 500, MUTED)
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
    text(px1, py0 + 44, "dias depois do contacto", 13, 700, MUTED, "end")
    first = [(X(d / 10), Y(0.45 / (1 + math.exp(-(d / 10 - 11) / 1.8)))) for d in range(0, 211)]
    second = [(X(d / 10), Y(0.06 + 0.9 / (1 + math.exp(-(d / 10 - 4.5) / 1.0)))) for d in range(0, 211)]
    for pts, c, lab, (lx, ly) in ((first, SLATE, "1.ª infeção: lenta e baixa", (X(12.5), Y(0.42) - 16)),
                                  (second, GREEN, "Reencontro: rápida e forte", (X(8.5), Y(0.95) - 6))):
        a(f'<path d="M' + " L".join(f"{p:.1f},{q:.1f}" for p, q in pts) + f'" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>')
        text(lx, ly, lab, 15, 800, c)
    text(px0 + 14, Y(0.2), "já há memória", 13, 700, GREEN)


def build(path):
    begin()
    header(7, "Vitória e memória", "O inimigo é derrotado, a cidade é reconstruída e ficam veteranos de guarda", GREEN)
    day_badge("Dias 10 a 21", "e meses depois", GREEN)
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
        ("tosse", "Tosse residual", 2),
        ("cansaco", "Algum cansaço", 1),
        ("olfato", "Olfato a voltar (COVID-19)", 1),
        ("ok", "De volta ao normal", 0),
    ], GREEN)
    card(1124, 778, 756, 246, RED)
    text(1154, 816, "Então porque voltamos a adoecer?", 18, 800, RED)
    bullets(1158, 850, [
        "Há mais de cem tipos de rinovírus: cada constipação pode ser um inimigo novo.",
        "A gripe e o SARS-CoV-2 mudam de disfarce (novas estirpes e variantes).",
        "Os anticorpos nas mucosas (IgA) descem mais depressa do que os do sangue.",
        "Mesmo quando não evita a infeção, a memória tende a tornar a doença mais ligeira.",
    ], 700, 15, INK, RED, gap=8)
    footer(7, "Fontes: Ebell et al. 2013; Sette e Crotty 2021; Killingley et al. 2022")
    end(path)
