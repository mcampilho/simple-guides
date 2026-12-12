"""Parte 5: a batalha na fronteira (dias 2 a 5)."""
from nucleo import *
from ilustracoes import *
from ..local import *

STEPS = [
    ("A infantaria chega", "Os macrófagos engolem vírus e células mortas. Os neutrófilos saem do sangue aos milhares; muitos morrem no combate e o muco fica mais espesso.", ORANGE),
    ("Forças especiais", "As células NK abatem as células infetadas que esconderam a bandeira de identificação. Sacrifica-se parte da cidade para parar as fábricas de vírus.", VIOLET),
    ("Mensageiros de guerra", "Citocinas como a IL-1, a IL-6 e o TNF alargam os vasos sanguíneos e deixam sair líquido: nariz entupido, muco e garganta inflamada.", OCHRE),
    ("Ordem do cérebro", "As citocinas chegam ao hipotálamo, o termóstato do corpo, que sobe a temperatura: febre e arrepios. As prostaglandinas trazem dores e tiram o apetite.", RED),
]


def build(path):
    begin()
    header(5, "A batalha na fronteira", "As tropas de fronteira entram em combate e o corpo inteiro sente o barulho da guerra", OCHRE)
    day_badge("Dias 2 a 5", "Batalha na fronteira", OCHRE)
    region(40, 160, 1110, 650, "#fff", LINE)
    text(68, 198, "A FRENTE DE BATALHA", 14, 800, MUTED, extra='letter-spacing="2"')
    ex, ey, n, cw = 80, 480, 10, 103
    epithelium(ex, ey, n * cw, 130, n, infected=(4, 7), dead=(2, 5))
    # macrófago a comer um vírus
    soldier("macrofago", 200, 380, 36, look=1)
    virus(250, 404, 12, RED, op=0.85)
    text(200, 312, "macrófago", 15, 800, ORANGE, "middle")
    # vírus soltos
    for (x, y, r) in ((320, 250, 14), (700, 400, 11), (640, 290, 16), (980, 410, 12)):
        virus(x, y, r, RED, face=r >= 14)
    # neutrófilos a sair do sangue
    vy = 690
    a(f'<rect x="60" y="{vy}" width="1070" height="86" rx="43" fill="{RED}" fill-opacity="0.1" stroke="{RED}" stroke-opacity="0.4" stroke-width="2.5"/>')
    for k in range(6):
        a(f'<ellipse cx="{110 + k * 170}" cy="{vy + 43}" rx="15" ry="9" fill="{RED}" fill-opacity="0.35"/>')
    text(1110, vy + 50, "vaso dilatado", 14, 700, RED, "end", "italic")
    for (x, y) in ((320, vy + 42), (400, vy + 40), (480, vy + 44)):
        soldier("neutrofilo", x, y, 20, look=1)
    soldier("neutrofilo", 350, 390, 22)
    soldier("neutrofilo", 430, 352, 22)
    arrow(400, vy - 6, 400, ey + 140, OCHRE, 2.5)
    text(420, 668, "neutrófilos", 15, 800, OCHRE)
    # NK contra uma célula infetada
    nk_x = ex + 4 * cw + cw / 2
    soldier("nk", nk_x, 372, 30)
    crosshair(nk_x, ey + 60, 18, VIOLET)
    line(nk_x, 404, nk_x, ey + 38, VIOLET, 2.5, dash="5 4")
    text(nk_x, 318, "célula NK", 15, 800, VIOLET, "middle")
    # citocinas para o cérebro
    bx, by = 1000, 236
    rect(bx - 90, by - 50, 180, 100, tint(RED, .9), RED, 2, 14)
    sym("febre", bx - 50, by, 1.2, RED)
    text(bx - 20, by - 6, "hipotálamo", 15, 800, RED)
    text(bx - 20, by + 16, "o termóstato", 13, 600, MUTED)
    for k in range(8):
        t = k / 7
        x = 780 + t * 160 + (12 if k % 2 else -8)
        y = 450 - t * 160
        a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{OCHRE}" fill-opacity="{0.4 + 0.07 * k:.2f}"/>')
    text(838, 432, "citocinas", 15, 800, OCHRE)
    y = 178
    for i, (t, d, c) in enumerate(STEPS):
        y = step(i + 1, 1180, y, 700, t, d, c, 15.5)
    card(1180, 640, 700, 170, OCHRE)
    text(1210, 678, "Os sintomas não são o vírus a ganhar", 18, 800, OCHRE)
    para(1210, 708, "Febre, dores e muco são as defesas em ação. Descanso e líquidos ajudam as tropas; os medicamentos para a febre aliviam o mal-estar, mas não eliminam o vírus.", 650, 15.5, 400, INK, 1.4)
    feel_panel(40, 832, 1840, 192, [
        ("febre", "Febre e arrepios", 3),
        ("dores", "Dores musculares", 3),
        ("cabeca", "Dor de cabeça", 2),
        ("nariz", "Nariz entupido e muco", 3),
        ("garganta", "Garganta inflamada", 2),
        ("apetite", "Pouco apetite", 2),
        ("cansaco", "Cansaço e sono", 3),
    ], OCHRE, note="Pico dos sintomas: dias 2 a 3 na constipação e na gripe. Na COVID-19 chega um pouco mais tarde.")
    footer(5, "A febre na gripe dura em geral 3 a 4 dias. Fontes: Eccles 2005; Iwasaki e Pillai 2014; Carrat et al. 2008")
    end(path)
