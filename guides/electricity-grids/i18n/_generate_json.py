"""Regenerate pt.json, es.json (and en.json) from _table.py and _phrases.json (internal use)."""
import json
import os
import sys

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from _table import T, EN  # noqa: E402

with open(os.path.join(here, "_phrases.json"), encoding="utf-8") as f:
    phrases = json.load(f)
missing = [k for k in phrases if k not in T and k != "Part {n} of {total}"]
unused = [k for k in T if k not in phrases and any(ch.isalpha() for ch in k)]


def dump(name, data):
    with open(os.path.join(here, name), "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")


dump("pt.json", {k: T[k][0] for k in T})
dump("es.json", {k: T[k][1] for k in T})
if EN:
    dump("en.json", EN)
for k in missing:
    print("missing translation:", k)
for k in unused:
    print("unused key:", k)
print("ok" if not (missing or unused) else "check the lines above")
