"""Parte 1: rotação (o dia e a noite)."""
import math
from nucleo import *
from ilustracoes import *
from ..local import *


def top_view(cx, cy, r):
    """A Terra vista de cima do Polo Norte, com o Sol à esquerda."""
    cid = "tvclip"
    a(f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>')
    a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#2563eb"/>')
    a(f'<g clip-path="url(#{cid})">')
    for ang, dist, rx, ry in ((200, 0.55, 0.35, 0.2), (320, 0.6, 0.3, 0.22), (80, 0.62, 0.32, 0.18)):
        x = cx + dist * r * math.cos(math.radians(ang)); y = cy + dist * r * math.sin(math.radians(ang))
        a(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx*r:.1f}" ry="{ry*r:.1f}" fill="#22a35a" transform="rotate({ang+90} {x:.1f} {y:.1f})"/>')
    a('</g>')
    for f in (0.33, 0.66):
        a(f'<circle cx="{cx}" cy="{cy}" r="{r*f:.1f}" fill="none" stroke="#bfdbfe" stroke-width="1.2" stroke-dasharray="5 5" opacity="0.6"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="{r*0.2:.1f}" fill="#f1f5f9"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#e11d48"/>')
    from ilustracoes.astronomia import _shade_half
    _shade_half(cx, cy, r, 180, "#020617", 0.62)


def build(path):
    begin()
    header(1, "Rotação: o dia e a noite", "A Terra gira sobre si mesma, de oeste para leste, uma vez por dia", EARTHC)
    # cena principal
    space(40, 160, 1120, 520, seed=3)
    label(70, 200, "VISTA DE CIMA DO POLO NORTE", DIM, 14, 800)
    sun(180, 430, 80)
    label(180, 548, "Sol", "#fde68a", 16, 800, "middle")
    rays(280, 430, 500, 430, 6, 190, "#fde68a", 0.35, 2)
    cx, cy, r = 700, 430, 170
    top_view(cx, cy, r)
    # seta de rotação (anti-horária vista de cima)
    R = r + 34
    a0, a1 = math.radians(50), math.radians(-50)
    x0, y0 = cx + R * math.cos(a0), cy + R * math.sin(a0)
    x1, y1 = cx + R * math.cos(a1), cy + R * math.sin(a1)
    a(f'<path d="M{x0:.1f} {y0:.1f} A{R} {R} 0 0 0 {x1:.1f} {y1:.1f}" fill="none" stroke="#fde68a" stroke-width="3" marker-end="url(#ah-fde68a)"/>')
    label(x1 + 14, y1 - 10, "sentido da rotação", "#fde68a", 13.5, 700, "start")
    # quatro posições ao longo do dia
    marks = [(180, "meio-dia", "o Sol está no ponto mais alto"), (90, "pôr do Sol", "entramos na sombra"),
             (0, "meia-noite", "estamos do lado oposto ao Sol"), (270, "nascer do Sol", "saímos da sombra")]
    for ang, t, sub in marks:
        px, py = cx + r * math.cos(math.radians(ang)), cy + r * math.sin(math.radians(ang))
        a(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="9" fill="#fde68a" stroke="{SPACE}" stroke-width="3"/>')
        if ang == 180:
            continue
        lx = px + (62 if ang == 0 else 0)
        ly = py + (56 if ang == 90 else (-54 if ang == 270 else 0))
        anchor = "start" if ang == 0 else "middle"
        label(lx, ly - 8, t, LIGHT, 16, 800, anchor)
        label(lx, ly + 12, sub, DIM, 13, 600, anchor)
    label(cx - r - 14, cy + 132, "meio-dia", LIGHT, 16, 800, "end")
    label(cx - r - 14, cy + 152, "o Sol está no ponto mais alto", DIM, 13, 600, "end")
    label(cx - 60, cy - 18, "DIA", "#fde68a", 20, 800, "middle")
    label(cx + 70, cy - 18, "NOITE", DIM, 20, 800, "middle")
    para(70, 640, "Metade da Terra está sempre iluminada. A rotação leva-nos do lado do dia para o lado da noite e de volta.", 520, 14.5, 600, LIGHT, 1.4)
    # números
    fx = 1180
    fact(fx, 160, 340, 160, "24 h", "dia solar: de um meio-dia ao seguinte", EARTHC)
    fact(fx + 360, 160, 340, 160, "23 h 56 min", "dia sideral: uma volta completa em relação às estrelas", INDIGO)
    fact(fx, 340, 340, 160, "≈ 1670 km/h", "velocidade de um ponto no equador", ORANGE)
    fact(fx + 360, 340, 340, 160, "≈ 1300 km/h", "velocidade em Lisboa, mais perto do eixo", TEAL)
    card(fx, 520, 700, 160, INDIGO)
    text(fx + 28, 558, "Porque há 4 minutos de diferença?", 18.5, 800, INDIGO)
    para(fx + 28, 586, "Enquanto roda, a Terra também avança na órbita cerca de 1 grau por dia. Para voltar a ter o Sol no mesmo sítio do céu, tem de rodar mais esse grau: uns 4 minutos.", 640, 14.5, 400, INK, 1.42)
    # cartões de baixo
    y = 700
    info(40, y, 600, 320, AMBER, "O Sol não se mexe: somos nós",
         "Como a Terra roda de oeste para leste, o Sol, a Lua e as estrelas parecem nascer a leste e pôr-se a oeste. À noite, as estrelas parecem rodar em torno da Estrela Polar, que fica quase em cima do eixo.")
    # mini céu com rastos de estrelas
    sx, sy = 340, 930
    for k, rr in enumerate((24, 44, 64)):
        a(f'<path d="M{sx+rr} {sy} A{rr} {rr} 0 0 0 {sx-rr*0.5:.1f} {sy-rr*0.87:.1f}" fill="none" stroke="{INDIGO}" stroke-width="2.4" opacity="{0.9-0.2*k}"/>')
    a(f'<circle cx="{sx}" cy="{sy}" r="5" fill="{AMBER}"/>')
    text(sx + 80, sy + 5, "Estrela Polar", 13.5, 700, MUTED)
    info(660, y, 600, 320, TEAL, "Fusos horários",
         "A Terra roda 360° em 24 horas: 15° por hora. Por isso o meio-dia chega mais cedo a leste. O mundo está dividido em fusos de cerca de uma hora: Portugal continental usa UTC+0 no inverno e os Açores UTC−1.")
    for k in range(9):
        xx = 690 + k * 60
        rect(xx, 940, 54, 50, tint(TEAL, .85 - 0.07 * k), None, 0, 6)
        text(xx + 27, 972, f"{k-4:+d}" if k != 4 else "0", 15, 800, shade(TEAL, .3), "middle", raw=True)
    text(690, 1008, "fusos em horas, em relação a UTC", 12.5, 600, MUTED)
    info(1280, y, 600, 320, EARTHC, "Porque não sentimos a Terra a rodar?",
         "A velocidade é constante, sem travagens nem curvas bruscas, e o ar roda connosco. A prova chegou em 1851: o pêndulo de Foucault, em Paris, mudou lentamente de direção ao longo do dia.")
    para(1308, 900, "Os dias estão a ficar um pouco mais longos: as marés provocadas pela Lua travam a rotação, cerca de 1,7 milissegundos por século.", 544, 14.5, 700, INK, 1.42)
    footer(1, "Velocidades aproximadas; Lisboa fica a cerca de 38,7° de latitude.")
    end(path)
