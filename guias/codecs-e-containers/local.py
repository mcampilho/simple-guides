"""Codecs e containers: cores por tipo de conteúdo e pequenos blocos de página."""
from nucleo.paleta import (INK, MUTED, LINE, RED, ORANGE, AMBER, BLUE, GREEN, TEAL, PURPLE,
                           INDIGO, VIOLET, OCHRE, TURQUOISE, PINK, SLATE, BROWN)
from nucleo.svg import a, text, para, rect, badge, T, tw
from ilustracoes.biologia import tint, shade

# cores com significado neste guia
AUDIO, IMAGE, VIDEO = PURPLE, GREEN, BLUE
ARCHIVE, DOC, STREAM, TXT = OCHRE, BROWN, INDIGO, TEAL
LOSSLESS, LOSSY = TURQUOISE, PINK


def kind_pill(x, y, lossless, size=12.5):
    """Etiqueta 'sem perdas' / 'com perdas' a começar em x (centro vertical em y). Devolve a largura."""
    lab = T("sem perdas" if lossless else "com perdas")
    c = LOSSLESS if lossless else LOSSY
    w = tw(lab, size, 800) + 18
    a(f'<rect x="{x:.1f}" y="{y-size*0.95:.1f}" width="{w:.1f}" height="{size*1.75:.1f}" rx="{size*0.87:.1f}" fill="{tint(c, .85)}" stroke="{c}" stroke-width="1.4"/>')
    text(x + w / 2, y + size * 0.33, lab, size, 800, shade(c, .15), "middle", raw=True)
    return w


def ext_pill(x, y, ext, color, size=14):
    """Extensão de ficheiro em estilo etiqueta, a começar em x. Devolve a largura."""
    w = tw(ext, size, 800) + 16
    a(f'<rect x="{x:.1f}" y="{y-size*0.95:.1f}" width="{w:.1f}" height="{size*1.7:.1f}" rx="5" fill="{color}"/>')
    text(x + w / 2, y + size * 0.3, ext, size, 800, "#fff", "middle", raw=True)
    return w


def hexbytes(x, y, items, color, size=14):
    """Bytes de assinatura: items = [(hex, char), ...]. Devolve x final."""
    for hx, ch in items:
        a(f'<rect x="{x:.1f}" y="{y-22:.1f}" width="40" height="44" rx="6" fill="{tint(color, .88)}" stroke="{tint(color, .4)}" stroke-width="1.3"/>')
        text(x + 20, y - 3, hx, size, 800, shade(color, .2), "middle", raw=True)
        text(x + 20, y + 15, ch, 11.5, 600, MUTED, "middle", raw=True)
        x += 44
    return x


def step(n, x, y, w, title, body, color, size=16):
    """Passo numerado: devolve o y a seguir."""
    badge(x + 20, y + 6, n, color, 18, 19)
    yy = para(x + 52, y + 13, title, w - 52, 19, 800, color, 1.25)
    return para(x + 52, yy + 6, body, w - 52, size, 400, INK, 1.4) + 18


def section(x, y, label, color=MUTED):
    text(x, y, label, 15, 800, color, extra='letter-spacing="2"')


def bitrate_bars(x, y, w, rows, vmax, color_default=SLATE, unit="kbit/s", rh=40, label_w=200, log=False):
    """Barras horizontais: rows = [(rótulo, valor_min, valor_max, cor, nota)]."""
    import math
    bw = w - label_w - 20

    def X(v):
        if log:
            return x + label_w + bw * math.log10(max(v, 1)) / math.log10(vmax)
        return x + label_w + bw * v / vmax

    for i, (lab, v0, v1, c, note) in enumerate(rows):
        yy = y + i * rh
        text(x, yy + rh / 2 + 5, lab, 15, 700, INK)
        c = c or color_default
        x0, x1 = (X(v0), X(v1)) if v0 != v1 else (x + label_w, X(v1))
        if v0 != v1:
            a(f'<rect x="{x+label_w:.1f}" y="{yy+rh*0.3:.1f}" width="{x0-x-label_w:.1f}" height="{rh*0.4:.1f}" rx="4" fill="{c}" opacity="0.15"/>')
        a(f'<rect x="{x0:.1f}" y="{yy+rh*0.22:.1f}" width="{max(x1-x0, 4):.1f}" height="{rh*0.56:.1f}" rx="5" fill="{c}"/>')
        if note:
            text(x1 + 10, yy + rh / 2 + 5, note, 13.5, 700, shade(c, .1))
