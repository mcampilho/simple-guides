"""The simple-guides engine: palette, translation, SVG primitives and pagination.

Pages do `from core import *` and get everything they need.
"""
from .palette import *          # noqa: F401,F403
from .i18n import T, set_lang  # noqa: F401
from .svg import (             # noqa: F401
    math, FONT, out, a, esc, tw, text, wrap, para, bullets, rect, region, line, arrow,
    pill, tag, badge, node, defs, begin, end, add_marker,
)
from .layout import header, footer, card  # noqa: F401
from . import svg as _svg

W, H = _svg.W, _svg.H


def set_format(name):
    """Change the page size. Call before importing a guide's pages."""
    global W, H
    _svg.set_format(name)
    W, H = _svg.W, _svg.H
