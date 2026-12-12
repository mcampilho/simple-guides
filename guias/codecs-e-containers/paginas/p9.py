"""Parte 9: qual escolher (cábula, licenças, ferramentas e fontes)."""
from nucleo import *
from ilustracoes import *
from ..local import *

C9 = VIOLET

# (uso, [(extensão ou codec, cor)], nota)
CHEAT = [
    ("Fotografias num site", [("AVIF", IMAGE), ("WebP", IMAGE), ("JPEG", IMAGE)], "o JPEG fica como reserva"),
    ("Logótipos e ícones", [("SVG", DOC), ("PNG", IMAGE)], "vetor sempre que possível"),
    ("Capturas de ecrã e diagramas", [("PNG", IMAGE), ("WebP", IMAGE)], "sem perdas"),
    ("Guardar música sem perder nada", [("FLAC", AUDIO), ("ALAC", AUDIO)], "o ALAC no mundo Apple"),
    ("Música no telemóvel", [("AAC", AUDIO), ("Opus", AUDIO), ("MP3", AUDIO)], "128 a 256 kbit/s"),
    ("Podcasts e chamadas", [("Opus", AUDIO), ("AAC", AUDIO)], "voz aguenta débitos baixos"),
    ("Vídeo para toda a gente abrir", [(".mp4", ORANGE), ("H.264", VIDEO), ("AAC", AUDIO)], "a combinação mais segura"),
    ("Filmes com várias legendas", [(".mkv", ORANGE), ("HEVC", VIDEO), ("AV1", VIDEO)], "um contentor, muitas pistas"),
    ("Vídeo num site", [("AV1", VIDEO), ("VP9", VIDEO), ("H.264", VIDEO)], "com H.264 como reserva"),
    ("Documentos para enviar", [("PDF", DOC)], "PDF/A para arquivar"),
    ("Juntar uma pasta", [(".zip", ARCHIVE), (".7z", ARCHIVE)], "ZIP abre em todo o lado"),
    ("Texto e código", [("UTF-8", TXT)], "sempre"),
]

FREE = ["AV1", "VP9", "Opus", "Vorbis", "FLAC", "MP3", "PNG", "WebP", "AVIF", "JPEG XL", "Matroska", "Ogg"]
PAID = ["H.264", "HEVC", "VVC", "AAC", "HEIC"]

SOURCES = [
    ("RFC 1951", "DEFLATE, a compressão do ZIP e do PNG (1996)"),
    ("RFC 3629", "UTF-8 (2003)"),
    ("RFC 6716", "Opus (2012)"),
    ("RFC 8216", "HTTP Live Streaming, HLS (2017)"),
    ("RFC 9559", "Matroska (2024)"),
    ("ISO/IEC 14496-12", "ISO Base Media File Format, a base do MP4"),
    ("W3C", "Portable Network Graphics (PNG) Specification"),
    ("AOMedia", "AV1 Bitstream and Decoding Process Specification (2019)"),
    ("ISO 32000-2", "PDF 2.0"),
    ("Fraunhofer IIS", "fim do programa de licenças do MP3 (abril de 2017)"),
    ("Ohm et al., 2012", "comparação de eficiência entre HEVC e H.264, IEEE TCSVT"),
    ("Chromium Blog", "suporte de JPEG XL no Chrome (outubro de 2026)"),
]


def cheat_panel(x, y, w, h):
    card(x, y, w, h, C9)
    text(x + 28, y + 40, "Cábula: que embalagem para cada viagem", 20, 800, C9)
    rh = (h - 76) / len(CHEAT)
    for k, (use, picks, note) in enumerate(CHEAT):
        yy = y + 62 + k * rh
        if k % 2 == 0:
            a(f'<rect x="{x+16}" y="{yy:.1f}" width="{w-32}" height="{rh:.1f}" rx="6" fill="#f6f4fd"/>')
        text(x + 30, yy + rh / 2 + 5, use, 15, 700, INK)
        px = x + 380
        for lab, c in picks:
            px += ext_pill(px, yy + rh / 2, lab, c, 13.5) + 8
        text(x + 720, yy + rh / 2 + 5, note, 13.5, 600, MUTED)


def licence_panel(x, y, w, h):
    card(x, y, w, h, LOSSLESS)
    text(x + 28, y + 40, "Licenças: quem cobra pela embalagem", 20, 800, INK)
    para(x + 28, y + 68, "Alguns codecs têm patentes e quem fabrica aparelhos ou programas paga por cada cópia. Outros são livres de royalties.", w - 56, 14, 400, INK, 1.4)

    def pills(px0, py, items, c):
        px, row = px0, 0
        for it in items:
            wpx = tw(it, 13.5, 800) + 16
            if px + wpx > x + w - 28:
                px, row = px0, row + 1
            ext_pill(px, py + row * 34, it, c, 13.5)
            px += wpx + 8
        return py + row * 34
    text(x + 28, y + 142, "LIVRES DE ROYALTIES", 13, 800, shade(LOSSLESS, .1), extra='letter-spacing="1.5"')
    end_y = pills(x + 28, y + 170, FREE, LOSSLESS)
    yy = end_y + 54
    text(x + 28, yy, "COM PATENTES PAGAS", 13, 800, shade(AMBER, .2), extra='letter-spacing="1.5"')
    pills(x + 28, yy + 28, PAID, AMBER)
    bullets(x + 28, yy + 76, [
        "O MP3 ficou livre em 2017, quando as patentes expiraram.",
        "Quem vê não paga diretamente, mas as licenças decidem o que os browsers suportam.",
        "Por isso a web aposta em AV1, VP9 e Opus, e as câmaras e TV em H.264 e HEVC.",
    ], w - 56, 13.5, INK, LOSSLESS)
    rect(x + 28, y + h - 116, w - 56, 92, tint(C9, .92), None, 0, 12)
    text(x + 48, y + h - 84, "Na dúvida, o mais compatível", 16, 800, C9)
    para(x + 48, y + h - 58, "JPEG para fotos, MP3 ou AAC para som e MP4 com H.264 para vídeo: abrem em praticamente tudo.", w - 96, 14, 400, INK, 1.38)


def tools_panel(x, y, w, h):
    card(x, y, w, h, ORANGE)
    text(x + 28, y + 40, "Para espreitar dentro do contentor", 19, 800, ORANGE)
    tools = [("MediaInfo", "mostra codecs, débitos e pistas de qualquer ficheiro"),
             ("ffprobe", "o mesmo na linha de comandos (vem com o FFmpeg)"),
             ("VLC", "toca quase tudo; Ferramentas › Informação do codec"),
             ("file", "lê o número mágico e diz o que o ficheiro é")]
    for k, (n, d) in enumerate(tools):
        yy = y + 80 + k * 50
        ext_pill(x + 28, yy, n, ORANGE, 13.5)
        para(x + 150, yy + 5, d, w - 178, 13.5, 400, INK, 1.3)


def sources_panel(x, y, w, h):
    card(x, y, w, h, SLATE)
    text(x + 28, y + 40, "Fontes", 19, 800, INK)
    half = (len(SOURCES) + 1) // 2
    for k, (s, d) in enumerate(SOURCES):
        cx = x + 28 + (k // half) * (w - 56) / 2
        yy = y + 74 + (k % half) * 34
        text(cx, yy, s, 13.5, 800, INK, raw=True)
        text(cx + 150, yy, d, 13, 400, MUTED)


def build(path):
    begin()
    header(9, "Qual escolher", "Uma cábula por uso, as licenças e onde confirmar", C9)
    cheat_panel(40, 160, 1180, 560)
    licence_panel(1240, 160, 640, 560)
    sources_panel(40, 740, 1180, 280)
    tools_panel(1240, 740, 640, 280)
    footer(9, "Recomendações gerais para 2026; o melhor formato depende sempre de quem vai abrir o ficheiro.")
    end(path)
