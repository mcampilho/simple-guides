# simple-guides

Generator of illustrated guides (SVG/PNG/PDF) in en (base), pt and es. See README.md.

- Texts written in the pages are English: the English text is the translation key. `i18n/_table.py` of each guide holds `{en: (pt, es)}`; after changing texts run `generate.py --guide X --collect`, then `i18n/_generate_json.py`.
- Keep README.md and README.pt.md in sync.
- Use `python3`. Tests: `python3 -m unittest discover -s tests` (must pass with no warnings).
- Output goes to `output/` (ignored). `tests/` may also hold loose local files: only `tests/test_*.py` is tracked.
- Look at generated pages (render PNG) before saying a layout is right; `rsvg-convert` may be missing on this PC (Inkscape from scoop works).
- Do not commit or push without asking.
