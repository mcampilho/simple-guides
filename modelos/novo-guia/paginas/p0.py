"""Capa."""
from nucleo import *
from nucleo.layout import GUIDE
from ilustracoes import *
from ..local import *


def build(path):
    begin()
    title = T(GUIDE["name"]).split(" · ")[0]
    text(64, 120, "Guia ilustrado", 18, 800, TEAL, extra='letter-spacing="3"')
    text(60, 210, title, 88, 800, INK, raw=True)
    text(64, 262, "Substitua este texto por uma frase que explique o tema do guia", 27, 500, MUTED)
    ty = 560
    track([(30, ty), (1890, ty)], SLATE, 0.8)
    hero_train(420, ty, 3, 1.4)
    card(60, 680, 1800, 300)
    text(100, 740, "Nesta pasta", 26, 800, INK)
    bullets(104, 800, [
        "guia.json: título, línguas, formato e lista de páginas",
        "paginas/: uma função build(path) por página",
        "local.py: cores e desenhos só deste guia",
        "i18n/: traduções (a chave é o texto em português)",
    ], 1700, 20, INK, TEAL, gap=10)
    end(path)
