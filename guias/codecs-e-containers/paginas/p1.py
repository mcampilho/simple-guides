"""Parte 1: embalar e despachar (codec vs container)."""
from nucleo import *
from ilustracoes import *
from ..local import *

STAGES = [
    ("Mercadoria", "Som, imagem e vídeo em bruto: amostras de som, píxeis e fotogramas. Ocupam imenso espaço.", SLATE),
    ("Embalar", "O codec decide como comprimir cada mercadoria: H.264, AAC, PNG... O resultado é um fluxo de bits.", BLUE),
    ("Carregar o contentor", "O container junta as pistas embaladas e um manifesto num só ficheiro: .mp4, .mkv, .m4a...", RED),
    ("Viajar", "O ficheiro viaja por download, disco, pen ou streaming. O conteúdo não muda pelo caminho.", STREAM),
    ("Desembalar", "O leitor abre o contentor, separa as pistas e cada descodificador reconstrói o seu conteúdo.", TEAL),
]


def raw_icons(cx, cy):
    # onda de som
    pts = " ".join(f"{cx-70+k*4},{cy-40+(18*__import__('math').sin(k*0.7)*(1 if k%3 else 0.6)):.1f}" for k in range(36))
    a(f'<polyline points="{pts}" fill="none" stroke="{AUDIO}" stroke-width="2.6" stroke-linejoin="round"/>')
    # grelha de píxeis
    cols = [GREEN, "#86efac", "#bbf7d0", BLUE, "#93c5fd", AMBER, "#fde68a", GREEN, "#bbf7d0"]
    for k in range(9):
        a(f'<rect x="{cx-70+(k%3)*16}" y="{cy-6+(k//3)*16}" width="15" height="15" fill="{cols[k]}"/>')
    # película
    a(f'<rect x="{cx}" y="{cy-6}" width="72" height="47" rx="4" fill="{VIDEO}"/>')
    for k in range(5):
        a(f'<rect x="{cx+5+k*14}" y="{cy-2}" width="7" height="5" fill="#fff"/>')
        a(f'<rect x="{cx+5+k*14}" y="{cy+32}" width="7" height="5" fill="#fff"/>')
    a(f'<rect x="{cx+8}" y="{cy+7}" width="25" height="20" fill="#bfdbfe"/><rect x="{cx+39}" y="{cy+7}" width="25" height="20" fill="#bfdbfe"/>')


def player(cx, cy):
    a(f'<rect x="{cx-52}" y="{cy-34}" width="104" height="66" rx="6" fill="#0f172a"/>')
    a(f'<rect x="{cx-46}" y="{cy-28}" width="92" height="54" rx="3" fill="#bfdbfe"/>')
    a(f'<path d="M{cx-8},{cy-12} L{cx+12},{cy-1} L{cx-8},{cy+10} Z" fill="{BLUE}"/>')
    a(f'<rect x="{cx-12}" y="{cy+32}" width="24" height="10" fill="#334155"/>')
    a(f'<path d="M{cx+64},{cy-10} l10,-8 l0,36 l-10,-8 l-8,0 l0,-20 Z" fill="{AUDIO}"/>')
    for r in (8, 14):
        a(f'<path d="M{cx+80},{cy-r+6} a{r},{r} 0 0 1 0,{2*r}" fill="none" stroke="{AUDIO}" stroke-width="2"/>')


def build(path):
    begin()
    header(1, "Embalar e despachar", "Um codec embala a mercadoria; um container é o contentor onde ela viaja", SLATE)
    # linha de montagem
    sw, g = 352, 20
    for i, (t, d, c) in enumerate(STAGES):
        x, y = 40 + i * (sw + g), 160
        card(x, y, sw, 360, c, band=8)
        badge(x + 36, y + 44, i + 1, c, 19, 20)
        text(x + 66, y + 52, t, 21, 800, c)
        cx, cy = x + sw / 2, y + 160
        if i == 0:
            raw_icons(cx, cy - 6)
        elif i == 1:
            machine(cx, cy + 46, 120, 96, BLUE)
            parcel(cx - 90, cy + 30, 26, 22)
            vacuum_bag(cx + 92, cy + 26, 34, 30, LOSSLESS)
        elif i == 2:
            shipping_container(cx - 110, cy - 30, 190, 72, RED, ".mp4")
            manifest(cx + 118, cy + 6, 1.0, BROWN)
        elif i == 3:
            road(x + 20, x + sw - 20, cy + 46)
            truck(x + 30, cy + 46, 0.9, STREAM, RED, ".mp4", 190)
        else:
            player(cx - 14, cy + 6)
        para(x + 26, y + 258, d, sw - 52, 15.5, 400, INK, 1.42)
    for i in range(4):
        x = 40 + (i + 1) * (sw + g)
        arrow(x - g - 6, 340, x + 6, 340, MUTED, 2.5)
    # dentro de um contentor
    section(40, 566, "O QUE VAI DENTRO DE UM CONTENTOR .MKV")
    cx0, cy0, cw0, ch0 = 40, 586, 1150, 436
    rect(cx0, cy0, cw0, ch0, "#fff", LINE, 2, 18)
    bx, by, bw, bh = 80, 640, 760, 340
    a(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="8" fill="{tint(RED, .93)}" stroke="{RED}" stroke-width="3"/>')
    a(f'<rect x="{bx}" y="{by}" width="{bw}" height="14" fill="{shade(RED, .25)}"/>')
    a(f'<rect x="{bx}" y="{by+bh-14}" width="{bw}" height="14" fill="{shade(RED, .25)}"/>')
    tracks = [("Pista de vídeo", "codec H.264 ou AV1", VIDEO),
              ("Pista de áudio 1 · português", "codec AAC ou Opus", AUDIO),
              ("Pista de áudio 2 · inglês", "codec AC-3", AUDIO),
              ("Legendas", "texto SRT", TXT),
              ("Capítulos e capa", "lista e imagem JPEG", IMAGE)]
    for i, (t, d, c) in enumerate(tracks):
        y = by + 30 + i * 58
        a(f'<rect x="{bx+24}" y="{y}" width="{bw-48}" height="48" rx="8" fill="#fff" stroke="{c}" stroke-width="2"/>')
        a(f'<rect x="{bx+24}" y="{y}" width="10" height="48" rx="4" fill="{c}"/>')
        text(bx + 50, y + 30, t, 16.5, 800, c)
        text(bx + bw - 44, y + 30, d, 15, 600, MUTED, "end")
    manifest(940, 720, 1.6, BROWN)
    text(940, 790, "Manifesto de carga", 17, 800, BROWN, "middle")
    para(870, 820, "Metadados: duração, idiomas, título, que codec vai em cada pista e onde começa cada parte.", 290, 15, 400, INK, 1.4)
    # caixas à direita
    rx, rw = 1214, 666
    card(rx, 586, rw, 206, BLUE)
    text(rx + 30, 626, "Codec = codificador + descodificador", 19, 800, BLUE)
    para(rx + 30, 656, "É a receita para embalar e para desembalar. O mesmo codec pode viajar em contentores diferentes: vídeo H.264 tanto vai num .mp4 como num .mkv.", rw - 60, 15.5, 400, INK, 1.42)
    card(rx, 812, rw, 210, RED)
    text(rx + 30, 852, "Abre mas não toca?", 19, 800, RED)
    para(rx + 30, 882, "O leitor sabe abrir o contentor, mas não tem o descodificador da mercadoria lá dentro. Por exemplo, um .mkv com vídeo HEVC numa televisão antiga. O problema é o codec, não a extensão.", rw - 60, 15.5, 400, INK, 1.42)
    footer(1, "A extensão do ficheiro indica o contentor; o codec só se vê lá dentro, no manifesto.")
    end(path)
