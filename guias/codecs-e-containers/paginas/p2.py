"""Parte 2: vácuo ou concentrado (sem perdas e com perdas)."""
from nucleo import *
from ilustracoes import *
from ..local import *

LOSSLESS_TRICKS = [
    ("Contar repetições", "Em vez de guardar a mesma coisa muitas vezes, guarda-se quantas vezes se repete. É a técnica RLE."),
    ("Apontar para trás", "Quando um pedaço já apareceu, guarda-se só onde está e quanto copiar. É o método LZ77, usado em ZIP, gzip e PNG."),
    ("Códigos curtos para o frequente", "O que aparece muito fica com códigos curtos, o que é raro com códigos longos, como no Morse. É a codificação de Huffman."),
]
LOSSY_TRICKS = [
    ("Sons escondidos", "Um som fraco logo ao lado de um som forte não se ouve. O codec de áudio nem o guarda: é o mascaramento."),
    ("Menos cor do que luz", "Os olhos notam mais o brilho do que a cor. Guarda-se a cor com menos resolução: é a subamostragem de croma."),
    ("Arredondar o pormenor fino", "A imagem é dividida em blocos e convertida em padrões (DCT). Os padrões mais finos são arredondados ou deitados fora."),
]


def rle_demo(x, y):
    seq = [AUDIO] * 6 + [AMBER] * 3
    for k, c in enumerate(seq):
        a(f'<rect x="{x+k*22}" y="{y}" width="20" height="20" rx="3" fill="{c}"/>')
    arrow(x + 206, y + 10, x + 246, y + 10, MUTED, 2)
    for k, (n, c) in enumerate(((6, AUDIO), (3, AMBER))):
        xx = x + 258 + k * 62
        text(xx, y + 16, str(n), 17, 800, INK, raw=True)
        a(f'<rect x="{xx+14}" y="{y}" width="20" height="20" rx="3" fill="{c}"/>')


def lz_demo(x, y):
    text(x, y + 15, "banana banana", 16, 700, INK, raw=True)
    arrow(x + 122, y + 10, x + 148, y + 10, MUTED, 2)
    text(x + 156, y + 15, "banana", 16, 700, INK, raw=True)
    ext_pill(x + 216, y + 9, T("recua 7, copia 6"), LOSSLESS, 12.5)


def huff_demo(x, y):
    for k, (ch, code) in enumerate((("a", "0"), ("n", "10"), ("b", "110"), ("z", "11110"))):
        xx = x + k * 90
        text(xx, y + 15, ch, 18, 800, INK, raw=True)
        text(xx + 16, y + 15, "= " + code, 15, 700, LOSSLESS, raw=True)


def mask_demo(x, y):
    bars = [12, 16, 46, 14, 10, 34, 8]
    for k, h in enumerate(bars):
        c = LOSSY if k in (1, 3) else AUDIO
        op = 0.3 if k in (1, 3) else 1
        a(f'<rect x="{x+k*24}" y="{y+24-h}" width="18" height="{h}" rx="2" fill="{c}" opacity="{op}"/>')
    text(x + 180, y + 20, "os rosa claros não se ouvem", 13.5, 600, MUTED, style="italic")


def chroma_demo(x, y):
    for k in range(8):
        a(f'<rect x="{x+(k%4)*13}" y="{y-6+(k//4)*13}" width="12" height="12" fill="{["#334155","#64748b","#94a3b8","#cbd5e1"][k%4]}"/>')
    text(x + 62, y + 12, "+", 18, 800, MUTED, raw=True)
    for k in range(2):
        a(f'<rect x="{x+82+k*26}" y="{y-6}" width="25" height="25" fill="{[LOSSY, AMBER][k]}" opacity="0.8"/>')
    text(x + 150, y + 12, "brilho fino, cor em blocos", 13.5, 600, MUTED, style="italic")


def dct_demo(x, y):
    for i in range(4):
        for j in range(4):
            v = max(0, 1 - (i + j) * 0.3)
            keep = i + j < 3
            fill = LOSSY if keep else "#e5e7eb"
            a(f'<rect x="{x+j*15}" y="{y-14+i*12}" width="14" height="11" fill="{fill}" opacity="{0.25 + 0.75 * v if keep else 1:.2f}"/>')
    text(x + 72, y + 12, "padrões finos arredondados a zero", 13.5, 600, MUTED, style="italic")


def build(path):
    begin()
    header(2, "Vácuo ou concentrado", "Há duas formas de embalar: sem perder nada ou deitando fora o que mal se nota", LOSSY)
    cols = [(40, LOSSLESS, "SEM PERDAS · SACO A VÁCUO", "Tira o ar, não a roupa: ao desembalar, os bits voltam exatamente iguais.",
             LOSSLESS_TRICKS, [rle_demo, lz_demo, huff_demo], "Usado em ZIP, 7z, PNG, GIF e FLAC. Ideal para texto, programas e gráficos."),
            (970, LOSSY, "COM PERDAS · SUMO CONCENTRADO", "Tira a água: cabe muito mais, mas o sumo reconstituído já não é o original.",
             LOSSY_TRICKS, [mask_demo, chroma_demo, dct_demo], "Usado em MP3, AAC, Opus, JPEG, WebP, AVIF, H.264 e AV1. Ideal para som, fotos e vídeo.")]
    for (x0, c, title, sub, tricks, demos, use) in cols:
        region(x0, 160, 910, 590, tint(c, .94), tint(c, .55))
        if c == LOSSLESS:
            vacuum_bag(x0 + 840, 214, 70, 64, c)
        else:
            concentrate(x0 + 840, 216, 1.15, c)
        text(x0 + 28, 202, title, 17, 800, shade(c, .1), extra='letter-spacing="1.5"')
        para(x0 + 28, 232, sub, 760, 16.5, 600, INK, 1.35)
        for i, ((t, d), demo) in enumerate(zip(tricks, demos)):
            y = 286 + i * 140
            card(x0 + 20, y, 870, 128, c)
            text(x0 + 46, y + 34, t, 18, 800, shade(c, .1))
            para(x0 + 46, y + 62, d, 440, 14.5, 400, INK, 1.38)
            demo(x0 + 500, y + 48)
        text(x0 + 28, 730, use, 15, 700, shade(c, .15))
    # quanto se poupa
    rect(40, 772, 1180, 252, "#fff", LINE, 2, 18)
    text(68, 810, "Uma música de 3 minutos em cada embalagem", 19, 800, INK)
    bitrate_bars(68, 828, 1130, [
        ("WAV (PCM, sem compressão)", 0, 31.8, SLATE, "31,8 MB"),
        ("FLAC (sem perdas)", 16, 22, LOSSLESS, "cerca de 16 a 22 MB"),
        ("MP3 a 320 kbit/s", 0, 7.2, LOSSY, "7,2 MB"),
        ("AAC a 128 kbit/s", 0, 2.9, LOSSY, "2,9 MB"),
        ("Opus a 96 kbit/s", 0, 2.2, LOSSY, "2,2 MB"),
    ], 40, rh=36, label_w=260)
    card(1240, 772, 640, 252, LOSSY)
    text(1270, 812, "Não se concentra duas vezes", 19, 800, LOSSY)
    para(1270, 842, "Cada nova compressão com perdas deita fora mais um pouco. E converter um MP3 para FLAC não devolve o que se perdeu: só embala a vácuo um sumo que já era concentrado.", 590, 15.5, 400, INK, 1.42)
    para(1270, 942, "Regra prática: guardar o original sem perdas e fazer cópias com perdas para partilhar.", 590, 15.5, 700, INK, 1.42)
    footer(2, "Tamanhos calculados a partir do débito (bits por segundo × duração); o FLAC varia com a música.")
    end(path)
