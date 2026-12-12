"""Tradução por camadas.

A chave é sempre o texto original em português. A procura segue as camadas
pela ordem em que foram carregadas: primeiro as do guia, depois as comuns
(nucleo/i18n). Se nenhuma tiver a frase, fica o original e a falta é registada.
"""
import json
import os

LANG = "pt"
LAYERS = []        # lista de dicionários, do mais específico para o mais geral
SEEN = []          # frases encontradas em português (modo recolha)
MISSING = set()    # frases sem tradução na língua atual

COMMON_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "i18n")


def set_lang(lang, folders=()):
    """Escolhe a língua e carrega <pasta>/<lang>.json de cada pasta, por ordem."""
    global LANG
    LANG = lang
    LAYERS.clear()
    MISSING.clear()
    if lang == "pt":
        return
    for folder in list(folders) + [COMMON_DIR]:
        p = os.path.join(folder, f"{lang}.json")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                LAYERS.append(json.load(f))


def lookup(s):
    """Devolve (encontrada, tradução) sem registar nada."""
    for d in LAYERS:
        if s in d:
            return True, d[s]
    return False, s


def T(s):
    """Traduz uma frase para a língua atual."""
    s = str(s)
    if LANG == "pt":
        if s not in SEEN:
            SEEN.append(s)
        return s
    found, t = lookup(s)
    if found:
        return t
    if any(ch.isalpha() for ch in s):
        MISSING.add(s)
    return s
