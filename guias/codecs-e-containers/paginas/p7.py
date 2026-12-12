"""Parte 7: arquivos (ZIP, tar, 7z) e documentos (PDF, formatos de escritório)."""
from nucleo import *
from ilustracoes import *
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
    text(x + 28, y + 40, "Arquivos: um contentor para muitos ficheiros", 20, 800, shade(ARCHIVE, .1))
    para(x + 28, y + 66, "Juntam pastas inteiras num só ficheiro e quase sempre comprimem sem perdas. A diferença está na ordem: embalar cada caixa ou o contentor inteiro.", w - 56, 14.5, 400, INK, 1.4)
    cols = [
        ("ZIP", [".zip"], "Cada ficheiro é comprimido à parte e há um índice no fim. Tira-se um ficheiro sem mexer nos outros.", "each"),
        ("tar.gz · tar.xz", [".tar.gz", ".tar.xz"], "O tar só junta, sem comprimir. Depois o gzip ou o xz comprimem o bloco todo: poupa mais.", "whole"),
        ("7z", [".7z"], "Compressão sólida com LZMA: costuma dar os ficheiros mais pequenos, mas é mais lento.", "whole"),
        ("RAR", [".rar"], "Formato fechado do WinRAR. Abrir é gratuito; criar precisa de licença.", "whole"),
    ]
    cw = (w - 56 - 3 * 18) / 4
    for k, (name, exts, desc, mode) in enumerate(cols):
        cx = x + 28 + k * (cw + 18)
        cy = y + 100
        rect(cx, cy, cw, h - 120, tint(ARCHIVE, .94), tint(ARCHIVE, .6), 1.5, 12)
        text(cx + 18, cy + 32, name, 19, 800, shade(ARCHIVE, .15), raw=True)
        # mini esquema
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
    text(x + 28, y + 40, "Disfarçados de ZIP", 20, 800, DOC)
    para(x + 28, y + 66, "Muitos formatos são, por dentro, um ZIP com pastas de XML e imagens. Muda a extensão para .zip e abre:", w - 56, 14.5, 400, INK, 1.4)
    ex, ey = x + 28, y + 136
    for e in [".docx", ".xlsx", ".pptx", ".odt", ".epub", ".jar", ".apk"]:
        pw = ext_pill(ex, ey, e, DOC, 13)
        ex += pw + 8
    # árvore
    tx, ty = x + 40, y + 176
    rows = [(0, T("relatorio.docx"), ARCHIVE), (1, "[Content_Types].xml", SLATE), (1, "word/", ARCHIVE),
            (2, "document.xml  ← o texto", SLATE), (2, "styles.xml  ← os estilos", SLATE), (2, "media/image1.png  ← as imagens", IMAGE)]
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
    text(x + 28, y + 40, "PDF: uma página embalada para sair igual em todo o lado", 20, 800, DOC)
    para(x + 28, y + 66, "Leva tudo o que é preciso para desenhar cada página: texto, posições, fontes e imagens. Por dentro é um contentor de objetos.", 470, 14.5, 400, INK, 1.4)
    # estrutura do ficheiro
    fx, fy, fw = x + 540, y + 62, w - 570
    segs = [("%PDF-1.7", "cabeçalho com a versão", SLATE, 34),
            ("1 0 obj|página", "tamanho e lista do que desenhar", DOC, 40),
            ("2 0 obj|texto", "palavras e posições, comprimidas com Flate", DOC, 40),
            ("3 0 obj|fonte", "a letra vai embutida no ficheiro", AUDIO, 40),
            ("4 0 obj|imagem", "uma foto em JPEG (DCT) ou PNG (Flate)", IMAGE, 40),
            ("xref", "o índice: onde começa cada objeto", ORANGE, 34),
            ("trailer  %%EOF", "por onde começar a ler", SLATE, 34)]
    yy = fy
    for lab, desc, c, hh in segs:
        a(f'<rect x="{fx}" y="{yy}" width="{fw}" height="{hh-4}" rx="6" fill="{tint(c, .88)}" stroke="{tint(c, .45)}" stroke-width="1.3"/>')
        a(f'<text x="{fx+12}" y="{yy+hh/2+3}" font-family="DejaVu Sans Mono, monospace" font-size="12.5" font-weight="700" fill="{shade(c, .25)}" xml:space="preserve">{esc(lab.split("|")[0] + ("  " + T(lab.split("|")[1]) if "|" in lab else ""))}</text>')
        text(fx + 160, yy + hh / 2 + 3, desc, 12.5, 600, INK)
        yy += hh
    bullets(x + 28, y + 160, [
        "Os mesmos codecs de sempre: imagens em JPEG, texto e gráficos com o DEFLATE do ZIP.",
        "As fontes vão embutidas, por isso o documento não depende das letras instaladas.",
        "Um PDF digitalizado é só fotografias de páginas: maior e sem texto pesquisável.",
        "O PDF/A é a versão para arquivo durante décadas.",
    ], 470, 14, INK, DOC)


def compress_panel(x, y, w, h):
    card(x, y, w, h, LOSSLESS)
    text(x + 28, y + 40, "Zipar um vídeo não adianta", 20, 800, LOSSLESS)
    para(x + 28, y + 66, "O que já foi embalado não volta a encolher. Tamanho depois de pôr num ZIP, em percentagem do original:", w - 56, 14.5, 400, INK, 1.4)
    rows = [("texto e código", 30, LOSSLESS), ("folha de cálculo .csv", 20, LOSSLESS), ("foto .jpg", 99, LOSSY), ("vídeo .mp4", 100, LOSSY)]
    for k, (lab, v, c) in enumerate(rows):
        yy = y + 136 + k * 46
        text(x + 28, yy + 15, lab, 14, 700, INK)
        bx = x + 230
        bw = w - 230 - 90
        a(f'<rect x="{bx}" y="{yy+2}" width="{bw}" height="18" rx="5" fill="#eef2f5"/>')
        a(f'<rect x="{bx}" y="{yy+2}" width="{bw*v/100:.1f}" height="18" rx="5" fill="{c}"/>')
        text(bx + bw + 10, yy + 16, f"≈ {v}%", 13.5, 800, shade(c, .2), raw=True)
    para(x + 28, y + 340, "Valores típicos. O texto repete muito; o JPEG e o MP4 já foram comprimidos com perdas.", w - 56, 13.5, 600, MUTED, 1.35)
    rect(x + 28, y + 376, w - 56, 70, tint(LOSSLESS, .9), None, 0, 10)
    para(x + 48, y + 404, "Para enviar fotos ou vídeos, o ZIP serve para juntar tudo num ficheiro, não para encolher.", w - 96, 14.5, 700, shade(LOSSLESS, .2), 1.35)


def web_panel(x, y, w, h):
    card(x, y, w, h, STREAM)
    text(x + 28, y + 40, "Na web, o texto viaja comprimido", 20, 800, STREAM)
    para(x + 28, y + 68, "HTML, CSS, JavaScript e SVG são texto. O servidor comprime-os com gzip ou Brotli e o browser descomprime sem se notar.", 470, 14.5, 400, INK, 1.4)
    sx, sy, sw = x + 540, y + 26, w - 568
    rect(sx, sy, 110, 64, tint(STREAM, .9), STREAM, 1.5, 10)
    text(sx + 55, sy + 38, "servidor", 14, 800, STREAM, "middle")
    rect(sx + sw - 110, sy, 110, 64, tint(STREAM, .9), STREAM, 1.5, 10)
    text(sx + sw - 55, sy + 38, "browser", 14, 800, STREAM, "middle")
    vacuum_bag(sx + sw / 2, sy + 32, 60, 48, TURQUOISE)
    arrow(sx + 116, sy + 32, sx + sw / 2 - 38, sy + 32, MUTED, 2)
    arrow(sx + sw / 2 + 38, sy + 32, sx + sw - 116, sy + 32, MUTED, 2)
    text(sx + sw / 2, sy + 88, "Content-Encoding: br", 13, 700, MUTED, "middle", raw=True)


def build(path):
    begin()
    header(7, "Arquivos e documentos", "Contentores para muitos ficheiros e para páginas inteiras", ARCHIVE)
    archive_panel(40, 160, 1240, 370)
    office_panel(1300, 160, 580, 370)
    pdf_panel(40, 550, 1080, 330)
    web_panel(40, 896, 1080, 124)
    compress_panel(1140, 550, 740, 470)
    footer(7, "Percentagens de compressão aproximadas; dependem muito do conteúdo de cada ficheiro.")
    end(path)
