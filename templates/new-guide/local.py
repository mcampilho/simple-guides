"""Elements for this guide only.

Put colours with a meaning for the theme here (e.g. WATER = BLUE) and drawings that
make no sense in other guides. If a drawing could serve other guides,
move it to illustrations/.
"""
from core.palette import BLUE, ORANGE, GREEN, TEAL  # noqa: F401
from illustrations import train


def hero_train(x0, ty, n=3, s=1.0):
    """Example: the shared train with this guide's labels."""
    return train.hero_train(x0, ty, n, (BLUE, ORANGE, GREEN), s, "Carriage", None, 160, 16, 124, TEAL)
