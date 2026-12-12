"""Redes elétricas: cores com significado e pequenos blocos de página."""
from nucleo.paleta import (INK, MUTED, LINE, RED, ORANGE, AMBER, BLUE, GREEN, TEAL, PURPLE,
                           INDIGO, VIOLET, OCHRE, TURQUOISE, PINK, SLATE, BROWN)
from nucleo.svg import a, text, para, rect, badge, T, tw
from ilustracoes.biologia import tint, shade

# cores com significado neste guia: um nível de tensão = uma cor
MAT, AT, MT, BT = RED, ORANGE, OCHRE, GREEN      # muito alta, alta, média e baixa tensão
GEN = AMBER                                      # produção
ACC, DCC = INDIGO, TEAL                          # corrente alternada e contínua
WATER = BLUE                                     # a analogia da água
SKY = "#eaf3ff"


def step(n, x, y, w, title, body, color, size=15):
    """Passo numerado: devolve o y a seguir."""
    badge(x + 20, y + 6, n, color, 18, 19)
    yy = para(x + 52, y + 13, title, w - 52, 18, 800, color, 1.25)
    return para(x + 52, yy + 6, body, w - 52, size, 400, INK, 1.4) + 16


def section(x, y, label, color=MUTED):
    text(x, y, label, 15, 800, color, extra='letter-spacing="2"')


def fact(x, y, w, h, big, small, color, size=34):
    """Cartão de número grande."""
    rect(x, y, w, h, tint(color, .9), None, 0, 14)
    text(x + 20, y + 20 + size, big, size, 800, shade(color, .15))
    para(x + 20, y + 32 + size + 18, small, w - 40, 14, 600, INK, 1.35)


def info(x, y, w, h, color, title, body, size=14.5):
    """Cartão branco com faixa de cor, título e texto. Devolve o y a seguir ao texto."""
    from nucleo.layout import card
    card(x, y, w, h, color)
    yy = para(x + 28, y + 38, title, w - 56, 18.5, 800, color, 1.25)
    return para(x + 28, yy + 8, body, w - 56, size, 400, INK, 1.42)


def analogy(x, y, w, h, body, title="Na analogia da água"):
    """Faixa azul com a analogia da água."""
    rect(x, y, w, h, tint(WATER, .9), None, 0, 14)
    a(f'<path d="M{x+30},{y+22} q-11,15 -11,22 a11,11 0 0 0 22,0 q0,-7 -11,-22 z" fill="{WATER}"/>')
    text(x + 56, y + 34, title.upper(), 12.5, 800, shade(WATER, .2), extra='letter-spacing="1.5"')
    return para(x + 20, y + 70, body, w - 40, 14.5, 600, INK, 1.4)


def cloud_bg(x, y, s=1.0, op=0.9):
    """Nuvem decorativa para os cenários."""
    a(f'<g opacity="{op}" fill="#fff"><ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{34*s:.1f}" ry="{12*s:.1f}"/>'
      f'<ellipse cx="{x-12*s:.1f}" cy="{y-8*s:.1f}" rx="{16*s:.1f}" ry="{12*s:.1f}"/>'
      f'<ellipse cx="{x+10*s:.1f}" cy="{y-11*s:.1f}" rx="{19*s:.1f}" ry="{14*s:.1f}"/></g>')


def ground(x, y, w, h, color="#cfe8c9"):
    """Faixa de chão (verde-claro) que acaba em cantos redondos."""
    a(f'<path d="M{x},{y} H{x+w} V{y+h-18} Q{x+w},{y+h} {x+w-18},{y+h} H{x+18} Q{x},{y+h} {x},{y+h-18} Z" fill="{color}"/>')
    a(f'<rect x="{x}" y="{y}" width="{w}" height="3" fill="{shade(color, .15)}"/>')


def tag_v(cx, cy, label, color, size=14):
    """Etiqueta de tensão, ex.: '400 kV'."""
    from nucleo.svg import pill
    return pill(cx, cy, label, color, "#fff", size, 800, 11)


def clabel(cx, top, h, t, maxw, size=15, color=INK, weight=800, lh=1.25):
    """Texto centrado (horizontal e vertical) numa caixa com topo em top e altura h."""
    from nucleo.svg import wrap
    lines = wrap(t, maxw, size, weight)
    y0 = top + h / 2 - (len(lines) - 1) * size * lh / 2 + size * 0.35
    for i, ln in enumerate(lines):
        text(cx, y0 + i * size * lh, ln, size, weight, color, "middle", raw=True)
