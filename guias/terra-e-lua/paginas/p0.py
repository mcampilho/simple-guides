"""Capa."""
import math
from nucleo import *
from nucleo.layout import GUIDE
from ilustracoes import *
from ..local import *

PARTS = [(1, "Rotação", "O dia e a noite, e os fusos horários", EARTHC),
         (2, "Translação", "A volta ao Sol e os anos bissextos", ORANGE),
         (3, "Inclinação e estações", "Solstícios, equinócios e o Sol em Lisboa", SUMMER),
         (4, "A face escondida da Lua", "Porque vemos sempre o mesmo lado", MOONC),
         (5, "As fases da Lua", "De Lua Nova a Lua Nova em 29,5 dias", INDIGO),
         (6, "Eclipses", "Do Sol e da Lua: total, anular e parcial", SHADOWC),
         (7, "Números e datas", "Próximos eclipses em Portugal e fontes", TEAL)]
KEY = [("Rotação", "1 dia", EARTHC), ("Translação", "1 ano", ORANGE),
       ("Inclinação do eixo", "23,44°", SUMMER), ("Mês lunar", "29,5 dias", INDIGO)]


def build(path):
    begin()
    a(f'<circle cx="1780" cy="110" r="250" fill="{INDIGO}" fill-opacity="0.05"/>')
    a(f'<circle cx="1590" cy="-40" r="190" fill="{AMBER}" fill-opacity="0.06"/>')
    title = T(GUIDE["name"]).split(" · ")[0]
    text(64, 96, "GUIA ILUSTRADO DE ASTRONOMIA", 16, 800, INDIGO, extra='letter-spacing="3"')
    text(60, 190, title, 88, 800, INK, raw=True)
    text(64, 240, "Como a Terra e a Lua se movem, porque há estações, fases e eclipses", 27, 500, MUTED)
    # cena
    space(40, 276, 1840, 300, seed=42)
    sun(185, 426, 82)
    a(f'<path d="M260 560 Q 700 250 1180 560" fill="none" stroke="#94a3b8" stroke-width="2.2" stroke-dasharray="8 7" opacity="0.8"/>')
    ex, ey = 760, 420
    orbit(ex, ey, 150, 46, "#94a3b8", 1.6, "5 6", 0.7)
    earth(ex, ey, 64, sun_deg=180, tilt=23.44, spin=True)
    moon(ex + 140, ey + 26, 16, sun_deg=180)
    label(ex, 556, "eixo inclinado 23,44°", "#fca5a5", 13.5, 700, "middle")
    # fila de fases
    for k in range(8):
        cx = 1260 + k * 76
        moon_phase(cx, 410, 28, k / 8)
    label(1260 - 28, 470, "as fases da Lua, vistas do hemisfério norte", DIM, 13.5, 700)
    # índice
    text(64, 610, "NESTE GUIA", 15, 800, MUTED, extra='letter-spacing="2"')
    n, g = 7, 14
    cw = (1840 - (n - 1) * g) / n
    for i, (k, t, d, c) in enumerate(PARTS):
        x, y = 40 + i * (cw + g), 626
        card(x, y, cw, 220, c, band=8)
        badge(x + 38, y + 50, k, c, 22, 22)
        yy = para(x + 20, y + 102, t, cw - 34, 18, 800, INK, 1.25)
        para(x + 20, yy + 6, d, cw - 34, 14, 500, MUTED)
    rect(40, 866, 1840, 140, "#fff", LINE, 2, 18)
    text(68, 904, "Os ritmos principais", 20, 800, INK)
    for i, (k, v, c) in enumerate(KEY):
        x = 68 + i * 455
        y = 960
        wk = tw(k, 15, 800) + 26
        rect(x, y - 21, wk, 30, c, None, 0, 15)
        text(x + wk / 2, y - 1, k, 15, 800, "#fff", "middle")
        text(x + wk + 10, y - 1, "= " + T(v), 15.5, 600, INK, raw=True)
    end(path)
