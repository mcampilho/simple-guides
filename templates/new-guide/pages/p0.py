"""Cover."""
from core import *
from core.layout import GUIDE
from illustrations import *
from ..local import *


def build(path):
    begin()
    title = T(GUIDE["name"]).split(" · ")[0]
    text(64, 120, "Illustrated guide", 18, 800, TEAL, extra='letter-spacing="3"')
    text(60, 210, title, 88, 800, INK, raw=True)
    text(64, 262, "Replace this text with a sentence explaining the guide's topic", 27, 500, MUTED)
    ty = 560
    track([(30, ty), (1890, ty)], SLATE, 0.8)
    hero_train(420, ty, 3, 1.4)
    card(60, 680, 1800, 300)
    text(100, 740, "In this folder", 26, 800, INK)
    bullets(104, 800, [
        "guide.json: title, languages, format and list of pages",
        "pages/: one build(path) function per page",
        "local.py: colours and drawings for this guide only",
        "i18n/: translations (the key is the English text)",
    ], 1700, 20, INK, TEAL, gap=10)
    end(path)
