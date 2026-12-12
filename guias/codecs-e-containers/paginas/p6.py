"""Parte 6: os contentores (estrutura, assinaturas e formatos)."""
from nucleo import *
from ilustracoes import *
from ..local import *

CONT = ORANGE

MAGIC = [
    ("PNG", IMAGE, [("89", "·"), ("50", "P"), ("4E", "N"), ("47", "G")], ""),
    ("JPEG", IMAGE, [("FF", "·"), ("D8", "·"), ("FF", "·")], ""),
    ("PDF", DOC, [("25", "%"), ("50", "P"), ("44", "D"), ("46", "F")], ""),
    ("ZIP", ARCHIVE, [("50", "P"), ("4B", "K"), ("03", "·"), ("04", "·")], "também .docx, .xlsx, .epub e .apk"),
    ("MKV", VIDEO, [("1A", "·"), ("45", "E"), ("DF", "·"), ("A3", "·")], "também .webm"),
    ("MP4", VIDEO, [("66", "f"), ("74", "t"), ("79", "y"), ("70", "p")], "a partir do 5.º byte; também .m4a e .mov"),
]

# (nome, extensões, origem, o que leva, descrição)
CONTAINERS = [
    ("MP4", [".mp4", ".m4a", ".mov"], "ISO/MPEG · 2001", "H.264, HEVC, AV1, AAC, ALAC",
     "O mais universal. O .m4a é o mesmo contentor só com áudio; o .mov da Apple é o pai."),
    ("Matroska", [".mkv", ".webm"], "aberto · 2002", "quase qualquer codec",
     "Leva vários áudios, legendas e capítulos. O WebM é uma versão para a web."),
    ("AVI", [".avi"], "Microsoft · 1992", "codecs antigos (DivX, MP3)",
     "Veterano dos anos 90. Funciona, mas lida mal com codecs modernos."),
    ("MPEG-TS", [".ts", ".m2ts"], "MPEG · 1995", "MPEG-2, H.264, HEVC, AAC, AC-3",
     "Pacotes pequenos de 188 bytes: aguenta falhas na emissão de TV."),
    ("Ogg", [".ogg", ".opus", ".oga"], "Xiph.Org · 1993", "Vorbis, Opus, FLAC",
     "O contentor livre da família Xiph, usado sobretudo para áudio."),
    ("WAV", [".wav"], "Microsoft e IBM · 1991", "quase sempre PCM",
     "Áudio normalmente sem compressão, usado na edição de som."),
]


def mp4_panel(x, y, w, h):
    card(x, y, w, h, CONT)
    text(x + 28, y + 40, "Por dentro de um .mp4: caixas dentro de caixas", 20, 800, CONT)
    bx, by = x + 28, y + 64
    # ftyp
    def box(xx, yy, ww, hh, lab, c, sub=None, fill=None):
        a(f'<rect x="{xx}" y="{yy}" width="{ww}" height="{hh}" rx="8" fill="{fill or tint(c, .9)}" stroke="{c}" stroke-width="1.6"/>')
        text(xx + 12, yy + 22, lab, 14, 800, shade(c, .2), raw=True)
        if sub:
            text(xx + 12 + tw(lab, 14, 800) + 14, yy + 22, sub, 12.5, 600, MUTED)
    box(bx, by, 150, 50, "ftyp", CONT)
    text(bx + 12, by + 41, "que formato é", 12, 600, MUTED)
    box(bx + 162, by, 400, 200, "moov", CONT, "o manifesto")
    box(bx + 176, by + 34, 180, 70, "trak", VIDEO, "vídeo", "#fff")
    text(bx + 188, by + 78, "H.264 · 1920×1080", 12, 600, INK, raw=True)
    text(bx + 188, by + 94, "onde está cada fotograma", 11.5, 600, MUTED)
    box(bx + 368, by + 34, 180, 70, "trak", AUDIO, "áudio", "#fff")
    text(bx + 380, by + 78, "AAC · 48 kHz", 12, 600, INK, raw=True)
    text(bx + 380, by + 94, "onde está cada bloco", 11.5, 600, MUTED)
    box(bx + 176, by + 116, 372, 70, "udta", SLATE, "metadados", "#fff")
    text(bx + 188, by + 160, "título, data, capa, capítulos", 12, 600, INK)
    box(bx + 574, by, w - 56 - 574, 200, "mdat", CONT, "a mercadoria")
    # pedaços intercalados
    mx = bx + 588
    seq = "VVAVVAVVAVVA"
    cw = (w - 56 - 574 - 28) / 6
    for k, ch in enumerate(seq):
        c = VIDEO if ch == "V" else AUDIO
        xx = mx + (k % 6) * cw
        yy = by + 42 + (k // 6) * 54
        a(f'<rect x="{xx:.1f}" y="{yy}" width="{cw-6:.1f}" height="44" rx="5" fill="{c}" opacity="{0.9 if ch == "V" else 0.75}"/>')
        text(xx + (cw - 6) / 2, yy + 28, ch, 14, 800, "#fff", "middle", raw=True)
    text(mx, by + 168, "vídeo e áudio intercalados", 12, 600, MUTED, style="italic")
    para(x + 28, y + 292, "O manifesto diz onde está cada pedaço e quando o mostrar, para o som e a imagem saírem acertados. Se estiver no início do ficheiro, o vídeo começa a tocar antes de chegar todo.", w - 56, 14, 400, INK, 1.4)


def magic_panel(x, y, w, h):
    card(x, y, w, h, SLATE)
    text(x + 28, y + 40, "A etiqueta verdadeira está nos primeiros bytes", 20, 800, INK)
    para(x + 28, y + 66, "Cada formato começa com uma assinatura fixa (o «número mágico»). É assim que os programas o reconhecem, mesmo com a extensão errada.", w - 56, 14, 400, INK, 1.4)
    for k, (name, c, items, note) in enumerate(MAGIC):
        cx = x + 28 + (k // 3) * 390
        yy = y + 136 + (k % 3) * 72
        text(cx, yy + 6, name, 16, 800, shade(c, .1), raw=True)
        hexbytes(cx + 66, yy, items, c, 14)
        if note:
            text(cx + 66, yy + 40, note, 12.5, 600, MUTED)


def cont_card(x, y, w, h, item):
    name, exts, who, carries, desc = item
    card(x, y, w, h, CONT, band=6)
    ex = x + 20
    for e in exts:
        ex += ext_pill(ex, y + 36, e, CONT, 14) + 8
    text(x + 20, y + 84, name, 22, 800, INK, raw=True)
    text(x + 20, y + 108, who, 13, 600, MUTED)
    text(x + 20, y + 140, "leva", 12, 800, MUTED, extra='letter-spacing="1.2"')
    para(x + 20, y + 160, carries, w - 40, 13.5, 700, shade(CONT, .2), 1.35)
    para(x + 20, y + 206, desc, w - 40, 13.5, 400, INK, 1.4)


def build(path):
    begin()
    header(6, "Os contentores", "O ficheiro é o contentor: arruma as pistas, mantém-nas acertadas e leva o manifesto", CONT)
    mp4_panel(40, 160, 1000, 350)
    magic_panel(1060, 160, 820, 350)
    section(40, 548, "CONTENTORES DE ÁUDIO E VÍDEO · A EXTENSÃO É SÓ A ETIQUETA COLADA POR FORA", CONT)
    w, gap = 292, 17.6
    for i, item in enumerate(CONTAINERS):
        cont_card(40 + i * (w + gap), 566, w, 270, item)
    # fundo
    card(40, 856, 600, 164, AUDIO)
    text(66, 890, "Um .mp3 é quase só mercadoria", 18, 800, AUDIO)
    sx, sy = 66, 908
    a(f'<rect x="{sx}" y="{sy}" width="92" height="34" rx="5" fill="{AMBER}"/>')
    text(sx + 46, sy + 22, "ID3", 13, 800, "#fff", "middle", raw=True)
    for k in range(9):
        a(f'<rect x="{sx+98+k*50}" y="{sy}" width="46" height="34" rx="5" fill="{AUDIO}" opacity="{0.55 + 0.05*k:.2f}"/>')
    para(66, 968, "Blocos de som seguidos, com uma etiqueta ID3 para título, artista e capa. O mesmo para .flac e .aac.", 550, 13.5, 400, INK, 1.38)
    card(660, 856, 600, 164, IMAGE)
    text(686, 890, "As imagens também têm contentor", 18, 800, IMAGE)
    para(686, 918, "O PNG guarda-se em pedaços (cabeçalho, dados, fim). O JPEG leva metadados EXIF: câmara, data e, muitas vezes, a localização GPS. HEIF e AVIF usam caixas como o MP4.", 550, 13.5, 400, INK, 1.38)
    card(1280, 856, 600, 164, TEAL)
    text(1306, 890, "Mudar de contentor sem desembalar", 18, 800, TEAL)
    para(1306, 918, "Passar de .mkv para .mp4 pode ser só mudar a mercadoria de contentor (remux): é rápido e não perde nada. Mudar de codec obriga a desembalar e voltar a embalar, com perdas.", 550, 13.5, 400, INK, 1.38)
    footer(6, "Assinaturas em hexadecimal; um ponto indica um byte que não corresponde a uma letra legível.")
    end(path)
