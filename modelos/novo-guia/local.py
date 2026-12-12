"""Elementos só deste guia.

Coloque aqui cores com significado no tema (ex.: AGUA = BLUE) e desenhos que
não fazem sentido noutros guias. Se um desenho puder servir a outros guias,
mova-o para ilustracoes/.
"""
from nucleo.paleta import BLUE, ORANGE, GREEN, TEAL  # noqa: F401
from ilustracoes import comboio


def hero_train(x0, ty, n=3, s=1.0):
    """Exemplo: o comboio partilhado com rótulos deste guia."""
    return comboio.hero_train(x0, ty, n, (BLUE, ORANGE, GREEN), s, "Vagão", None, 160, 16, 124, TEAL)
