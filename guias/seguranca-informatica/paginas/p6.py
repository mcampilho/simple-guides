"""Parte 6: hashes, os selos de integridade."""
import hashlib
import zlib

from nucleo import *
from ilustracoes import *
from ..local import *
from nucleo.svg import real_width


def paper(cx, cy, w, h, color=SLATE, lines=4):
    x, y = cx - w / 2, cy - h / 2
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="5" fill="#fff" stroke="{tint(color, .3)}" stroke-width="2"/>')
    for i in range(lines):
        ww = w * (0.7 if i % 3 else 0.5)
        a(f'<rect x="{x+w*0.14:.1f}" y="{y+h*(0.16+0.8*i/max(lines, 1)):.1f}" width="{ww:.1f}" height="{max(h*0.035, 3):.1f}" rx="2" fill="#cbd5e1"/>')


def machine(cx, cy, s=1.0, color=HASH):
    """Máquina de selos: funil por cima, corpo com engrenagem, ranhura de saída."""
    w, h = 130 * s, 96 * s
    x, y = cx - w / 2, cy - h / 2
    a(f'<path d="M{cx-44*s:.1f},{y-34*s:.1f} L{cx+44*s:.1f},{y-34*s:.1f} L{cx+16*s:.1f},{y:.1f} L{cx-16*s:.1f},{y:.1f} Z" fill="{tint(color, .55)}"/>')
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{12*s:.1f}" fill="{color}"/>')
    gx, gy, r = cx - 18 * s, cy, 22 * s
    for k in range(8):
        t = math.radians(k * 45)
        a(f'<rect x="{gx-5*s:.1f}" y="{gy-r-6*s:.1f}" width="{10*s:.1f}" height="{12*s:.1f}" rx="2" fill="{tint(color, .7)}" transform="rotate({k*45} {gx:.1f} {gy:.1f})"/>')
    a(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="{r:.1f}" fill="{tint(color, .7)}"/>')
    a(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="{8*s:.1f}" fill="{color}"/>')
    a(f'<rect x="{x+w-8*s:.1f}" y="{cy+8*s:.1f}" width="{14*s:.1f}" height="{26*s:.1f}" rx="3" fill="{shade(color, .35)}"/>')
    for k in range(3):
        a(f'<circle cx="{cx+30*s:.1f}" cy="{cy-26*s+k*16*s:.1f}" r="{4*s:.1f}" fill="{"#fcd34d" if k == 0 else tint(color, .6)}"/>')


def tag_label(x, y, w, code, color=HASH):
    """Etiqueta de selo numerado (largura fixa)."""
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="38" rx="8" fill="#fff" stroke="{color}" stroke-width="2"/>')
    a(f'<circle cx="{x+16:.1f}" cy="{y+19:.1f}" r="5" fill="none" stroke="{color}" stroke-width="2"/>')
    mono(x + 30, y + 25, code, 14, shade(color, .15), weight=700)


def build(path):
    begin()
    header(6, "Hashes: os selos de integridade", "Um resumo curto que muda por completo se mudar uma vírgula no original", HASH)

    # cena: a máquina de selos numerados e três propriedades
    scene(40, 160, 1840, 335, ground=False)
    para(70, 198, "Imagine uma máquina que, para qualquer documento, imprime um selo com um número. O mesmo documento dá sempre o mesmo número; qualquer alteração dá outro.", 1760, 15.5, 600, INK, 1.4)
    # 1. tamanhos diferentes -> mesma largura
    section(70, 246, "1 · TAMANHO FIXO", shade(HASH, .2))
    paper(100, 370, 40, 50, lines=2)
    for k in range(3):
        paper(170 + k * 6, 360 + k * 6, 60, 80, lines=5)
    text(165, 442, "uma nota ou um livro", 13, 700, MUTED, "middle")
    line(230, 380, 290, 380, MUTED, 2, "6 6", arrow=True)
    machine(370, 392, 0.8)
    line(440, 406, 470, 406, MUTED, 2, arrow=True)
    tag_label(478, 352, 120, "3f9a…c2")
    tag_label(478, 400, 120, "b71e…04")
    text(538, 462, "selos do mesmo tamanho", 13, 700, MUTED, "middle")

    # 2. efeito avalanche
    x0 = 700
    section(x0, 246, "2 · UMA VÍRGULA MUDA TUDO", shade(HASH, .2))
    for i, (msg, c) in enumerate((("Pagar 100 € ao Bruno", SAFE), ("Pagar 900 € ao Bruno", ATTACK))):
        yy = 266 + i * 96
        rect(x0, yy, 250, 76, "#fff", tint(c, .3), 2, 10)
        clabel(x0 + 125, yy, 76, msg, 220, 16, shade(c, .2))
        line(x0 + 260, yy + 38, x0 + 300, yy + 38, MUTED, 2, arrow=True)
        machine(x0 + 360, yy + 44, 0.5)
        line(x0 + 405, yy + 48, x0 + 430, yy + 48, MUTED, 2, arrow=True)
        code = BLAKE3_DEMO[T(msg)]
        tag_label(x0 + 438, yy + 29, 170, code[:6] + "…" + code[-4:], c)
    para(x0, 470, "Muda um só algarismo e o selo não tem nada a ver com o anterior.", 620, 13.5, 700, MUTED, 1.3)

    # 3. só num sentido
    x1 = 1400
    section(x1, 246, "3 · SÓ NUM SENTIDO", shade(HASH, .2))
    tag_label(x1 + 10, 300, 150, "84c7…2e7d")
    line(x1 + 170, 319, x1 + 260, 319, ATTACK, 2.5, "7 6", arrow=True)
    paper(x1 + 310, 320, 64, 84, lines=5)
    a(f'<circle cx="{x1+310}" cy="320" r="40" fill="none" stroke="{ATTACK}" stroke-width="4"/>')
    a(f'<line x1="{x1+282}" y1="292" x2="{x1+338}" y2="348" stroke="{ATTACK}" stroke-width="4"/>')
    para(x1, 400, "Do selo não se consegue reconstruir o documento. Só dá para conferir: calcular de novo e comparar.", 430, 14.5, 600, INK, 1.4)

    # tabela: valores reais
    y = 512
    card(40, y, 1840, 284, HASH)
    text(68, y + 40, "No computador: a mesma mensagem, quatro funções de hash", 19, 800, HASH)
    m1, m2 = "Pagar 100 € ao Bruno", "Pagar 900 € ao Bruno"
    t1, t2 = T(m1), T(m2)
    cols = (300, 1080)
    text(68, y + 78, "FUNÇÃO", 12.5, 800, MUTED, extra='letter-spacing="1.5"')
    text(cols[0], y + 78, f"«{t1}»", 14, 800, shade(SAFE, .2), raw=True)
    text(cols[1], y + 78, f"«{t2}»", 14, 800, shade(ATTACK, .2), raw=True)

    def crc(s):
        return f"{zlib.crc32(s.encode()):08x}"

    rows = [("CRC32", crc), ("MD5", lambda s: hashlib.md5(s.encode()).hexdigest()),
            ("SHA-256", lambda s: hashlib.sha256(s.encode()).hexdigest()),
            ("BLAKE3", lambda s: BLAKE3_DEMO[s])]
    for i, (name, fn) in enumerate(rows):
        yy = y + 92 + i * 37
        if i % 2 == 0:
            rect(60, yy, 1800, 35, "#f5f6ff", None, 0, 8)
        text(78, yy + 23, name, 15, 800, INK, raw=True)
        mono(cols[0], yy + 23, fn(t1), 14.5, INK)
        mono(cols[1], yy + 23, fn(t2), 14.5, INK)
    text(68, y + 264, "Valores verdadeiros, calculados para este guia. Experimente: um carácter diferente muda o resultado inteiro.", 13.5, 600, MUTED)

    # comparação
    y = 814
    card(40, y, 1180, 206, HASH)
    text(68, y + 38, "Selos de vários tipos", 19, 800, HASH)
    kinds = [("CRC", "contar os volumes da encomenda", "Apanha erros acidentais (um cabo com ruído, um disco riscado). Não protege contra quem altera de propósito.", AMBER),
             ("MD5 · SHA-1", "selos antigos, já falsificáveis", "Já se fabricaram dois documentos diferentes com o mesmo selo (SHA-1 em 2017). Não usar para segurança.", ATTACK),
             ("SHA-256 · SHA-3", "selo inviolável", "O padrão atual: em sites, assinaturas, atualizações de software.", SAFE),
             ("BLAKE3", "igualmente seguro, mais rápido", "Mais recente (2020); usa vários núcleos do processador ao mesmo tempo.", SAFE)]
    for i, (name, an, body, c) in enumerate(kinds):
        col, row = i % 2, i // 2
        xx, yy = 68 + col * 580, y + 60 + row * 72
        a(f'<rect x="{xx}" y="{yy}" width="6" height="62" rx="3" fill="{c}"/>')
        text(xx + 18, yy + 18, name, 15.5, 800, shade(c, .15))
        text(xx + 18 + real_width(name, 15.5, 800) + 10, yy + 18, "· " + T(an), 13.5, 700, MUTED, raw=True)
        para(xx + 18, yy + 38, body, 530, 13, 400, INK, 1.3)

    info(1240, y, 640, 206, HASH, "Onde se usa",
         "Conferir um ficheiro descarregado (o site publica o SHA-256); detetar alterações em cópias de segurança e no Git; guardar palavras-passe (parte 7); e em cada assinatura digital (parte 4).", 14.5)
    paper(1300, y + 166, 36, 46, lines=3)
    line(1330, y + 166, 1370, y + 166, MUTED, 2, arrow=True)
    tag_label(1378, y + 147, 140, "SHA-256 ✓", SAFE)

    footer(6, "Um hash não é cifra: não tem chave e não esconde nada. Só serve para provar que nada mudou.")
    end(path)
