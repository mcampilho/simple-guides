"""Part 7: archives (ZIP, tar, 7z) and documents (PDF, office formats)."""
from core import *
from illustrations import *
from ..local import *


def file_icon(x, y, color, s=1.0, label=None):
    w, h = 26 * s, 34 * s
    f = 8 * s
    a(f'<path d="M{x} {y} h{w-f} l{f} {f} v{h-f} h{-w} Z" fill="#fff" stroke="{color}" stroke-width="1.6"/>')
    a(f'<path d="M{x+w-f} {y} v{f} h{f}" fill="{tint(color, .7)}" stroke="{color}" stroke-width="1.2"/>')
    for k in range(3):
        line(x + 5 * s, y + (14 + k * 6) * s, x + w - 6 * s, y + (14 + k * 6) * s, tint(color, .4), 1.3)
    if label:
        text(x + w / 2, y + h + 14, label, 11, 700, MUTED, "middle", raw=True)


def archive_panel(x, y, w, h):
    card(x, y, w, h, ARCHIVE)
    text(x + 28, y + 40, "Archives: one container for many files", 20, 800, shade(ARCHIVE, .1))
    para(x + 28, y + 66, "They bundle whole folders into one file and almost always compress losslessly. The difference is the order: pack each box, or the whole container.", w - 56, 14.5, 400, INK, 1.4)
    cols = [
        ("ZIP", [".zip"], "Each file is compressed separately, with an index at the end. You can take out one file without touching the others.", "each"),
        ("tar.gz · tar.xz", [".tar.gz", ".tar.xz"], "tar only bundles, without compressing. Then gzip or xz compress the whole block: it saves more.", "whole"),
        ("7z", [".7z"], "Solid compression with LZMA: usually the smallest files, but slower.", "whole"),
        ("RAR", [".rar"], "WinRAR's closed format. Opening is free; creating needs a licence.", "whole"),
    ]
    cw = (w - 56 - 3 * 18) / 4
    for k, (name, exts, desc, mode) in enumerate(cols):
        cx = x + 28 + k * (cw + 18)
        cy = y + 100
        rect(cx, cy, cw, h - 120, tint(ARCHIVE, .94), tint(ARCHIVE, .6), 1.5, 12)
        text(cx + 18, cy + 32, name, 19, 800, shade(ARCHIVE, .15), raw=True)
        # mini diagram
        sx, sy = cx + 18, cy + 50
        if mode == "each":
            for j in range(3):
                vacuum_bag(sx + 14 + j * 32, sy + 24, 26, 40, TURQUOISE)
            arrow(sx + 92, sy + 24, sx + 112, sy + 24, MUTED, 2)
            shipping_container(sx + 120, sy + 4, 84, 40, ARCHIVE, None)
        else:
            for j in range(3):
                file_icon(sx + j * 30, sy + 6, ARCHIVE, 0.9)
            arrow(sx + 92, sy + 24, sx + 112, sy + 24, MUTED, 2)
            vacuum_bag(sx + 160, sy + 24, 84, 48, TURQUOISE)
            shipping_container(sx + 130, sy + 12, 60, 26, ARCHIVE, None)
        para(cx + 18, cy + 132, desc, cw - 36, 13.5, 400, INK, 1.4)
        ex = cx + 18
        for e in exts:
            ex += ext_pill(ex, cy + h - 120 - 24, e, ARCHIVE, 13) + 8


def office_panel(x, y, w, h):
    card(x, y, w, h, DOC)
    text(x + 28, y + 40, "ZIPs in disguise", 20, 800, DOC)
    para(x + 28, y + 66, "Many formats are, inside, a ZIP with folders of XML and images. Change the extension to .zip and open it:", w - 56, 14.5, 400, INK, 1.4)
    ex, ey = x + 28, y + 136
    for e in [".docx", ".xlsx", ".pptx", ".odt", ".epub", ".jar", ".apk"]:
        pw = ext_pill(ex, ey, e, DOC, 13)
        ex += pw + 8
    # tree
    tx, ty = x + 40, y + 176
    rows = [(0, T("report.docx"), ARCHIVE), (1, "[Content_Types].xml", SLATE), (1, "word/", ARCHIVE),
            (2, "document.xml  ← the text", SLATE), (2, "styles.xml  ← the styles", SLATE), (2, "media/image1.png  ← the images", IMAGE)]
    for k, (lvl, lab, c) in enumerate(rows):
        yy = ty + k * 28
        xx = tx + lvl * 26
        if lvl:
            line(xx - 16, yy - 18, xx - 16, yy - 4, LINE, 1.5)
            line(xx - 16, yy - 4, xx - 4, yy - 4, LINE, 1.5)
        a(f'<rect x="{xx}" y="{yy-14}" width="14" height="14" rx="3" fill="{c}"/>')
        parts = lab.split("  ← ")
        text(xx + 22, yy - 2, parts[0], 14, 700, INK, raw=True)
        if len(parts) > 1:
            text(xx + 30 + tw(parts[0], 14, 700), yy - 2, "← " + T(parts[1]), 13, 600, MUTED, raw=True)


def pdf_panel(x, y, w, h):
    card(x, y, w, h, DOC)
    text(x + 28, y + 40, "PDF: a page packed to look the same everywhere", 20, 800, DOC)
    para(x + 28, y + 66, "It carries everything needed to draw each page: text, positions, fonts and images. Inside, it's a container of objects.", 470, 14.5, 400, INK, 1.4)
    # file structure
    fx, fy, fw = x + 540, y + 62, w - 570
    segs = [("%PDF-1.7", "header with the version", SLATE, 34),
            ("1 0 obj|page", "size and list of what to draw", DOC, 40),
            ("2 0 obj|text", "words and positions, compressed with Flate", DOC, 40),
            ("3 0 obj|font", "the typeface is embedded in the file", AUDIO, 40),
            ("4 0 obj|image", "a photo as JPEG (DCT) or PNG (Flate)", IMAGE, 40),
            ("xref", "the index: where each object starts", ORANGE, 34),
            ("trailer  %%EOF", "where to start reading", SLATE, 34)]
    yy = fy
    for lab, desc, c, hh in segs:
        a(f'<rect x="{fx}" y="{yy}" width="{fw}" height="{hh-4}" rx="6" fill="{tint(c, .88)}" stroke="{tint(c, .45)}" stroke-width="1.3"/>')
        a(f'<text x="{fx+12}" y="{yy+hh/2+3}" font-family="DejaVu Sans Mono, monospace" font-size="12.5" font-weight="700" fill="{shade(c, .25)}" xml:space="preserve">{esc(lab.split("|")[0] + ("  " + T(lab.split("|")[1]) if "|" in lab else ""))}</text>')
        text(fx + 160, yy + hh / 2 + 3, desc, 12.5, 600, INK)
        yy += hh
    bullets(x + 28, y + 160, [
        "The usual codecs: images in JPEG, text and graphics with ZIP's DEFLATE.",
        "Fonts are embedded, so the document doesn't depend on the fonts installed.",
        "A scanned PDF is just photos of pages: bigger and with no searchable text.",
        "PDF/A is the version for archiving over decades.",
    ], 470, 14, INK, DOC)


def compress_panel(x, y, w, h):
    card(x, y, w, h, LOSSLESS)
    text(x + 28, y + 40, "Zipping a video doesn't help", 20, 800, LOSSLESS)
    para(x + 28, y + 66, "What's already packed won't shrink again. Size after putting it in a ZIP, as a percentage of the original:", w - 56, 14.5, 400, INK, 1.4)
    rows = [("text and code", 30, LOSSLESS), (".csv spreadsheet", 20, LOSSLESS), (".jpg photo", 99, LOSSY), (".mp4 video", 100, LOSSY)]
    for k, (lab, v, c) in enumerate(rows):
        yy = y + 136 + k * 46
        text(x + 28, yy + 15, lab, 14, 700, INK)
        bx = x + 230
        bw = w - 230 - 90
        a(f'<rect x="{bx}" y="{yy+2}" width="{bw}" height="18" rx="5" fill="#eef2f5"/>')
        a(f'<rect x="{bx}" y="{yy+2}" width="{bw*v/100:.1f}" height="18" rx="5" fill="{c}"/>')
        text(bx + bw + 10, yy + 16, f"≈ {v}%", 13.5, 800, shade(c, .2), raw=True)
    para(x + 28, y + 340, "Typical values. Text repeats a lot; JPEG and MP4 have already been lossily compressed.", w - 56, 13.5, 600, MUTED, 1.35)
    rect(x + 28, y + 376, w - 56, 70, tint(LOSSLESS, .9), None, 0, 10)
    para(x + 48, y + 404, "When sending photos or videos, a ZIP is for bundling everything into one file, not for shrinking it.", w - 96, 14.5, 700, shade(LOSSLESS, .2), 1.35)


def web_panel(x, y, w, h):
    card(x, y, w, h, STREAM)
    text(x + 28, y + 40, "On the web, text travels compressed", 20, 800, STREAM)
    para(x + 28, y + 68, "HTML, CSS, JavaScript and SVG are text. The server compresses them with gzip or Brotli and the browser decompresses them unnoticed.", 470, 14.5, 400, INK, 1.4)
    sx, sy, sw = x + 540, y + 26, w - 568
    rect(sx, sy, 110, 64, tint(STREAM, .9), STREAM, 1.5, 10)
    text(sx + 55, sy + 38, "server", 14, 800, STREAM, "middle")
    rect(sx + sw - 110, sy, 110, 64, tint(STREAM, .9), STREAM, 1.5, 10)
    text(sx + sw - 55, sy + 38, "browser", 14, 800, STREAM, "middle")
    vacuum_bag(sx + sw / 2, sy + 32, 60, 48, TURQUOISE)
    arrow(sx + 116, sy + 32, sx + sw / 2 - 38, sy + 32, MUTED, 2)
    arrow(sx + sw / 2 + 38, sy + 32, sx + sw - 116, sy + 32, MUTED, 2)
    text(sx + sw / 2, sy + 88, "Content-Encoding: br", 13, 700, MUTED, "middle", raw=True)


def build(path):
    begin()
    header(7, "Archives and documents", "Containers for many files and for whole pages", ARCHIVE)
    archive_panel(40, 160, 1240, 370)
    office_panel(1300, 160, 580, 370)
    pdf_panel(40, 550, 1080, 330)
    web_panel(40, 896, 1080, 124)
    compress_panel(1140, 550, 740, 470)
    footer(7, "Approximate compression percentages; they depend heavily on each file's content.")
    end(path)
