"""Layered translation.

The key is always the original text in the base language (English). Lookup follows
the layers in the order they were loaded: the guide's first, then the common ones
(core/i18n). If none has the phrase, the original is kept and the gap is recorded.

A key may end with "@@context" to tell apart identical English phrases that translate
differently (e.g. "mild" and "mild@@plural"). The context is never shown.
"""
import json
import os

BASE = "en"        # language of the texts written in the pages
LANGUAGES = {      # the central list: code -> display name (add new languages here)
    "en": "English",
    "pt": "Português (Portugal)",
    "es": "Español (España)",
}
CONTEXT_SEP = "@@"

LANG = BASE
LAYERS = []        # list of dictionaries, from most specific to most general
SEEN = []          # phrases found in the base language (collect mode)
MISSING = set()    # phrases without a translation in the current language

COMMON_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "i18n")


def set_lang(lang, folders=()):
    """Choose the language and load <folder>/<lang>.json from each folder, in order.

    For the base language the files are optional overrides (e.g. an empty text).
    """
    global LANG
    if lang not in LANGUAGES:
        raise ValueError(f"unknown language {lang!r}; known: {', '.join(LANGUAGES)}")
    LANG = lang
    LAYERS.clear()
    MISSING.clear()
    for folder in list(folders) + [COMMON_DIR]:
        p = os.path.join(folder, f"{lang}.json")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                LAYERS.append(json.load(f))


def plain(s):
    """The phrase without its context suffix."""
    return s.split(CONTEXT_SEP, 1)[0]


def lookup(s):
    """Return (found, translation) without recording anything."""
    for d in LAYERS:
        if s in d:
            return True, d[s]
    return False, plain(s)


def T(s):
    """Translate a phrase into the current language."""
    s = str(s)
    found, t = lookup(s)
    if LANG == BASE:
        if s not in SEEN:
            SEEN.append(s)
    elif not found and any(ch.isalpha() for ch in s):
        MISSING.add(s)
    return t
