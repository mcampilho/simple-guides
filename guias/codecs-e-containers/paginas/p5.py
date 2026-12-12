"""Parte 5: vídeo (fotogramas I, P e B, gerações de codecs)."""
from nucleo import *
from ilustracoes import *
from ..local import *

# (nome, alcunha, ano, quem, débito relativo, livre, usos)
CODECS = [
    ("MPEG-2", "H.262", "1995", "MPEG e ITU", 100, False, "DVD e televisão digital clássica."),
    ("H.264", "AVC", "2003", "MPEG e ITU", 50, False, "Blu-ray, web, câmaras: toca em quase tudo."),
    ("HEVC", "H.265", "2013", "MPEG e ITU", 25, False, "4K, Blu-ray UHD e vídeos do iPhone."),
    ("VP9", "WebM", "2013", "Google", 28, True, "YouTube e browsers. Livre de royalties."),
    ("AV1", "AOMedia", "2018", "consórcio aberto", 19, True, "YouTube, Netflix e videochamadas. Livre."),
    ("VVC", "H.266", "2020", "MPEG e ITU", 13, False, "O mais eficiente, mas ainda raro."),
]


def scene(x, y, w, h, ball_t=0.3, mode="full"):
    """Pequena cena: céu, chão e uma bola. mode: full, diff, bidir."""
    if mode == "full":
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#bae6fd"/>')
        a(f'<rect x="{x}" y="{y+h*0.68}" width="{w}" height="{h*0.32}" rx="0" fill="#86efac"/>')
        a(f'<circle cx="{x+w*0.82}" cy="{y+h*0.24}" r="{h*0.1}" fill="#fde68a"/>')
        a(f'<path d="M{x+w*0.1} {y+h*0.68} l{w*0.08} {-h*0.2} l{w*0.08} {h*0.2} Z" fill="#16a34a"/>')
    else:
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.2" stroke-dasharray="4 3"/>')
    bx, by = x + w * ball_t, y + h * 0.5
    a(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{h*0.13:.1f}" fill="{ORANGE}"/>')
    if mode != "full":
        arrow(bx - w * 0.28, by, bx - h * 0.16, by, VIDEO, 2)
        if mode == "bidir":
            arrow(bx + w * 0.28, by, bx + h * 0.16, by, VIDEO, 2)


def raw_panel(x, y, w, h):
    card(x, y, w, h, VIDEO)
    text(x + 28, y + 40, "A mercadoria em bruto: muitas fotos", 20, 800, VIDEO)
    para(x + 28, y + 68, "Um vídeo são imagens mostradas depressa, normalmente 24 a 60 por segundo.", 560, 14.5, 400, INK, 1.4)
    # película
    fx, fy = x + 28, y + 108
    a(f'<rect x="{fx}" y="{fy}" width="250" height="76" rx="6" fill="#1e293b"/>')
    for k in range(10):
        a(f'<rect x="{fx+6+k*24.5}" y="{fy+5}" width="12" height="6" rx="1.5" fill="#64748b"/>')
        a(f'<rect x="{fx+6+k*24.5}" y="{fy+65}" width="12" height="6" rx="1.5" fill="#64748b"/>')
    for k in range(4):
        scene(fx + 8 + k * 60, fy + 15, 54, 46, 0.25 + k * 0.15)
    cx = x + 310
    text(cx, y + 124, "6,2 MB por fotograma", 17, 800, INK)
    text(cx, y + 150, "× 30 fotogramas por segundo", 17, 800, INK)
    line(cx, y + 164, x + w - 28, y + 164, LINE, 2)
    text(cx, y + 196, "= 1,5 Gbit/s", 26, 800, VIDEO)
    para(x + 28, y + 236, "Cerca de 11 GB por minuto em Full HD. Em streaming chega com 5 a 8 Mbit/s: 200 a 300 vezes menos.", w - 56, 14.5, 600, INK, 1.4)


def frames_panel(x, y, w, h):
    card(x, y, w, h, VIDEO)
    text(x + 28, y + 40, "O truque: só despachar o que muda", 20, 800, VIDEO)
    seq = "IBBPBBPBBI"
    kinds = {"I": ("full", VIDEO, "I"), "P": ("diff", TEAL, "P"), "B": ("bidir", VIOLET, "B")}
    sizes = {"I": 1.0, "P": 0.42, "B": 0.2}
    fw, gap = 98, 12
    sx = x + 28
    for k, ch in enumerate(seq):
        mode, c, lab = kinds[ch]
        fx = sx + k * (fw + gap)
        scene(fx, y + 60, fw, 66, 0.18 + 0.064 * k, mode)
        text(fx + fw / 2, y + 144, lab, 15, 800, c, "middle", raw=True)
        bh = 52 * sizes[ch]
        a(f'<rect x="{fx+fw/2-14}" y="{y+204-bh:.1f}" width="28" height="{bh:.1f}" rx="3" fill="{c}"/>')
    text(sx, y + 226, "tamanho de cada fotograma depois de embalado", 12.5, 600, MUTED, style="italic")
    lx = x + 28
    items = [(VIDEO, "I", "Imagem completa, como uma foto. É o contentor cheio."),
             (TEAL, "P", "Só o que mudou desde uma imagem anterior."),
             (VIOLET, "B", "Diferenças em relação à anterior e à seguinte. A mais pequena.")]
    # legenda em linha
    xx = lx
    for c, l, d in items:
        badge(xx + 12, y + 262, l, c, 12, 14)
        para(xx + 32, y + 258, d, 300, 13.5, 400, INK, 1.35)
        xx += 360


def codec_card(x, y, w, h, item):
    name, alias, year, who, rel, free, use = item
    card(x, y, w, h, VIDEO, band=6)
    text(x + 22, y + 44, name, 28, 800, VIDEO, raw=True)
    text(x + 22, y + 70, alias + " · " + year + " · " + T(who), 13.5, 600, MUTED, raw=True)
    lab = T("livre de royalties") if free else T("com patentes pagas")
    c = LOSSLESS if free else AMBER
    pw = tw(lab, 12, 800) + 18
    a(f'<rect x="{x+22}" y="{y+86}" width="{pw:.1f}" height="22" rx="11" fill="{tint(c, .85)}" stroke="{c}" stroke-width="1.3"/>')
    text(x + 22 + pw / 2, y + 101.5, lab, 12, 800, shade(c, .3), "middle", raw=True)
    para(x + 22, y + 136, use, w - 44, 14, 400, INK, 1.4)
    # barra de débito relativo
    by = y + h - 56
    text(x + 22, by, "débito para a mesma qualidade", 12, 700, MUTED)
    bw = w - 44
    a(f'<rect x="{x+22}" y="{by+10}" width="{bw}" height="12" rx="6" fill="#e6eefb"/>')
    a(f'<rect x="{x+22}" y="{by+10}" width="{bw*rel/100*0.78:.1f}" height="12" rx="6" fill="{VIDEO}"/>')
    text(x + 22 + bw * rel / 100 * 0.78 + 8, by + 21, f"≈ {rel}%", 12.5, 800, shade(VIDEO, .2), raw=True)


def build(path):
    begin()
    header(5, "Vídeo", "Imagens em sequência: só se despacha o que muda de uma para a outra", VIDEO)
    raw_panel(40, 160, 620, 290)
    frames_panel(680, 160, 1200, 290)
    section(40, 488, "GERAÇÕES DE CODECS DE VÍDEO · CADA UMA PRECISA DE CERCA DE METADE DOS BITS DA ANTERIOR", VIDEO)
    w, gap = 292, 17.6
    # linha do tempo
    line(40, 512, 1880, 512, tint(VIDEO, .6), 3)
    for i, item in enumerate(CODECS):
        x = 40 + i * (w + gap)
        a(f'<circle cx="{x+w/2:.1f}" cy="512" r="7" fill="{VIDEO}"/>')
        codec_card(x, 528, w, 262, item)
    # fundo
    card(40, 810, 600, 210, TEAL)
    text(66, 846, "Setas de movimento", 18, 800, TEAL)
    para(66, 874, "Em vez de guardar outra vez a bola, guarda-se uma seta: «o bloco daqui foi para ali». Só se acrescenta o pouco que não bate certo.", 330, 14, 400, INK, 1.4)
    gx, gy = 420, 836
    for i in range(5):
        for j in range(6):
            a(f'<rect x="{gx+j*32}" y="{gy+i*32}" width="31" height="31" fill="{tint(TEAL, .9)}" stroke="#fff" stroke-width="1"/>')
    a(f'<rect x="{gx+32}" y="{gy+64}" width="31" height="31" fill="{ORANGE}" opacity="0.3"/>')
    a(f'<rect x="{gx+128}" y="{gy+64}" width="31" height="31" fill="{ORANGE}"/>')
    arrow(gx + 64, gy + 80, gx + 124, gy + 80, TEAL, 3)
    card(660, 810, 600, 210, VIDEO)
    text(686, 846, "Mais píxeis, mais carga", 18, 800, VIDEO)
    for k, (lab, mp, s) in enumerate((("720p", "0,9 MP", 0.33), ("1080p", "2,1 MP", 0.5), ("4K", "8,3 MP", 1.0))):
        ww, hh = 250 * s, 140 * s
        a(f'<rect x="{1000}" y="{1000-hh:.1f}" width="{ww:.1f}" height="{hh:.1f}" fill="none" stroke="{shade(VIDEO, .1*k)}" stroke-width="2" rx="3"/>')
        text(1006, 1000 - hh + 16, lab, 12.5, 700, VIDEO, raw=True)
    para(686, 874, "720p tem 0,9 milhões de píxeis, 1080p tem 2,1 e o 4K tem 8,3: quatro vezes o Full HD. Com um codec mais novo, o débito não precisa de subir tanto.", 290, 14, 400, INK, 1.4)
    card(1280, 810, 600, 210, OCHRE)
    text(1306, 846, "Embalar custa mais do que desembalar", 18, 800, OCHRE)
    para(1306, 874, "Codificar bem pode demorar muito mais do que o próprio vídeo. Ver é rápido, sobretudo quando o telemóvel ou a placa gráfica têm um descodificador em hardware para esse codec.", 550, 14, 400, INK, 1.4)
    para(1306, 962, "Por isso um codec novo só se espalha quando os aparelhos o trazem de fábrica.", 550, 14, 700, INK, 1.4)
    footer(5, "Débitos relativos aproximados, para comparar gerações; na prática variam com o conteúdo e o codificador.")
    end(path)
