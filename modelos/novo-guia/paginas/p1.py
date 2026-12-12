"""Página de exemplo: cabeçalho, cartões, ícones e rodapé."""
from nucleo import *
from ilustracoes import *
from ..local import *


def build(path):
    begin()
    header(1, "Primeira página", "Um exemplo com cartões, listas, ícones e o comboio partilhado", BLUE)
    items = [
        ("Cartões", BLUE, pc, ["card(x, y, w, h, cor) desenha a caixa", "para() quebra o texto automaticamente"]),
        ("Ícones", ORANGE, phone, ["Os ícones estão em ilustracoes/", "Todos aceitam cor e escala"]),
        ("Traduções", GREEN, server, ["Escreva o texto em português", "Corra --recolher e traduza i18n/en.json"]),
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
    footer(1, "Nota de rodapé: uma ideia-chave da página")
    end(path)
