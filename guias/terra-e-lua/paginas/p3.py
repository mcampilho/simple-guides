"""Parte 3: inclinação do eixo e estações do ano."""
import math
from nucleo import *
from ilustracoes import *
from ..local import *

TILT = 23.44


def sun_patch(x, y, w, h, ang, color, title, sub):
    """Raios a chegar ao chão com um certo ângulo: mais inclinados, mais espalhados."""
    rect(x, y, w, h, tint(color, .9), None, 0, 14)
    text(x + 20, y + 34, title, 17, 800, shade(color, .2))
    text(x + 20, y + 56, sub, 13.5, 600, MUTED)
    gy = y + h - 40
    a(f'<rect x="{x+16}" y="{gy}" width="{w-32}" height="22" rx="4" fill="#a3e635" opacity="0.55"/>')
    t = math.radians(ang)
    beam = 64                       # largura do feixe, sempre igual
    foot = beam / math.sin(t)       # a mesma luz espalha-se por mais chão
    cx = x + w / 2
    L = 95
    dx, dy = -math.cos(t) * L, -math.sin(t) * L
    x0, x1 = cx - foot / 2, cx + foot / 2
    a(f'<polygon points="{x0:.1f},{gy} {x1:.1f},{gy} {x1+dx:.1f},{gy+dy:.1f} {x0+dx:.1f},{gy+dy:.1f}" fill="#fde68a" opacity="0.75"/>')
    for k in range(4):
        f = (k + 0.5) / 4
        xs = x0 + f * foot
        a(f'<line x1="{xs+dx:.1f}" y1="{gy+dy:.1f}" x2="{xs:.1f}" y2="{gy}" stroke="{AMBER}" stroke-width="2.2" marker-end="url(#ah-{AMBER.strip("#")})"/>')
    a(f'<rect x="{x0:.1f}" y="{gy}" width="{foot:.1f}" height="6" fill="{AMBER}"/>')
    text(x1 + 12, gy - 10, f"{ang}°", 22, 800, shade(color, .2), raw=True)


def build(path):
    begin()
    add_marker(AMBER)
    header(3, "Inclinação e estações do ano", "O eixo da Terra está inclinado 23,44° e aponta sempre para o mesmo lado do espaço", SUMMER)
    space(40, 160, 1840, 500, seed=11)
    label(70, 200, "A ÓRBITA VISTA DE LADO, UM POUCO DE CIMA · HEMISFÉRIO NORTE", DIM, 14, 800)
    cx, cy, rx, ry = 960, 420, 640, 150
    orbit(cx, cy, rx, ry, "#94a3b8", 2.2, "8 7", 0.85)
    sun(cx, cy, 64)
    pos = [(180, "21 de junho", "Solstício de junho", "verão no norte, inverno no sul", SUMMER),
           (90, "22-23 de setembro", "Equinócio de setembro", "outono no norte, primavera no sul", AUTUMN),
           (0, "21 de dezembro", "Solstício de dezembro", "inverno no norte, verão no sul", WINTER),
           (270, "20 de março", "Equinócio de março", "primavera no norte, outono no sul", SPRING)]
    for ang, date, name, sub, col in pos:
        ex, ey = cx + rx * math.cos(math.radians(ang)), cy + ry * math.sin(math.radians(ang))
        sdeg = math.degrees(math.atan2(cy - ey, cx - ex))
        if ang in (90, 270):
            # nos equinócios vemos a Terra de frente para o Sol (março) ou de costas (setembro)
            earth(ex, ey, 44, tilt=TILT, night=False)
            if ang == 90:
                a(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="44" fill="#020617" opacity="0.55"/>')
        else:
            earth(ex, ey, 44, sun_deg=sdeg, tilt=TILT, spin=False)
        if ang in (180, 0):
            lx = ex + (0 if ang == 180 else 0)
            label(lx, ey + 96, name, tint(col, .35), 17, 800, "middle")
            label(lx, ey + 118, date, LIGHT, 14, 700, "middle")
            label(lx, ey + 138, sub, DIM, 13, 600, "middle")
        elif ang == 90:
            label(ex + 70, ey + 42, name, tint(col, .35), 17, 800)
            label(ex + 70, ey + 64, date + " · " + sub, DIM, 13, 600)
        else:
            label(ex + 70, ey - 40, name, tint(col, .35), 17, 800)
            label(ex + 70, ey - 18, date + " · " + sub, DIM, 13, 600)
    # setas: o eixo aponta sempre para a Estrela Polar
    label(1610, 230, "o eixo aponta sempre", "#fca5a5", 14, 700)
    label(1610, 250, "para a Estrela Polar", "#fca5a5", 14, 700)
    para(70, 610, "Em junho é o polo norte que está virado para o Sol; em dezembro é o polo sul. Nos equinócios nenhum dos polos está virado para o Sol.", 760, 14.5, 600, LIGHT, 1.4)
    # baixo: o Sol em Lisboa
    y = 680
    card(40, y, 1000, 340, SUMMER)
    text(68, y + 38, "O Sol ao meio-dia em Lisboa", 18.5, 800, SUMMER)
    para(68, y + 64, "Quanto mais alto está o Sol, mais concentrada chega a luz e mais tempo fica no céu. É isso que aquece o verão.", 940, 14.5, 400, INK, 1.4)
    sun_patch(68, y + 110, 300, 210, 75, SUMMER, "Junho", "dia com 14 h 50 min")
    sun_patch(388, y + 110, 300, 210, 51, SPRING, "Equinócios", "dia com cerca de 12 h")
    sun_patch(708, y + 110, 300, 210, 28, WINTER, "Dezembro", "dia com 9 h 30 min")
    # cartões à direita
    info(1060, y, 400, 340, RED, "Não é a distância",
         "Se as estações viessem da distância ao Sol, seriam iguais nos dois hemisférios. Não são: quando é verão em Lisboa, é inverno em Buenos Aires. E a Terra até está mais perto do Sol em janeiro.")
    for k, (city, season, col) in enumerate((("Lisboa em julho", "verão", SUMMER), ("Buenos Aires em julho", "inverno", WINTER))):
        yy = y + 250 + k * 40
        rect(1088, yy, 344, 32, tint(col, .88), None, 0, 8)
        text(1100, yy + 22, city, 14, 700, INK)
        text(1420, yy + 22, season, 14, 800, shade(col, .2), "end")
    card(1480, y, 400, 340, TEAL)
    text(1508, y + 38, "Linhas marcadas pela inclinação", 18.5, 800, TEAL)
    yy = y + 76
    for big, t in (("23,44°", "Trópicos de Câncer e de Capricórnio: só entre eles o Sol pode ficar mesmo a pique."),
                   ("66,56°", "Círculos polares: para lá deles há dias em que o Sol não se põe, e outros em que não nasce.")):
        text(1508, yy + 8, big, 26, 800, shade(TEAL, .15))
        yy = para(1508, yy + 34, t, 344, 14.5, 400, INK, 1.4) + 22
    footer(3, "Valores para Lisboa (38,7° N), arredondados. As datas dos solstícios e equinócios variam um dia de ano para ano.")
    end(path)
