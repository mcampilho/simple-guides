"""Motor dos simple-guides: paleta, tradução, primitivas SVG e paginação.

As páginas fazem `from nucleo import *` e ficam com tudo o que precisam.
"""
from .paleta import *          # noqa: F401,F403
from .i18n import T, set_lang  # noqa: F401
from .svg import (             # noqa: F401
    math, FONT, out, a, esc, tw, text, wrap, para, bullets, rect, region, line, arrow,
    pill, tag, badge, node, defs, begin, end, add_marker,
)
from .layout import header, footer, card  # noqa: F401
from . import svg as _svg

W, H = _svg.W, _svg.H


def set_format(name):
    """Muda o tamanho da página. Chamar antes de importar as páginas de um guia."""
    global W, H
    _svg.set_format(name)
    W, H = _svg.W, _svg.H
