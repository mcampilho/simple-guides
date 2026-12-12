"""Example page: header, cards, icons and footer."""
from core import *
from illustrations import *
from ..local import *


def build(path):
    begin()
    header(1, "First page", "An example with cards, lists, icons and the shared train", BLUE)
    items = [
        ("Cards", BLUE, pc, ["card(x, y, w, h, color) draws the box", "para() wraps text automatically"]),
        ("Icons", ORANGE, phone, ["Icons live in illustrations/", "All take a colour and a scale"]),
        ("Translations", GREEN, server, ["Write the text in English", "Run --collect and translate i18n/pt.json and i18n/es.json"]),
    ]
    for i, (name, color, icon, bl) in enumerate(items):
        x = 60 + i * 610
        card(x, 190, 580, 330, color, band=0)
        icon(x + 70, 280, color, 1.6)
        text(x + 130, 262, name, 26, 800, color)
        bullets(x + 40, 350, bl, 500, 18, INK, color, gap=10)
    ty = 820
    track([(60, ty), (1860, ty)], SLATE, 0.8)
    hero_train(700, ty, 2, 1.0)
    footer(1, "Footnote: one key idea from the page")
    end(path)
