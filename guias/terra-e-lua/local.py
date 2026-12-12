"""A Terra e a Lua: cores com significado e pequenos blocos de página."""
from nucleo.paleta import (INK, MUTED, LINE, RED, ORANGE, AMBER, BLUE, GREEN, TEAL, PURPLE,
                           INDIGO, VIOLET, OCHRE, TURQUOISE, PINK, SLATE, BROWN)
from nucleo.svg import a, text, para, rect, badge, T, tw
from ilustracoes.biologia import tint, shade

# cores com significado neste guia
SUNC, EARTHC, MOONC, SHADOWC = AMBER, BLUE, SLATE, INDIGO
SPRING, SUMMER, AUTUMN, WINTER = GREEN, ORANGE, OCHRE, TEAL
LIGHT = "#e2e8f0"       # texto sobre o céu escuro
DIM = "#94a3b8"


def step(n, x, y, w, title, body, color, size=15.5):
    """Passo numerado: devolve o y a seguir."""
    badge(x + 20, y + 6, n, color, 18, 19)
    yy = para(x + 52, y + 13, title, w - 52, 18.5, 800, color, 1.25)
    return para(x + 52, yy + 6, body, w - 52, size, 400, INK, 1.4) + 16


def section(x, y, label, color=MUTED):
    text(x, y, label, 15, 800, color, extra='letter-spacing="2"')


def fact(x, y, w, h, big, small, color, size=34):
    """Cartão de número grande."""
    rect(x, y, w, h, tint(color, .9), None, 0, 14)
    text(x + 20, y + 20 + size, big, size, 800, shade(color, .15))
    para(x + 20, y + 32 + size + 18, small, w - 40, 14, 600, INK, 1.35)


def info(x, y, w, h, color, title, body, size=14.5):
    """Cartão branco com faixa de cor, título e texto."""
    from nucleo.layout import card
    card(x, y, w, h, color)
    text(x + 28, y + 38, title, 18.5, 800, color)
    return para(x + 28, y + 66, body, w - 56, size, 400, INK, 1.42)


def label(x, y, t, color=LIGHT, size=14, weight=700, anchor="start"):
    """Texto curto sobre o céu escuro."""
    text(x, y, t, size, weight, color, anchor)
