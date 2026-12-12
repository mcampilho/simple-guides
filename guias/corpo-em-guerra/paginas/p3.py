"""Parte 3: a guerra dia a dia (linha do tempo)."""
import math

from nucleo import *
from ilustracoes import *
from ..local import *

X0, DX = 270, 64          # dia 0 e largura de um dia
XM0, XM1 = 1668, 1872     # zona "meses"
YT, YB = 232, 520         # topo e base do gráfico

PHASES = [(0, 2, "Infiltração", RED), (2, 5, "Batalha na fronteira", OCHRE),
          (5, 10, "Contra-ataque", BLUE), (10, 21, "Limpeza e reparação", GREEN)]

# (ícone, rótulo, início, início do pico, fim do pico, fim, cor, nota)
ROWS = [
    ("espirro", "Pode contagiar", 0.7, 1.5, 4, 7, RED, "começa antes dos sintomas"),
    ("garganta", "Garganta irritada", 0.8, 1, 3, 5, PINK, "muitas vezes o primeiro sinal"),
    ("espirro", "Espirros", 1, 1.5, 3, 6, ORANGE, ""),
    ("nariz", "Nariz", 1.5, 2, 5, 10, TEAL, "primeiro a pingar, depois entupido"),
    ("febre", "Febre e arrepios", 1, 1.5, 4, 5, RED, "sobretudo na gripe: 3 a 4 dias"),
    ("dores", "Dores no corpo", 1, 1.5, 4, 6, OCHRE, "e dor de cabeça"),
    ("cansaco", "Cansaço", 1.5, 2, 6, 16, VIOLET, "pode arrastar-se"),
    ("tosse", "Tosse", 2.5, 4, 9, 21, BLUE, ""),
    ("olfato", "Olfato", 3, 4, 10, 21, PURPLE, ""),
]


def xd(d):
    return X0 + d * DX


def bump(d, p, k):
    if d <= 0:
        return 0.0
    return (d / p) ** k * math.exp(k * (1 - d / p))


CURVES = [
    ("Vírus", RED, lambda d: 0.95 * bump(d, 3, 2.5), 0.0, (2.6, -16)),
    ("Tropas inatas", ORANGE, lambda d: 0.78 * bump(d - 0.4, 3.4, 2.2), 0.0, (6.0, -4)),
    ("Células T", BLUE, lambda d: 0.72 * bump(d, 8.5, 6) + (0.1 if d > 12 else 0.1 * max(0, d - 8) / 4), 0.1, (9.2, -14)),
    ("Anticorpos", GREEN, lambda d: 0.9 / (1 + math.exp(-(d - 9) / 1.6)) * (1 - 0.008 * max(0, d - 16)), 0.55, (15.5, -14)),
]


def ypos(v):
    return YB - v * (YB - YT)


def build(path):
    begin()
    header(3, "A guerra dia a dia", "A linha do tempo de uma infeção típica: quem combate, quando, e o que a pessoa sente", INDIGO)
    # fases
    for (d0, d1, name, c) in PHASES:
        rect(xd(d0) + 2, 160, (d1 - d0) * DX - 4, 34, tint(c, .85), None, 0, 10)
        text((xd(d0) + xd(d1)) / 2, 183, name, 14 if d1 - d0 > 2 else 13, 800, shade(c, .15), "middle")
        a(f'<line x1="{xd(d0)}" y1="198" x2="{xd(d0)}" y2="{YB}" stroke="{LINE}" stroke-width="1.5" stroke-dasharray="4 5"/>')
    rect(XM0, 160, XM1 - XM0, 34, tint(BROWN, .85), None, 0, 10)
    text((XM0 + XM1) / 2, 183, "Memória", 14, 800, shade(BROWN, .1), "middle")
    # eixos
    line(X0, YB, xd(21) + 20, YB, MUTED, 2)
    line(XM0 - 6, YB, XM1, YB, MUTED, 2)
    for k in (-1, 1):
        a(f'<line x1="{(xd(21)+XM0)/2 + k*6 - 6:.0f}" y1="{YB+10}" x2="{(xd(21)+XM0)/2 + k*6 + 6:.0f}" y2="{YB-10}" stroke="{MUTED}" stroke-width="2"/>')
    for d in range(0, 22):
        if d % 2 == 0 or d == 21:
            text(xd(d), YB + 26, str(d), 14, 700 if d % 7 == 0 else 500, MUTED, "middle", raw=True)
        a(f'<line x1="{xd(d)}" y1="{YB}" x2="{xd(d)}" y2="{YB+6}" stroke="{MUTED}" stroke-width="1.5"/>')
    text((XM0 + XM1) / 2, YB + 26, "meses depois", 14, 700, MUTED, "middle")
    text(40, YB + 26, "Dias desde a infeção", 15, 800, INK)
    text(40, 236, "Quem combate", 18, 800, INK)
    para(40, 262, "Intensidade relativa, em esquema", 200, 14, 500, MUTED, 1.3)
    # curvas e legenda
    for i, (name, c, *_r) in enumerate(CURVES):
        ly = 322 + i * 34
        a(f'<line x1="42" y1="{ly-5}" x2="74" y2="{ly-5}" stroke="{c}" stroke-width="4" stroke-linecap="round"/>')
        text(86, ly, name, 16, 800, c)
    for (name, c, f, mem, (ld, dy)) in CURVES:
        pts = [(xd(i / 10), ypos(f(i / 10))) for i in range(0, 214)]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        a(f'<path d="{d} L{xd(21.3):.1f},{YB} L{xd(0)},{YB} Z" fill="{c}" fill-opacity="0.08"/>')
        a(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="3.5" stroke-linejoin="round"/>')
        if mem:
            a(f'<path d="M{XM0},{ypos(mem):.1f} C{XM0+80},{ypos(mem):.1f} {XM1-80},{ypos(mem*0.8):.1f} {XM1},{ypos(mem*0.8):.1f}" fill="none" stroke="{c}" stroke-width="3.5"/>')
    text(XM0 + 10, ypos(0.55) - 14, "anticorpos de reserva", 13, 700, GREEN)
    text(XM0 + 10, ypos(0.1) - 12, "células de memória", 13, 700, BLUE)
    # sintomas
    y0, rh = 586, 32
    text(40, y0 - 14, "O que a pessoa sente", 18, 800, INK)
    rect(X0 - 6, y0 - 2, xd(21) - X0 + 12, rh * len(ROWS) + 4, "#fff", LINE, 1.5, 8)
    for i, (icon, label, s0, p0, p1, s1, c, note) in enumerate(ROWS):
        y = y0 + i * rh
        if i % 2:
            a(f'<rect x="{X0-4}" y="{y}" width="{xd(21)-X0+8}" height="{rh}" fill="{LINE}" fill-opacity="0.35"/>')
        sym(icon, 58, y + rh / 2, 0.62, c)
        text(82, y + rh / 2 + 5, label, 15, 700, INK)
        rect(xd(s0), y + 8, (s1 - s0) * DX, rh - 16, c, None, 0, 8, op=0.25)
        rect(xd(p0), y + 8, (p1 - p0) * DX, rh - 16, c, None, 0, 8)
        if note:
            text(xd(s1) + 10, y + rh / 2 + 5, note, 13.5, 600, MUTED, style="italic")
    # tosse e olfato continuam
    yt = y0 + 7 * rh + rh / 2
    arrow(xd(21), yt, XM0 - 8, yt, BLUE, 2.5)
    text(XM0, yt + 5, "dura em média 17,8 dias", 13.5, 700, BLUE)
    yo = y0 + 8 * rh + rh / 2
    a(f'<line x1="{xd(21)}" y1="{yo}" x2="{XM0-8}" y2="{yo}" stroke="{PURPLE}" stroke-width="2.5" stroke-dasharray="5 4"/>')
    text(XM0, yo + 5, "sobretudo COVID-19", 13.5, 700, PURPLE)
    # notas
    notes = [
        (RED, "Contagioso antes de se sentir doente", "Na gripe, a eliminação de vírus começa cerca de 1 dia antes dos sintomas e atinge o máximo ao 2.º dia."),
        (OCHRE, "Os sintomas são o ruído da batalha", "Febre, dores e muco vêm sobretudo da resposta do próprio corpo, não diretamente do vírus."),
        (BLUE, "Relógios diferentes", "Escala típica da gripe e da constipação. Na COVID-19 tudo começa 1 a 3 dias mais tarde e o pico de vírus surge entre o 5.º e o 6.º dia."),
    ]
    nw = 600
    for i, (c, t, d) in enumerate(notes):
        x = 40 + i * (nw + 20)
        card(x, 896, nw, 128, c)
        text(x + 30, 930, t, 17, 800, c)
        para(x + 30, 958, d, nw - 54, 14.5, 400, INK, 1.38)
    footer(3, "Esquema baseado em médias; cada pessoa e cada vírus têm o seu ritmo. Fontes: Carrat et al. 2008; Eccles 2005; Ebell et al. 2013; Killingley et al. 2022")
    end(path)
