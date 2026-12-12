#!/usr/bin/env python3
"""simple-guides: gera guias ilustrados em SVG, PNG e PDF, em várias línguas.

Exemplos:
    python3 gerar.py                                  todos os guias, todas as línguas
    python3 gerar.py --guia redes-sobre-carris --lingua en
    python3 gerar.py --listar
    python3 gerar.py --novo energia-em-casa           cria um guia novo a partir do modelo
    python3 gerar.py --guia redes-sobre-carris --recolher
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

# consolas do Windows nem sempre aceitam UTF-8: evita erros ao mostrar avisos
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(errors="replace")
    except (AttributeError, ValueError):
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import nucleo                      # noqa: E402
from nucleo import i18n, layout, svg  # noqa: E402

GUIDES_DIR = os.path.join(HERE, "guias")
TEMPLATE_DIR = os.path.join(HERE, "modelos", "novo-guia")


# ------------------------------------------------------------ utilitários
def safe_name(s):
    """Nome de ficheiro seguro: sem acentos, só letras, dígitos, espaço, . _ -"""
    s = s.replace(" · ", " - ").replace("/", "-")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^\w .\-]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def list_guides():
    if not os.path.isdir(GUIDES_DIR):
        return []
    return sorted(d for d in os.listdir(GUIDES_DIR)
                  if os.path.exists(os.path.join(GUIDES_DIR, d, "guia.json")))


def load_config(slug):
    with open(os.path.join(GUIDES_DIR, slug, "guia.json"), encoding="utf-8") as f:
        cfg = json.load(f)
    cfg.setdefault("linguas", ["pt"])
    cfg.setdefault("formato", "16:9")
    cfg.setdefault("png_largura", 3840)
    cfg.setdefault("extras", [])
    return cfg


def load_package(slug):
    """Importa a pasta do guia como pacote com nome único (sg_<slug>)."""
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
    """Configura o núcleo para o guia e devolve (cfg, páginas, extras)."""
    cfg = load_config(slug)
    nucleo.set_format(cfg["formato"])
    layout.GUIDE["name"] = cfg["nome"]
    layout.GUIDE["total"] = sum(1 for p in cfg["paginas"] if p.get("numerada", True))
    pkg = load_package(slug)
    pages = [(importlib.import_module(f"{pkg}.paginas.{p['modulo']}"), p) for p in cfg["paginas"]]
    extras = [(importlib.import_module(f"{pkg}.paginas.{e['modulo']}"), e) for e in cfg["extras"]]
    return cfg, pages, extras


# ------------------------------------------------------------ geração
def build(slug, lang, outdir, png=True, pdf=True, check=True):
    cfg, pages, extras = prepare(slug)
    i18n.set_lang(lang, [os.path.join(GUIDES_DIR, slug, "i18n")])
    svg.WARNINGS.clear()
    base = os.path.join(outdir, slug, lang)
    d_svg = os.path.join(base, "svg"); os.makedirs(d_svg, exist_ok=True)
    d_png = os.path.join(base, "png")

    page_svgs, extra_svgs = [], []
    for i, (mod, p) in enumerate(pages):
        path = os.path.join(d_svg, f"{i:02d} {safe_name(i18n.T(p['titulo']))}.svg")
        mod.build(path, **p.get("argumentos", {}))
        page_svgs.append(path)
    for mod, e in extras:
        path = os.path.join(d_svg, f"{safe_name(i18n.T(e['titulo']))}.svg")
        mod.build(path, **e.get("argumentos", {}))
        extra_svgs.append(path)

    rsvg = shutil.which("rsvg-convert")
    if (png or pdf) and not rsvg:
        print("Aviso: rsvg-convert não encontrado; só foram gerados os SVG.")
        png = pdf = False
    if png:
        os.makedirs(d_png, exist_ok=True)
        for s in page_svgs + extra_svgs:
            name = os.path.splitext(os.path.basename(s))[0] + ".png"
            subprocess.run([rsvg, "-w", str(cfg["png_largura"]), s, "-o", os.path.join(d_png, name)], check=True)
    if pdf:
        pdf_path = os.path.join(base, safe_name(i18n.T(cfg["nome"])) + ".pdf")
        subprocess.run([rsvg, "-f", "pdf", "-o", pdf_path] + page_svgs, check=True)

    tag = f"[{slug} · {lang}]"
    if i18n.MISSING:
        print(f"{tag} {len(i18n.MISSING)} frases sem tradução:")
        for m in sorted(i18n.MISSING):
            print("    ", repr(m))
    if check and svg.WARNINGS:
        print(f"{tag} {len(svg.WARNINGS)} possíveis transbordos (confirme nos PNG):")
        for path, msg in svg.WARNINGS:
            print(f"     {os.path.basename(path)}: {msg}")
    if not i18n.MISSING and not (check and svg.WARNINGS):
        print(f"{tag} concluído sem avisos.")


def collect(slug, outdir):
    """Lista todos os textos em português do guia em i18n/_frases.json."""
    cfg, pages, extras = prepare(slug)
    i18n.set_lang("pt")
    i18n.SEEN.clear()
    tmp = os.path.join(outdir, "_tmp"); os.makedirs(tmp, exist_ok=True)
    i18n.T(cfg["nome"])
    for i, (mod, p) in enumerate(pages + extras):
        i18n.T(p["titulo"])
        mod.build(os.path.join(tmp, f"{i}.svg"), **p.get("argumentos", {}))
    shutil.rmtree(tmp)
    phrases = [s for s in i18n.SEEN if any(c.isalpha() for c in s)]
    p = os.path.join(GUIDES_DIR, slug, "i18n", "_frases.json")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(phrases, f, ensure_ascii=False, indent=1)
    print(f"{len(phrases)} frases guardadas em {p}")


def new_guide(slug, title):
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        sys.exit("O nome do guia deve ter só minúsculas, dígitos e hífenes (ex.: energia-em-casa).")
    dest = os.path.join(GUIDES_DIR, slug)
    if os.path.exists(dest):
        sys.exit(f"Já existe: {dest}")
    shutil.copytree(TEMPLATE_DIR, dest, ignore=shutil.ignore_patterns("__pycache__"))
    cfg_path = os.path.join(dest, "guia.json")
    with open(cfg_path, encoding="utf-8") as f:
        cfg = json.load(f)
    cfg["nome"] = title or slug.replace("-", " ").capitalize() + " · Guia ilustrado"
    with open(cfg_path, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
    for lang in ("en", "es"):
        jp = os.path.join(dest, "i18n", f"{lang}.json")
        with open(jp, encoding="utf-8") as f:
            d = json.load(f)
        d.pop("Novo guia · Guia ilustrado", None)
        with open(jp, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
    print(f"Guia criado em {dest}")
    print(f"Falta traduzir o título “{cfg['nome']}” em i18n/en.json e i18n/es.json.")
    print(f"Experimente: python3 gerar.py --guia {slug}")


# ------------------------------------------------------------ linha de comandos
def main():
    ap = argparse.ArgumentParser(description="Gera guias ilustrados em várias línguas.")
    ap.add_argument("--guia", nargs="*", help="guias a gerar (por omissão, todos)")
    ap.add_argument("--lingua", nargs="*", help="línguas (por omissão, as do guia.json)")
    ap.add_argument("--saida", default=os.path.join(HERE, "saida"), help="pasta de saída")
    ap.add_argument("--sem-png", action="store_true", help="não gera PNG")
    ap.add_argument("--sem-pdf", action="store_true", help="não gera o PDF")
    ap.add_argument("--sem-verificar", action="store_true", help="não procura textos a transbordar")
    ap.add_argument("--recolher", action="store_true", help="atualiza i18n/_frases.json de cada guia")
    ap.add_argument("--listar", action="store_true", help="mostra os guias disponíveis")
    ap.add_argument("--novo", metavar="NOME", help="cria um guia novo a partir do modelo")
    ap.add_argument("--titulo", help="título do guia novo (com --novo)")
    args = ap.parse_args()

    if args.novo:
        return new_guide(args.novo, args.titulo)
    guides = list_guides()
    if args.listar:
        for g in guides:
            cfg = load_config(g)
            print(f"{g:28} {cfg['nome']}  [{', '.join(cfg['linguas'])}]")
        return
    chosen = args.guia or guides
    for g in chosen:
        if g not in guides:
            sys.exit(f"Guia desconhecido: {g}. Disponíveis: {', '.join(guides)}")
    for g in chosen:
        if args.recolher:
            collect(g, args.saida)
            continue
        for lang in args.lingua or load_config(g)["linguas"]:
            build(g, lang, args.saida, not args.sem_png, not args.sem_pdf, not args.sem_verificar)


if __name__ == "__main__":
    main()
