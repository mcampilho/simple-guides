"""Parte 2: o exército do corpo."""
from nucleo import *
from ilustracoes import *
from ..local import *

INNATE_UNITS = [
    ("barreiras", "Muco e cílios", "Muralhas e fossos", SLATE,
     "O muco cola os invasores e os cílios varrem-no para fora, como uma passadeira rolante."),
    ("sirene", "Interferões", "A sirene de alarme", PINK,
     "Sinais lançados pelas células infetadas: as vizinhas erguem escudos antivirais e chegam reforços."),
    ("macrofago", "Macrófagos", "Infantaria pesada", ORANGE,
     "Engolem vírus e restos de células e chamam mais tropas com mensageiros químicos (citocinas)."),
    ("neutrofilo", "Neutrófilos", "Tropas de choque", OCHRE,
     "Chegam do sangue aos milhares, lutam e morrem depressa. Fazem parte do muco espesso."),
    ("nk", "Células NK", "Forças especiais", VIOLET,
     "Abatem células infetadas que esconderam a sua bandeira de identificação."),
    ("dendritica", "Células dendríticas", "Batedores", TEAL,
     "Capturam pedaços do inimigo e levam-nos ao quartel-general para treinar a elite."),
]
ADAPT_UNITS = [
    ("t4", "Células T CD4", "Generais", INDIGO,
     "Coordenam a guerra: ativam os comandos CD8 e ajudam as células B a fabricar anticorpos."),
    ("t8", "Células T CD8", "Comandos", BLUE,
     "Procuram as células infetadas e destroem-nas, travando as fábricas de vírus."),
    ("plasmocito", "Células B e plasmócitos", "Fábricas de armamento", GREEN,
     "As células B escolhidas transformam-se em plasmócitos, que disparam anticorpos sem parar."),
    ("anticorpo", "Anticorpos", "Mísseis teleguiados", TURQUOISE,
     "Agarram-se às espículas do vírus, impedem-no de entrar nas células e marcam-no para destruição."),
    ("memoria", "Células de memória", "Veteranos", BROWN,
     "Ficam de guarda meses ou anos. Se o mesmo inimigo voltar, reagem muito mais depressa."),
    ("info", "Uma chave por fechadura", "Como a elite reconhece o inimigo", INDIGO,
     "Cada célula T ou B tem um recetor diferente. Só as poucas que encaixam no inimigo são escolhidas e clonadas aos milhares."),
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
    header(2, "O exército do corpo", "Duas linhas de defesa: as tropas de fronteira chegam já, a elite demora mas é certeira", ORANGE)
    cols = [(40, INNATE, "IMUNIDADE INATA · TROPAS DE FRONTEIRA",
             "Sempre de serviço. Reagem em minutos a horas, contra qualquer invasor, mas não o conhecem em pormenor.", INNATE_UNITS),
            (970, ADAPT, "IMUNIDADE ADAPTATIVA · TROPAS DE ELITE",
             "Treinadas para este inimigo em concreto. Da primeira vez demoram 6 a 10 dias a mobilizar, mas guardam memória.", ADAPT_UNITS)]
    for (x0, c, title, sub, units) in cols:
        region(x0, 160, 910, 862, tint(c, .94), tint(c, .6))
        text(x0 + 28, 200, title, 17, 800, c, extra='letter-spacing="1.5"')
        para(x0 + 28, 230, sub, 850, 16, 500, INK, 1.35)
        uw, uh = 427, 236
        for i, u in enumerate(units):
            ux = x0 + 20 + (i % 2) * (uw + 16)
            uy = 282 + (i // 2) * (uh + 12)
            unit(u[0], ux, uy, uw, uh, *u[1:])
    footer(2, "Analogia simplificada: o sistema imunitário real tem muitos mais tipos de células. Fontes: Iwasaki e Pillai 2014; Sette e Crotty 2021")
    end(path)
