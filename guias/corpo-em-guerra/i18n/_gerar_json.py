"""Regenera en.json e es.json a partir de _tabela.py e _frases.json (uso interno)."""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from _tabela import T
fr = json.load(open(os.path.join(here, "_frases.json"), encoding="utf-8"))
falta = [k for k in fr if k not in T and k != "Parte {n} de {total}"]
for i, lang in enumerate(["en", "es"]):
    d = {k: T[k][i] for k in fr if k in T}
    json.dump(d, open(os.path.join(here, f"{lang}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k in falta:
    print("sem tradução:", k)
print("ok")
