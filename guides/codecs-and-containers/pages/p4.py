"""Part 4: image (raw pixels, formats and the vector case)."""
import math
from core import *
from illustrations import *
from ..local import *

# (name, origin, lossless, lossy, technical basis, description, support, support colour)
FORMATS = [
    ("PNG", "W3C · 1996", True, False, "DEFLATE (as in ZIP)",
     "Graphics, logos and screenshots, with transparency.", "all browsers", GREEN),
    ("GIF", "CompuServe · 1987", True, False, "LZW, only 256 colours",
     "Short animations. Not enough colours for photos.", "all browsers", GREEN),
    ("JPEG", "JPEG committee · 1992", False, True, "8×8 blocks and DCT",
     "The classic digital photo. No transparency.", "all browsers", GREEN),
    ("WebP", "Google · 2010", True, True, "VP8 codec still image",
     "Smaller than JPEG and PNG, with transparency and animation.", "all browsers", GREEN),
    ("HEIF / HEIC", "MPEG · 2015", True, True, "HEVC codec still image",
     "The iPhone's photo format since 2017. Rarely used on the web.", "almost only Safari", AMBER),
    ("AVIF", "AOMedia · 2019", True, True, "AV1 codec still image",
     "Very compact, with HDR and transparency. Royalty-free.", "all since 2024", GREEN),
    ("JPEG XL", "ISO · 2022", True, True, "built for images from scratch",
     "Can repack an old JPEG losslessly and smaller.", "Safari; others coming", AMBER),
]

FEATURES = [  # per format, in FORMATS order
    ("Transparency", [1, 1, 0, 1, 1, 1, 1]),
    ("Animation", [1, 1, 0, 1, 1, 1, 1]),
    ("More than 8 bits per colour (HDR)", [1, 0, 0, 0, 1, 1, 1]),
    ("Lossless mode", [1, 1, 0, 1, 1, 1, 1]),
    ("Lossy mode", [0, 0, 1, 1, 1, 1, 1]),
]


def raw_panel(x, y, w, h):
    card(x, y, w, h, IMAGE)
    text(x + 28, y + 40, "The raw goods: pixels", 20, 800, IMAGE)
    para(x + 28, y + 68, "An image is a grid of dots. Each dot stores three numbers: red, green and blue.", 360, 14.5, 400, INK, 1.4)
    # enlarged grid
    gx, gy, s = x + 36, y + 140, 15
    import colorsys
    for i in range(7):
        for j in range(14):
            hgt = 0.55 - 0.03 * i + 0.02 * math.sin(j * 0.7)
            r, g, b = colorsys.hls_to_rgb(0.33 + 0.25 * (i / 7) - 0.02 * j / 14, 0.35 + 0.06 * i, 0.55)
            if i < 3:
                r, g, b = colorsys.hls_to_rgb(0.57, 0.72 - 0.04 * i + 0.01 * j / 2, 0.6)
            a(f'<rect x="{gx+j*s}" y="{gy+i*s}" width="{s-1}" height="{s-1}" fill="#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}"/>')
    px, py = gx + 5 * s, gy + 4 * s
    a(f'<rect x="{px-1}" y="{py-1}" width="{s+1}" height="{s+1}" fill="none" stroke="{INK}" stroke-width="2"/>')
    line(px + s, py + s / 2, gx + 14 * s + 26, py + s / 2, INK, 1.5)
    for k, (c, v) in enumerate((("#dc2626", "R 64"), ("#16a34a", "G 142"), ("#2563eb", "B 87"))):
        yy = py - 22 + k * 24
        a(f'<rect x="{gx+14*s+30}" y="{yy-7}" width="14" height="14" rx="3" fill="{c}"/>')
        text(gx + 14 * s + 52, yy + 5, v, 13.5, 700, INK, raw=True)
    # the sum
    cx = x + 410
    text(cx, y + 136, "1920 × 1080 pixels", 18, 800, INK)
    text(cx, y + 164, "× 3 colours × 8 bits", 18, 800, INK)
    line(cx, y + 180, cx + w - 450, y + 180, LINE, 2)
    text(cx, y + 214, "= 6.2 MB", 26, 800, IMAGE)
    para(cx, y + 240, "per Full HD image. A 12 MP photo takes 36 MB raw.", w - 440, 14, 600, MUTED, 1.35)


def photo_icon(x, y, w, h):
    a(f'<defs><linearGradient id="sky4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7dd3fc"/><stop offset="1" stop-color="#e0f2fe"/></linearGradient></defs>')
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="url(#sky4)"/>')
    a(f'<circle cx="{x+w*0.75}" cy="{y+h*0.28}" r="{h*0.11}" fill="#fde68a"/>')
    a(f'<path d="M{x} {y+h} L{x+w*0.3} {y+h*0.45} L{x+w*0.5} {y+h*0.7} L{x+w*0.68} {y+h*0.5} L{x+w} {y+h} Z" fill="#4d7c0f"/>')
    a(f'<path d="M{x} {y+h} L{x+w*0.3} {y+h*0.45} L{x+w*0.42} {y+h*0.62} L{x+w*0.18} {y+h} Z" fill="#65a30d" opacity="0.8"/>')


def graphic_icon(x, y, w, h, dirty=False):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fff" stroke="{LINE}" stroke-width="1.5"/>')
    if dirty:
        import random
        rnd = random.Random(4)
        for _ in range(70):
            px = x + w * 0.5 + rnd.uniform(-w * 0.32, w * 0.32)
            py = y + h * 0.55 + rnd.uniform(-h * 0.32, h * 0.32)
            a(f'<rect x="{px:.1f}" y="{py:.1f}" width="3" height="3" fill="#94a3b8" opacity="{rnd.uniform(.2,.6):.2f}"/>')
    text(x + w / 2, y + h * 0.72, "Aa", h * 0.52, 800, IMAGE, "middle", raw=True)


def choose_panel(x, y, w, h):
    card(x, y, w, h, LOSSY)
    text(x + 28, y + 40, "Photo or graphic? The packaging changes", 20, 800, LOSSY)
    cols = [
        (photo_icon, LOSSY, "Photograph", "Many colours and smooth gradients. The eye doesn't notice what's lost.", "lossy: JPEG, WebP, AVIF", "For example: holiday photos or product shots in an online shop."),
        (graphic_icon, LOSSLESS, "Graphics, text, screens", "Flat colours and sharp edges. Here losses show straight away.", "lossless: PNG, WebP", "For example: logos, diagrams and screenshots."),
    ]
    for k, (icon, c, title, body, verdict, ex) in enumerate(cols):
        cx = x + 28 + k * 360
        icon(cx, y + 64, 120, 84)
        text(cx + 136, y + 84, title, 16, 800, INK)
        para(cx + 136, y + 108, body, 200, 13.5, 400, INK, 1.38)
        text(cx, y + 186, verdict, 14, 800, shade(c, .1))
        para(cx, y + 214, ex, 320, 13.5, 600, MUTED, 1.35)
    # artefacts
    ax = x + w - 300
    rect(ax - 18, y + 56, 290, 206, tint(LOSSY, .95), tint(LOSSY, .6), 1.5, 12)
    text(ax, y + 84, "Text saved as JPEG", 14, 800, LOSSY)
    graphic_icon(ax, y + 100, 110, 80)
    graphic_icon(ax + 140, y + 100, 110, 80, dirty=True)
    text(ax + 55, y + 200, "PNG", 13, 700, MUTED, "middle", raw=True)
    text(ax + 195, y + 200, "JPEG", 13, 700, MUTED, "middle", raw=True)
    para(ax, y + 226, "Dust around the letters: DCT rounding.", 250, 13, 600, INK, 1.3)


def format_card(x, y, w, h, item):
    name, who, ll, ly, base, desc, sup, sc = item
    card(x, y, w, h, IMAGE, band=6)
    text(x + 20, y + 44, name, 25, 800, IMAGE, raw=True)
    text(x + 20, y + 70, who, 13, 600, MUTED)
    px = x + 20
    if ll:
        px += kind_pill(px, y + 102, True, 11.5) + 6
    if ly:
        kind_pill(px, y + 102, False, 11.5)
    text(x + 20, y + 140, base, 13.5, 800, INK)
    para(x + 20, y + 166, desc, w - 40, 13.5, 400, INK, 1.4)
    line(x + 20, y + h - 52, x + w - 20, y + h - 52, LINE, 1.5)
    a(f'<circle cx="{x+26}" cy="{y+h-27}" r="6" fill="{sc}"/>')
    para(x + 40, y + h - 22, sup, w - 56, 12.5, 700, shade(sc, .25), 1.25)


def matrix(x, y, w, h):
    card(x, y, w, h, IMAGE)
    text(x + 28, y + 38, "What each packaging can handle", 19, 800, INK)
    lw = 290
    cw = (w - lw - 40) / len(FORMATS)
    for k, f in enumerate(FORMATS):
        text(x + lw + cw * (k + 0.5), y + 70, f[0].split(" /")[0], 13.5, 800, IMAGE, "middle", raw=True)
    for r, (lab, vals) in enumerate(FEATURES):
        yy = y + 84 + r * 25
        if r % 2 == 0:
            a(f'<rect x="{x+18}" y="{yy}" width="{w-36}" height="25" rx="5" fill="#f3f7f4"/>')
        text(x + 28, yy + 17.5, lab, 13.5, 700, INK)
        for k, v in enumerate(vals):
            cx, cy = x + lw + cw * (k + 0.5), yy + 12.5
            if v:
                a(f'<circle cx="{cx:.1f}" cy="{cy}" r="7" fill="{IMAGE}"/>')
                a(f'<path d="M{cx-3.5:.1f} {cy} l2.5 2.6 l4.5 -5" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
            else:
                line(cx - 5, cy, cx + 5, cy, "#cbd5e1", 2.5)


def svg_panel(x, y, w, h):
    card(x, y, w, h, DOC)
    text(x + 28, y + 38, "SVG: the image as a recipe", 19, 800, DOC)
    para(x + 28, y + 64, "It stores drawing instructions as text (XML), not pixels. It scales up without losing sharpness: ideal for icons and logos.", 300, 13.5, 400, INK, 1.38)
    cx, cy = x + 352, y + 60
    rect(cx, cy, 250, 82, "#1e293b", None, 0, 8)
    for k, ln in enumerate(['<svg viewBox="0 0 80 80">', '  <circle cx="40" cy="40"', '    r="30" fill="#16a34a"/>', '</svg>']):
        a(f'<text x="{cx+12}" y="{cy+20+k*17}" font-family="DejaVu Sans Mono, monospace" font-size="12" font-weight="600" fill="{"#a7f3d0" if k in (1, 2) else "#cbd5e1"}" xml:space="preserve">{esc(ln)}</text>')
    a(f'<circle cx="{x+60}" cy="{y+184}" r="24" fill="{IMAGE}"/>')
    text(x + 102, y + 190, "=", 16, 800, MUTED, "middle", raw=True)
    a(f'<circle cx="{x+132}" cy="{y+184}" r="12" fill="{IMAGE}"/>')
    text(x + 164, y + 190, "the same recipe, sharp at any size", 13.5, 600, MUTED, style="italic")


def build(path):
    begin()
    header(4, "Images", "Pixels, colours and the formats that pack them", IMAGE)
    raw_panel(40, 160, 700, 280)
    choose_panel(760, 160, 1120, 280)
    section(40, 478, "IMAGE FORMATS · EACH FILE IS BOTH CODEC AND CONTAINER", IMAGE)
    w = (1840 - 6 * 14) / 7
    for i, item in enumerate(FORMATS):
        format_card(40 + i * (w + 14), 496, w, 280, item)
    matrix(40, 796, 1180, 226)
    svg_panel(1240, 796, 640, 226)
    footer(4, "Browser support as of December 2026. HEIF and AVIF use the same container with different codecs.")
    end(path)
