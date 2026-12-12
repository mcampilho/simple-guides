"""Parte 2: translação (o ano)."""
import math
from nucleo import *
from ilustracoes import *
from ..local import *


def build(path):
    begin()
    header(2, "Translação: o ano", "A Terra dá uma volta ao Sol a cada 365 dias e um quarto", EARTHC)
    space(40, 160, 1120, 660, seed=7)
    label(70, 200, "VISTA DE CIMA DO POLO NORTE · DISTÂNCIAS FORA DE ESCALA", DIM, 14, 800)
    cx, cy, rx, ry = 600, 470, 410, 210
    sx = cx - 60          # Sol ligeiramente fora do centro (exagerado)
    orbit(cx, cy, rx, ry, "#94a3b8", 2.2, "8 7", 0.85)
    sun(sx, cy, 62)
    label(sx, cy + 98, "Sol", "#fde68a", 16, 800, "middle")
    # sentido da translação (anti-horário visto de cima)
    for ang in (125, 305):
        t0, t1 = math.radians(ang), math.radians(ang - 22)
        x0, y0 = cx + (rx + 26) * math.cos(t0), cy + (ry + 26) * math.sin(t0)
        x1, y1 = cx + (rx + 26) * math.cos(t1), cy + (ry + 26) * math.sin(t1)
        a(f'<path d="M{x0:.1f} {y0:.1f} A{rx+26} {ry+26} 0 0 0 {x1:.1f} {y1:.1f}" fill="none" stroke="#fde68a" stroke-width="3" marker-end="url(#ah-fde68a)"/>')
    # posições da Terra
    pts = [(180, "início de janeiro", "periélio: 147,1 milhões de km"),
           (0, "início de julho", "afélio: 152,1 milhões de km"),
           (90, "abril", ""), (270, "outubro", "")]
    for ang, t, sub in pts:
        ex, ey = cx + rx * math.cos(math.radians(ang)), cy + ry * math.sin(math.radians(ang))
        sdeg = math.degrees(math.atan2(cy - ey, sx - ex))
        earth(ex, ey, 30, sun_deg=sdeg, axis=False, equator=False)
        if ang == 180:
            label(ex + 4, ey - 66, t, LIGHT, 16, 800, "middle"); label(ex + 4, ey - 46, sub, "#fde68a", 13.5, 700, "middle")
        elif ang == 0:
            label(ex - 4, ey - 66, t, LIGHT, 16, 800, "middle"); label(ex - 4, ey - 46, sub, "#fde68a", 13.5, 700, "middle")
        elif ang == 90:
            label(ex, ey + 56, t, DIM, 15, 700, "middle")
        else:
            label(ex, ey - 46, t, DIM, 15, 700, "middle")
    # linhas de distância
    line(sx - 70, cy, cx - rx + 34, cy, "#fde68a", 1.6, "4 5")
    line(sx + 70, cy, cx + rx - 34, cy, "#fde68a", 1.6, "4 5")
    para(70, 772, "Na realidade a órbita é quase um círculo: a distância ao Sol varia só 3%. Aqui a diferença está exagerada para se ver.", 1040, 14.5, 600, LIGHT, 1.4)
    # números
    fx = 1180
    fact(fx, 160, 340, 140, "365,2422 dias", "um ano: uma volta completa em relação às estações", EARTHC, 30)
    fact(fx + 360, 160, 340, 140, "≈ 107 000 km/h", "velocidade média na órbita: cerca de 30 km por segundo", ORANGE, 30)
    fact(fx, 320, 340, 140, "149,6 milhões km", "distância média ao Sol: 1 unidade astronómica (UA)", AMBER, 30)
    fact(fx + 360, 320, 340, 140, "8 min 20 s", "o tempo que a luz do Sol demora a chegar cá", INDIGO, 30)
    card(fx, 480, 700, 340, TEAL)
    text(fx + 28, 518, "Porque há anos bissextos?", 18.5, 800, TEAL)
    yy = para(fx + 28, 546, "O ano não tem um número inteiro de dias: sobram quase 6 horas. A cada 4 anos juntam-se num dia extra, 29 de fevereiro.", 644, 14.5, 400, INK, 1.42)
    yy = para(fx + 28, yy + 8, "Mas 6 horas é um pouco demais (sobram 5 h 49 min). Por isso os anos que fecham o século só são bissextos se forem divisíveis por 400: 2000 foi, 2100 não será.", 644, 14.5, 400, INK, 1.42)
    # tira de anos
    yrs = [(2024, True), (2025, False), (2026, False), (2027, False), (2028, True), (2100, False)]
    for k, (yr, leap) in enumerate(yrs):
        xx = fx + 28 + k * 108
        rect(xx, 744, 98, 46, TEAL if leap else tint(TEAL, .86), None, 0, 8)
        text(xx + 49, 774, str(yr), 16, 800, "#fff" if leap else shade(TEAL, .3), "middle", raw=True)
    # cartões de baixo
    y = 840
    info(40, y, 600, 180, BLUE, "Mais perto do Sol em janeiro",
         "Curiosamente, a Terra está mais perto do Sol no inverno do hemisfério norte e mais longe no verão. A distância muda tão pouco que quase não aquece nem arrefece o planeta.")
    info(660, y, 600, 180, VIOLET, "O céu noturno muda com o ano",
         "À noite olhamos para o lado oposto ao Sol. Como a Terra avança na órbita, esse lado aponta para estrelas diferentes ao longo do ano: Órion é uma constelação de inverno e o Escorpião de verão.")
    info(1280, y, 600, 180, ORANGE, "Rápida, mas não a sentimos",
         "Em cada segundo a Terra avança cerca de 30 km. Uma volta completa tem cerca de 940 milhões de km. A órbita é tão grande que, num dia, a trajetória é quase uma linha reta.")
    footer(2, "Valores médios. A Terra é mais rápida no periélio (30,3 km/s) e mais lenta no afélio (29,3 km/s).")
    end(path)
