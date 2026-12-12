"""Parte 3: áudio (PCM, psicoacústica e os principais codecs)."""
import math
from nucleo import *
from ilustracoes import *
from ..local import *

CODECS = [
    ("FLAC", "Xiph.Org · 2001", True, 700, 1100, "cerca de 700 a 1100 kbit/s",
     "Arquivo de música e lojas de alta qualidade. A Apple tem um irmão, o ALAC, dentro de .m4a.", [".flac"]),
    ("MP3", "MPEG / Fraunhofer · 1993", False, 128, 320, "128 a 320 kbit/s",
     "O clássico: toca em qualquer aparelho. As patentes acabaram em 2017.", [".mp3"]),
    ("AAC", "MPEG · 1997", False, 96, 256, "96 a 256 kbit/s",
     "Sucessor do MP3, soa melhor com menos bits. Apple Music, YouTube, rádio e TV digital.", [".m4a", ".aac", ".mp4"]),
    ("AC-3", "Dolby Digital · 1992", False, 384, 640, "384 a 640 kbit/s (5.1)",
     "Som de cinema com 6 canais. DVD, Blu-ray e televisão.", [".ac3", ".mkv", ".vob"]),
    ("Vorbis", "Xiph.Org · 2002", False, 96, 320, "96 a 320 kbit/s",
     "Alternativa livre ao MP3. Muito usado em jogos e já usado pelo Spotify.", [".ogg"]),
    ("Opus", "IETF · 2012", False, 6, 510, "6 a 510 kbit/s",
     "Serve para voz e para música. Chamadas (WebRTC, WhatsApp, Discord) e YouTube.", [".opus", ".webm", ".ogg"]),
]


def pcm_panel(x, y):
    card(x, y, 900, 300, AUDIO)
    text(x + 28, y + 40, "A mercadoria em bruto: PCM", 20, 800, AUDIO)
    para(x + 28, y + 68, "O microfone dá uma onda contínua. O computador mede-a muitas vezes por segundo e guarda cada medida como um número.", 400, 14.5, 400, INK, 1.4)
    # onda e amostras
    gx, gy, gw, amp = x + 40, y + 222, 380, 46
    for k in range(-3, 4):
        line(gx, gy + k * amp / 3, gx + gw, gy + k * amp / 3, "#e9e3f7", 1)
    pts = " ".join(f"{gx+i:.1f},{gy - amp*math.sin(i/gw*2.6*math.pi):.1f}" for i in range(0, gw + 1, 4))
    a(f'<polyline points="{pts}" fill="none" stroke="{tint(AUDIO, .45)}" stroke-width="3"/>')
    for i in range(0, gw + 1, 19):
        v = amp * math.sin(i / gw * 2.6 * math.pi)
        q = round(v / (amp / 3)) * (amp / 3)
        line(gx + i, gy, gx + i, gy - q, AUDIO, 2)
        a(f'<circle cx="{gx+i}" cy="{gy-q:.1f}" r="4" fill="{AUDIO}"/>')
    text(gx, gy + amp + 26, "cada ponto é uma amostra arredondada a um nível", 13, 600, MUTED, style="italic")
    # a conta
    cx = x + 480
    yy = y + 70
    rows = [("44 100", "amostras por segundo"), ("× 16 bits", "por amostra (65 536 níveis)"), ("× 2 canais", "esquerdo e direito")]
    off = max(tw(T(big), 24, 800) for big, _ in rows) * 1.08 + 22
    for n, (big, small) in enumerate(rows):
        text(cx, yy + n * 50, big, 24, 800, INK, raw=(n == 0))
        text(cx + off, yy + n * 50, small, 14.5, 600, MUTED)
    line(cx, yy + 122, cx + 390, yy + 122, LINE, 2)
    text(cx, yy + 162, "= 1411 kbit/s", 28, 800, AUDIO)
    text(cx, yy + 192, "cerca de 10,6 MB por minuto, a qualidade de um CD", 15, 600, INK)


def mask_panel(x, y):
    w = 960
    card(x, y, w, 300, LOSSY)
    text(x + 28, y + 40, "O truque: só guardar o que se ouve", 20, 800, LOSSY)
    para(x + 28, y + 68, "Um modelo do ouvido (psicoacústica) decide o que pode ser deitado fora antes de embalar.", 430, 14.5, 400, INK, 1.4)
    # espectro
    gx, gy, gw, gh = x + 40, y + 262, 420, 140
    line(gx, gy, gx + gw, gy, MUTED, 1.5)
    for f, lab in ((0, "20 Hz"), (0.5, "1 kHz"), (1, "20 kHz")):
        text(gx + f * gw, gy + 20, lab, 12, 600, MUTED, "middle", raw=True)
    # limiar de audição (U) e curva de mascaramento
    def thr(t):
        return 18 + 95 * (2 * t - 0.9) ** 2 * (1 if t < 0.45 else 0.6) + (60 * (t - 0.85) / 0.15 if t > 0.85 else 0)
    def mask(t):
        d = t - 0.42
        return 105 * math.exp(-(d / (0.075 if d < 0 else 0.13)) ** 2)
    pts = " ".join(f"{gx+t*gw:.1f},{gy-min(gh, max(thr(t), mask(t))):.1f}" for t in [i / 100 for i in range(101)])
    a(f'<polygon points="{gx},{gy} {pts} {gx+gw},{gy}" fill="{tint(LOSSY, .9)}"/>')
    a(f'<polyline points="{pts}" fill="none" stroke="{LOSSY}" stroke-width="2" stroke-dasharray="6 4"/>')
    bars = [(0.08, 52), (0.18, 30), (0.3, 45), (0.36, 66), (0.42, 128), (0.49, 72), (0.55, 44), (0.64, 50), (0.74, 30), (0.82, 38), (0.93, 46)]
    for t, h in bars:
        lim = max(thr(t), mask(t))
        heard = h > lim
        a(f'<rect x="{gx+t*gw-7:.1f}" y="{gy-h:.1f}" width="14" height="{h}" rx="2" fill="{AUDIO if heard else LOSSY}" opacity="{1 if heard else 0.35}"/>')
    # legenda
    lx = x + 500
    items = [(AUDIO, 1, "Ouve-se: guarda-se"), (LOSSY, 0.35, "Abaixo da linha: deita-se fora")]
    for n, (c, op, lab) in enumerate(items):
        a(f'<rect x="{lx}" y="{y+118+n*34}" width="18" height="18" rx="3" fill="{c}" opacity="{op}"/>')
        text(lx + 30, y + 133 + n * 34, lab, 15, 700, INK)
    bullets(lx, y + 206, ["O ouvido é surdo a sons muito graves, muito agudos ou fracos.",
                          "Um som forte tapa os sons fracos de frequência próxima."], 420, 14, INK, LOSSY)


def codec_card(x, y, w, h, item):
    name, who, lossless, v0, v1, rate, use, exts = item
    card(x, y, w, h, AUDIO, band=6)
    text(x + 22, y + 46, name, 30, 800, AUDIO, raw=True)
    text(x + 22, y + 72, who, 13.5, 600, MUTED)
    kind_pill(x + 22, y + 104, lossless, 12.5)
    # barra de débito numa escala de 0 a 1411 kbit/s (PCM de CD)
    bx, by, bw = x + 22, y + 136, w - 44
    a(f'<rect x="{bx}" y="{by}" width="{bw}" height="10" rx="5" fill="#eee9f8"/>')
    x0, x1 = bx + bw * v0 / 1411, bx + bw * v1 / 1411
    a(f'<rect x="{x0:.1f}" y="{by}" width="{max(x1-x0, 6):.1f}" height="10" rx="5" fill="{LOSSLESS if lossless else AUDIO}"/>')
    text(x + 22, by + 32, rate, 14, 800, INK)
    para(x + 22, by + 62, use, w - 44, 14, 400, INK, 1.4)
    ex = x + 22
    for e in exts:
        ex += ext_pill(ex, y + h - 30, e, shade(AUDIO, .1), 13) + 8


def build(path):
    begin()
    header(3, "Áudio", "Do microfone ao ficheiro: amostras, débito e os codecs que as embalam", AUDIO)
    pcm_panel(40, 160)
    mask_panel(920, 160)
    section(40, 498, "OS CODECS DE ÁUDIO MAIS COMUNS · A BARRA MOSTRA O DÉBITO, NA ESCALA DO PCM DE CD", AUDIO)
    w, gap = 292, 17.6
    for i, item in enumerate(CODECS):
        codec_card(40 + i * (w + gap), 516, w, 340, item)
    # rodapé de conceitos
    card(40, 876, 600, 140, STREAM)
    text(66, 910, "Canais: estéreo e 5.1", 18, 800, STREAM)
    para(66, 938, "Estéreo são 2 canais. O 5.1 tem 5 colunas à volta e 1 subwoofer, e cada canal ocupa espaço no contentor.", 330, 14, 400, INK, 1.4)
    # mini sala 5.1
    rx, ry = 440, 890
    a(f'<rect x="{rx}" y="{ry}" width="176" height="112" rx="12" fill="{tint(STREAM, .92)}" stroke="{tint(STREAM, .5)}" stroke-width="1.5"/>')
    a(f'<circle cx="{rx+88}" cy="{ry+70}" r="10" fill="{INK}"/>')
    for sx, sy in ((30, 20), (88, 14), (146, 20), (22, 96), (154, 96)):
        a(f'<rect x="{rx+sx-8}" y="{ry+sy-8}" width="16" height="16" rx="3" fill="{STREAM}"/>')
    a(f'<rect x="{rx+120}" y="{ry+60}" width="22" height="22" rx="4" fill="{shade(STREAM, .3)}"/>')
    card(660, 876, 600, 140, AUDIO)
    text(686, 910, "Mais kbit/s nem sempre é melhor", 18, 800, AUDIO)
    para(686, 938, "Um codec moderno a 128 kbit/s pode soar melhor do que um antigo a 192. E converter de 128 para 320 só aumenta o ficheiro.", 550, 14, 400, INK, 1.4)
    card(1280, 876, 600, 140, LOSSLESS)
    text(1306, 910, "Codec não é extensão", 18, 800, LOSSLESS)
    para(1306, 938, "Um .m4a pode levar AAC ou ALAC. Um .ogg pode levar Vorbis, Opus ou FLAC. Quem manda é o que vai dentro do contentor.", 550, 14, 400, INK, 1.4)
    footer(3, "Anos das primeiras normas ou versões estáveis; débitos típicos para estéreo, exceto AC-3 (5.1).")
    end(path)
