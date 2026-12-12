#!/usr/bin/env python3
"""simple-guides: generates illustrated guides as SVG, PNG and PDF, in several languages.

Examples:
    python3 generate.py                               all guides, all languages
    python3 generate.py --guide networks-on-rails --lang pt
    python3 generate.py --list
    python3 generate.py --new energy-at-home          create a new guide from the template
    python3 generate.py --guide networks-on-rails --collect
"""
import argparse
import importlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata

# Windows consoles do not always accept UTF-8: avoid errors when printing warnings
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(errors="replace")
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import core                           # noqa: E402
from core import i18n, layout, svg, web  # noqa: E402

GUIDES_DIR = os.path.join(HERE, "guides")
TEMPLATE_DIR = os.path.join(HERE, "templates", "new-guide")


# ------------------------------------------------------------ utilities
def safe_name(s):
    """Safe file name: no accents, only letters, digits, space, . _ -"""
    s = s.replace(" · ", " - ").replace("/", "-")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^\w .\-]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def list_guides():
    if not os.path.isdir(GUIDES_DIR):
        return []
    return sorted(d for d in os.listdir(GUIDES_DIR)
                  if os.path.exists(os.path.join(GUIDES_DIR, d, "guide.json")))


def load_config(slug):
    with open(os.path.join(GUIDES_DIR, slug, "guide.json"), encoding="utf-8") as f:
        cfg = json.load(f)
    cfg.setdefault("languages", [i18n.BASE])
    cfg.setdefault("format", "16:9")
    cfg.setdefault("png_width", 3840)
    cfg.setdefault("extras", [])
    return cfg


def load_package(slug):
    """Import the guide folder as a package with a unique name (sg_<slug>)."""
    name = "sg_" + re.sub(r"\W", "_", slug)
    if name in sys.modules:
        return name
    folder = os.path.join(GUIDES_DIR, slug)
    spec = importlib.util.spec_from_file_location(name, os.path.join(folder, "__init__.py"),
                                                  submodule_search_locations=[folder])
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return name


def prepare(slug):
    """Configure the core for the guide and return (cfg, pages, extras)."""
    cfg = load_config(slug)
    core.set_format(cfg["format"])
    layout.GUIDE["name"] = cfg["name"]
    layout.GUIDE["total"] = sum(1 for p in cfg["pages"] if p.get("numbered", True))
    pkg = load_package(slug)
    pages = [(importlib.import_module(f"{pkg}.pages.{p['module']}"), p) for p in cfg["pages"]]
    extras = [(importlib.import_module(f"{pkg}.pages.{e['module']}"), e) for e in cfg["extras"]]
    return cfg, pages, extras


# ------------------------------------------------------------ generation
def build(slug, lang, outdir, png=True, pdf=True, check=True, html=True):
    """Build one guide in one language. Returns (untranslated phrases, overflow warnings)."""
    cfg, pages, extras = prepare(slug)
    i18n.set_lang(lang, [os.path.join(GUIDES_DIR, slug, "i18n")])
    svg.WARNINGS.clear()
    base = os.path.join(outdir, slug, lang)
    d_svg = os.path.join(base, "svg"); os.makedirs(d_svg, exist_ok=True)
    d_png = os.path.join(base, "png")

    page_svgs, extra_svgs = [], []
    for i, (mod, p) in enumerate(pages):
        path = os.path.join(d_svg, f"{i:02d} {safe_name(i18n.T(p['title']))}.svg")
        mod.build(path, **p.get("arguments", {}))
        page_svgs.append(path)
    for mod, e in extras:
        path = os.path.join(d_svg, f"{safe_name(i18n.T(e['title']))}.svg")
        mod.build(path, **e.get("arguments", {}))
        extra_svgs.append(path)

    rsvg = shutil.which("rsvg-convert")
    if (png or pdf) and not rsvg:
        print("Warning: rsvg-convert not found; only the SVG files were generated.")
        png = pdf = False
    if png:
        os.makedirs(d_png, exist_ok=True)
        for s in page_svgs + extra_svgs:
            name = os.path.splitext(os.path.basename(s))[0] + ".png"
            subprocess.run([rsvg, "-w", str(cfg["png_width"]), s, "-o", os.path.join(d_png, name)], check=True)
    if pdf:
        pdf_path = os.path.join(base, safe_name(i18n.T(cfg["name"])) + ".pdf")
        subprocess.run([rsvg, "-f", "pdf", "-o", pdf_path] + page_svgs, check=True)

    if html:
        write_reader(slug, lang, cfg, pages, page_svgs, base)

    tag = f"[{slug} · {lang}]"
    missing = sorted(i18n.MISSING)
    warnings = list(svg.WARNINGS) if check else []
    if missing:
        print(f"{tag} {len(missing)} untranslated phrases:")
        for m in missing:
            print("    ", repr(m))
    if warnings:
        print(f"{tag} {len(warnings)} possible overflows (check the PNG files):")
        for path, msg in warnings:
            print(f"     {os.path.basename(path)}: {msg}")
    if not missing and not warnings:
        print(f"{tag} done, no warnings.")
    return missing, warnings


def pdf_name(cfg):
    return safe_name(i18n.T(cfg["name"])) + ".pdf"


def portal_name(lang):
    return "index.html" if lang == i18n.BASE else f"index.{lang}.html"


def write_reader(slug, lang, cfg, pages, page_svgs, base):
    """Write <output>/<guide>/<lang>/index.html: the whole guide in one reading page."""
    T = i18n.T
    content, n = [], 0
    for (mod, p), path in zip(pages, page_svgs):
        title = T(p["title"])
        if p.get("numbered", True):
            n += 1
            label = f"{n}. {title}"
        else:
            label = title
        with open(path, encoding="utf-8") as f:
            content.append((label, title, f.read()))
    hrefs = {code: f"../{code}/index.html" for code in cfg["languages"]}
    pdf = pdf_name(cfg)
    page = web.reader_page(lang, T(cfg["name"]), content, hrefs, f"../../{portal_name(lang)}",
                           pdf if os.path.exists(os.path.join(base, pdf)) else None)
    with open(os.path.join(base, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(page)


def build_portal(outdir):
    """Write the guide list (one page per language) next to the built guides."""
    built = {}
    for slug in list_guides():
        cfg = load_config(slug)
        langs = [l for l in cfg["languages"] if os.path.exists(os.path.join(outdir, slug, l, "index.html"))]
        if langs:
            built[slug] = (cfg, langs)
    if not built:
        return
    portal_langs = [l for l in i18n.LANGUAGES if any(l in langs for _, langs in built.values())]
    hrefs = {l: portal_name(l) for l in portal_langs}
    for lang in portal_langs:
        entries = []
        for slug, (cfg, langs) in built.items():
            use = lang if lang in langs else i18n.BASE
            c, pages, _ = prepare(slug)
            i18n.set_lang(use, [os.path.join(GUIDES_DIR, slug, "i18n")])
            base = os.path.join(outdir, slug, use)
            title0 = i18n.T(c["pages"][0]["title"])
            entries.append({
                "name": i18n.T(c["name"]),
                "description": i18n.T(c["description"]) if c.get("description") else "",
                "href": f"{slug}/{use}/index.html",
                "cover": f"{slug}/{use}/svg/00 {safe_name(title0)}.svg",
                "pages": len(c["pages"]),
                "pdf": f"{slug}/{use}/{pdf_name(c)}" if os.path.exists(os.path.join(base, pdf_name(c))) else None,
            })
        i18n.set_lang(lang)
        with open(os.path.join(outdir, portal_name(lang)), "w", encoding="utf-8", newline="\n") as f:
            f.write(web.portal_page(lang, entries, hrefs))
    print(f"Portal: {os.path.join(outdir, portal_name(i18n.BASE))}")


def phrases_of(slug, outdir):
    """Every base-language phrase the guide asks the translator for, in order of appearance."""
    cfg, pages, extras = prepare(slug)
    i18n.set_lang(i18n.BASE, [os.path.join(GUIDES_DIR, slug, "i18n")])
    i18n.SEEN.clear()
    tmp = os.path.join(outdir, "_tmp"); os.makedirs(tmp, exist_ok=True)
    i18n.T(cfg["name"])
    if cfg.get("description"):
        i18n.T(cfg["description"])
    for i, (mod, p) in enumerate(pages + extras):
        i18n.T(p["title"])
        mod.build(os.path.join(tmp, f"{i}.svg"), **p.get("arguments", {}))
    shutil.rmtree(tmp)
    return [s for s in i18n.SEEN if any(c.isalpha() for c in s)]


def collect(slug, outdir):
    """List every base-language phrase of the guide in i18n/_phrases.json."""
    phrases = phrases_of(slug, outdir)
    p = os.path.join(GUIDES_DIR, slug, "i18n", "_phrases.json")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        json.dump(phrases, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(phrases)} phrases saved to {p}")


def new_guide(slug, title):
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        sys.exit("The guide name must have only lowercase letters, digits and hyphens (e.g. energy-at-home).")
    dest = os.path.join(GUIDES_DIR, slug)
    if os.path.exists(dest):
        sys.exit(f"Already exists: {dest}")
    shutil.copytree(TEMPLATE_DIR, dest, ignore=shutil.ignore_patterns("__pycache__"))
    cfg_path = os.path.join(dest, "guide.json")
    with open(cfg_path, encoding="utf-8") as f:
        cfg = json.load(f)
    placeholder = cfg["name"]
    cfg["name"] = title or slug.replace("-", " ").capitalize() + " · Illustrated guide"
    with open(cfg_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
        f.write("\n")
    for lang in ("pt", "es"):
        jp = os.path.join(dest, "i18n", f"{lang}.json")
        with open(jp, encoding="utf-8") as f:
            d = json.load(f)
        d.pop(placeholder, None)
        with open(jp, "w", encoding="utf-8", newline="\n") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write("\n")
    print(f"Guide created in {dest}")
    print(f"Still to translate: the title “{cfg['name']}” in i18n/pt.json and i18n/es.json.")
    print(f"Try: python3 generate.py --guide {slug}")


# ------------------------------------------------------------ command line
def main():
    ap = argparse.ArgumentParser(description="Generate illustrated guides in several languages.")
    ap.add_argument("--guide", nargs="*", help="guides to generate (default: all)")
    ap.add_argument("--lang", nargs="*", help="languages (default: those in guide.json)")
    ap.add_argument("--output", default=os.path.join(HERE, "output"), help="output folder")
    ap.add_argument("--no-png", action="store_true", help="do not generate PNG files")
    ap.add_argument("--no-pdf", action="store_true", help="do not generate the PDF")
    ap.add_argument("--no-check", action="store_true", help="do not look for overflowing text")
    ap.add_argument("--no-html", action="store_true", help="do not generate the HTML reader and the portal")
    ap.add_argument("--collect", action="store_true", help="update i18n/_phrases.json of each guide")
    ap.add_argument("--list", action="store_true", help="show the available guides")
    ap.add_argument("--new", metavar="NAME", help="create a new guide from the template")
    ap.add_argument("--title", help="title of the new guide (with --new)")
    args = ap.parse_args()

    if args.new:
        return new_guide(args.new, args.title)
    guides = list_guides()
    if args.list:
        for g in guides:
            cfg = load_config(g)
            print(f"{g:28} {cfg['name']}  [{', '.join(cfg['languages'])}]")
        return
    chosen = args.guide or guides
    for g in chosen:
        if g not in guides:
            sys.exit(f"Unknown guide: {g}. Available: {', '.join(guides)}")
    for g in chosen:
        if args.collect:
            collect(g, args.output)
            continue
        for lang in args.lang or load_config(g)["languages"]:
            build(g, lang, args.output, not args.no_png, not args.no_pdf, not args.no_check, not args.no_html)
    if not args.collect and not args.no_html:
        build_portal(args.output)


if __name__ == "__main__":
    main()
