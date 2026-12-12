# simple-guides

English | [Português](README.pt.md)

Generator of illustrated guides (multi-page infographics), with or without analogies, in several languages. Each guide is a folder of its own. The engine and the illustrations (train, devices, symbols, biology, military, logistics, astronomy, security, electricity, spaceflight, deep space) are shared by all guides.

Every guide comes out as SVG, PNG (4K by default), vector PDF and HTML (a reader page per guide and language, plus a portal listing all the guides). The texts are written in English; the guides are translated into Portuguese (Portugal) and Spanish (Spain).

## Requirements

- Python 3.8 or newer. Only the standard library is used.
- `rsvg-convert` (librsvg), to produce PNG and PDF:
  - Debian/Ubuntu: `sudo apt install librsvg2-bin`
  - macOS: `brew install librsvg`
  - Windows: MSYS2 (`pacman -S mingw-w64-x86_64-librsvg`) or WSL
- The **Inter** font installed (https://rsms.me/inter/).

Without `rsvg-convert` the program produces only the SVG files.

## Usage

```bash
python3 generate.py --list                                 # available guides
python3 generate.py                                        # every guide, every language
python3 generate.py --guide networks-on-rails --lang pt    # one guide, one language
python3 generate.py --guide networks-on-rails --no-pdf
python3 generate.py --new energy-at-home --title "Energy at home · Illustrated guide"
python3 generate.py --guide energy-at-home --collect       # list the texts to translate
```

| Option | What it does |
|---|---|
| `--guide A B` | Guides to generate (default: all) |
| `--lang pt en` | Languages (default: those in `guide.json`) |
| `--output FOLDER` | Output folder (default: `output/`) |
| `--no-png`, `--no-pdf` | Skip the PNG or the PDF files |
| `--no-check` | Turn off the text-overflow check |
| `--no-html` | Skip the HTML reader pages and the portal |
| `--collect` | Update the guide's `i18n/_phrases.json` with every base-language text |
| `--new NAME` | Create a new guide from `templates/new-guide` |
| `--list` | Show the guides and their languages |

The result goes to `output/<guide>/<language>/`: the PDF, `index.html` (the guide to read in the browser), the `png/` folder and the `svg/` folder. Extras, such as the standalone infographic, go there too.

The portal is `output/index.html` (also `index.pt.html` and `index.es.html`): it lists the guides that were built, with their cover and a link to read each one. The pages are self-contained (inline SVG, no external files), so they work from a folder, from any web server or from GitHub Pages. Reader keys: left/right arrows (or `k`/`j`) change page and `f` toggles fit-to-screen.

### Read online (GitHub Pages)

.github/workflows/pages.yml builds the HTML guides and the portal on every push to `master` and publishes them at https://mcampilho.github.io/simple-guides/. One-time setup: Settings > Pages > Source: **GitHub Actions**. The online version has no PDF links (PDF/PNG need `rsvg-convert`, which the workflow does not install).

At the end of each guide and language the program warns about two things:

- **Untranslated phrases.** They appear in English.
- **Possible overflows.** These are texts that leave a box or touch its margin. The check measures the real character widths of Inter (`core/inter_widths.json`). Check each warning in the PNG and, usually, fix it by shortening the text.

## Tests

```bash
python3 -m unittest discover -s tests
```

They check the translation layers, that every phrase of every guide is translated and no table has unused keys, that the phrase lists are up to date, and that every guide (and the template) builds in every language with no warnings.

## Structure

```
simple-guides/
├─ generate.py              main program
├─ core/                    engine, the same for every guide
│  ├─ palette.py            neutral colours (GREEN, BLUE, TEAL…)
│  ├─ i18n.py               layered translation and the central list of languages
│  ├─ svg.py                text, line wrapping, shapes, page, formats, overflow check
│  ├─ layout.py             header, footer, cards
│  ├─ web.py                HTML reader page and portal
│  ├─ inter_widths.json     character widths (only for the check)
│  └─ i18n/pt.json, es.json common texts (e.g. "Part {n} of {total}")
├─ illustrations/           drawings shared between guides
│  ├─ train.py              rails, wagons, locomotive, complete train, right-facing train
│  ├─ devices.py            pc, laptop, phone, tablet, tv, raspberry, socket, printer, server
│  ├─ symbols.py            house, wifi, cloud, warning, station
│  ├─ biology.py            virus, antibody, cell, airway lining
│  ├─ military.py           helmet, star, siren, barracks, factory, medal, crosshair
│  ├─ logistics.py          container, ship, lorry, vacuum bag, packing machine, manifest
│  ├─ astronomy.py          starry sky, Sun, Earth with axis and night, Moon, phases, orbits, rays
│  ├─ electricity.py        pylon, pole, transformer, substation, wind turbine, dam, solar panels, meter, breaker panel
│  ├─ spaceflight.py        rocket, booster, capsule, re-entry plasma, parachute, Shuttle, station, astronaut, animals, Voyager
│  ├─ deepspace.py          planets, stars, galaxies, nebulae, black holes, comets, asteroids, telescopes, probes, rover
│  └─ security.py           padlock, key, door, window, shop, house, mailbox, wax seal, licence, cards, person
├─ guides/
│  ├─ networks-on-rails/    computer networks explained with trains, stations and lines
│  ├─ body-at-war/          the immune system against respiratory viruses
│  ├─ codecs-and-containers/ audio, image and video codecs, containers, archives, streaming and text
│  ├─ earth-and-moon/       rotation, revolution, seasons, the Moon's hidden face, phases and eclipses
│  ├─ electricity-grids/    generation, alternating current, high voltage, voltage levels, substations, distribution and grid balance
│  ├─ discovering-the-universe/  planets, dwarf planets, exoplanets, stars, black holes, galaxies, telescopes, probes and Mars landers
│  ├─ humans-in-space/      launch, life in orbit, re-entry, Apollo, the Shuttle and stations, space agencies, the private era and accidents
│  └─ computer-security/    cryptography, keys, signatures, certificates, hashes, passwords, authentication, TLS, protocols and attacks
│     ├─ guide.json         title, languages, format, pages and extras
│     ├─ local.py           colours and drawings for this guide only
│     ├─ pages/p0.py …      one build(path) function per page
│     └─ i18n/              translations of this guide
├─ templates/new-guide/     skeleton used by --new
├─ tests/                   unit tests
└─ output/                  results (ignored by git; delete freely)
```

Pages always start like this:

```python
from core import *            # engine and palette
from illustrations import *   # shared drawings
from ..local import *         # what belongs to this guide only (takes priority)
```

## The guide.json file

```json
{
  "name": "Networks on Rails · Illustrated guide",
  "description": "Computer networks explained with trains, stations and lines",
  "languages": ["en", "pt", "es"],
  "format": "16:9",
  "png_width": 3840,
  "pages": [
    {"module": "p0", "title": "Cover", "numbered": false},
    {"module": "p1", "title": "Departure and arrival points"}
  ],
  "extras": [
    {"module": "p5", "title": "Infographic - Networks explained with trains", "arguments": {"standalone": true}}
  ]
}
```

- **File names.** The (translated) titles give the file names of each page, without accents.
- **Total of parts.** "Part n of N" counts the pages whose `"numbered"` is not `false`.
- **Formats.** There are three: `16:9` (1920×1080), `A4` (portrait) and `A4-landscape`. Page coordinates depend on the format, so choose it before drawing. The variables `W` and `H` give the page width and height.
- **Extras.** These are drawings outside the PDF, produced by the `build` function of a module with the given arguments.

## Creating a new guide

1. `python3 generate.py --new guide-name --title "Title · Illustrated guide"`
2. Edit `guides/guide-name/guide.json` and the pages in `pages/`. The template brings a cover and an example page.
3. Write the texts in English directly in the calls to `text()`, `para()`, `bullets()`, `pill()` and the like.
4. Run `python3 generate.py --guide guide-name --collect`, list the translations in `i18n/_table.py` and run `python3 i18n/_generate_json.py` to produce `pt.json` and `es.json`.
5. Generate, review the warnings and run the tests.

## Sharing drawings between guides

- A drawing that only makes sense in one guide stays in that guide's `local.py`.
- When another guide needs it, move it to `illustrations/`. Strip everything that belongs to the theme: labels, tags and colours become parameters. Each guide's `local.py` can then have a small function with the theme's values.
- Example: the shared train knows nothing about networks. The networks guide calls `hero_train` with "Data packet" and the tag "Destination IP".
- Colours: use the neutral names of `palette.py`. In `local.py`, give them meaningful names (in the networks guide, `LAN = GREEN` and `ROUTER = TEAL`).
- To use arrows in a new colour, call `add_marker("#rrggbb")` before `begin()`.

## Translations

- The base language is English: the key is always the English text written in the pages.
- Two identical English phrases that must translate differently get a context suffix, e.g. `"mild"` and `"mild@@plural"`. The suffix (everything from `@@`) is never shown.
- Lookup goes first to `guides/<guide>/i18n/<language>.json` and then to `core/i18n/<language>.json`. For English, the files are optional overrides (an empty text hides a phrase).
- The central list of languages is `LANGUAGES` in `core/i18n.py`. To add one (for example `fr`): add it there, create `fr.json` in each guide and in `core/i18n/`, and add `"fr"` to the `languages` of each `guide.json`.
- Each guide has a master table in `i18n/_table.py` ({English: (pt-PT, es-ES)}). `python3 i18n/_generate_json.py` regenerates `pt.json` and `es.json` from it and reports missing or unused keys.
