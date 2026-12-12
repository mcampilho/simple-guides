from nucleo import *
from ilustracoes import *
from ..local import *

TEAL = "#0d9488"


def ring_pts(cx, cy, rx, ry, n=48):
    return [(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n)]


# ---------------- ilustrações de escala
def s_pan(x, y, c):
    cx, cy = x + 222, y + 70
    a(f'<circle cx="{cx}" cy="{cy}" r="52" fill="{c}" fill-opacity="0.08" stroke="{c}" stroke-width="2" stroke-dasharray="5 5"/>')
    phone(cx, cy + 16, c, 1.2)
    for (dx, dy) in [(-52, -10), (52, -10), (0, -54)]:
        a(f'<circle cx="{cx+dx}" cy="{cy+dy}" r="14" fill="#fff" stroke="{c}" stroke-width="2.5"/>')
    a(f'<circle cx="{cx-52}" cy="{cy-10}" r="5" fill="{c}"/><circle cx="{cx+52}" cy="{cy-10}" r="5" fill="{c}"/>')
    a(f'<rect x="{cx-6}" y="{cy-61}" width="12" height="14" rx="3" fill="{c}"/>')


def s_lan(x, y, c):
    cx = x + 222
    a(f'<path d="M{cx-90},{y+130} L{cx-90},{y+50} L{cx},{y+8} L{cx+90},{y+50} L{cx+90},{y+130} Z" fill="{c}" fill-opacity="0.08" stroke="{c}" stroke-width="2.5" stroke-linejoin="round"/>')
    track(ring_pts(cx, y + 90, 60, 28, 40), c, 0.55, True)
    pc(cx - 60, y + 80, c, 0.8); laptop(cx + 60, y + 84, c, 0.8); tv(cx, y + 74, c, 0.55); phone(cx, y + 128, c, 0.6)


def s_man(x, y, c):
    cx = x + 222
    for (bx, bw, bh) in [(-150, 40, 70), (-100, 34, 100), (-56, 44, 80), (0, 36, 120), (44, 46, 70), (98, 34, 95), (138, 30, 60)]:
        rect(cx + bx, y + 130 - bh, bw, bh, c, None, 0, 3, op=0.16)
    track(ring_pts(cx, y + 100, 150, 30, 48), c, 0.6, True)
    for k in range(6):
        px, py = ring_pts(cx, y + 100, 150, 30, 6)[k]
        node(px, py, c, 6)


def s_wan(x, y, c):
    cx, cy = x + 222, y + 72
    a(f'<circle cx="{cx}" cy="{cy}" r="62" fill="{c}" fill-opacity="0.1" stroke="{c}" stroke-width="2.5"/>')
    a(f'<ellipse cx="{cx}" cy="{cy}" rx="26" ry="62" fill="none" stroke="{c}" stroke-width="1.5"/>')
    a(f'<line x1="{cx-62}" y1="{cy}" x2="{cx+62}" y2="{cy}" stroke="{c}" stroke-width="1.5"/>')
    pts = [(-120, -30), (-40, -40), (30, 10), (110, -20), (-80, 40), (90, 45)]
    for i, j in [(0, 1), (1, 2), (2, 3), (0, 4), (4, 2), (2, 5), (3, 5), (1, 3)]:
        line(cx + pts[i][0], cy + pts[i][1], cx + pts[j][0], cy + pts[j][1], c, 3)
    for px, py in pts:
        node(cx + px, cy + py, c, 7)


# ---------------- diagramas de topologia
def t_bus(x, y, c):
    cy = y + 95
    track([(x + 30, cy), (x + 322, cy)], c, 0.7)
    for k, px in enumerate([70, 130, 190, 250, 300]):
        up = k % 2 == 0
        ey = cy - 52 if up else cy + 52
        line(x + px, cy, x + px, ey + (14 if up else -14), c, 3)
        pc(x + px, ey + (6 if up else 10), c, 0.85)
    for ex in (x + 30, x + 322):
        rect(ex - 5, cy - 10, 10, 20, c, None, 0, 2)


def t_ring(x, y, c):
    cx, cy = x + 176, y + 95
    track(ring_pts(cx, cy, 100, 70), c, 0.7, True)
    for k in range(6):
        ang = 2 * math.pi * k / 6 - math.pi / 2
        node(cx + 100 * math.cos(ang), cy + 70 * math.sin(ang), c, 11)


def t_star(x, y, c):
    cx, cy = x + 176, y + 95
    for k in range(6):
        ang = 2 * math.pi * k / 6 - math.pi / 2
        ex, ey = cx + 110 * math.cos(ang), cy + 74 * math.sin(ang)
        track([(cx, cy), (ex, ey)], c, 0.55)
        node(ex, ey, c, 11)
    rect(cx - 30, cy - 20, 60, 40, c, None, 0, 9)
    for i in range(4):
        a(f'<rect x="{cx-22+i*12}" y="{cy-4}" width="8" height="8" rx="1.5" fill="#fff"/>')


def t_tree(x, y, c):
    root = (x + 176, y + 22)
    mids = [(x + 96, y + 92), (x + 256, y + 92)]
    leaves = [(x + 46, y + 165), (x + 96, y + 165), (x + 146, y + 165), (x + 206, y + 165), (x + 256, y + 165), (x + 306, y + 165)]
    for m in mids:
        track([root, m], c, 0.55)
    for i, l in enumerate(leaves):
        track([mids[i // 3], l], c, 0.45)
    rect(root[0] - 26, root[1] - 16, 52, 32, c, None, 0, 8)
    for m in mids:
        rect(m[0] - 22, m[1] - 14, 44, 28, c, None, 0, 7, op=0.75)
    for l in leaves:
        node(l[0], l[1], c, 9)
    text(x + 210, y + 27, "núcleo", 12, 700, c)
    text(x + 176, y + 97, "distribuição", 12, 700, c, "middle")
    text(x + 176, y + 194, "acesso", 12, 700, c, "middle")


def t_mesh(x, y, c):
    pts = [(x + 70, y + 40), (x + 180, y + 22), (x + 290, y + 50), (x + 60, y + 150), (x + 176, y + 110), (x + 290, y + 160)]
    for i, j in [(0, 1), (1, 2), (0, 3), (0, 4), (1, 4), (2, 4), (2, 5), (3, 4), (4, 5), (3, 5), (1, 3)]:
        track([pts[i], pts[j]], c, 0.4)
    for px, py in pts:
        node(px, py, c, 11)


def pm(x, y, sym, t, w, color):
    a(f'<circle cx="{x+9}" cy="{y-5}" r="9" fill="{color}"/>')
    text(x + 9, y, sym, 14, 900, "#fff", "middle")
    return para(x + 26, y, t, w - 26, 14, 500, INK)


def build(path):
    begin()
    header(4, "O mapa das linhas", "Escalas (até onde chega a rede) e topologias (como se desenham as linhas)", WAN)
    text(40, 178, "ESCALAS — ATÉ ONDE CHEGA A REDE", 14, 800, MUTED, extra='letter-spacing="1.2"')
    scales = [
        ("PAN", "Rede pessoal", PINK, s_pan, "Linha de serviço à volta de uma pessoa",
         "Poucos metros", "Bluetooth: auriculares, relógio, telemóvel"),
        ("LAN", "Rede local", LAN, s_lan, "A rede ferroviária de um edifício",
         "Uma casa, escola ou escritório", "Wi-Fi e cabo em casa (WLAN = LAN sem fios)"),
        ("MAN", "Rede metropolitana", ROUTER, s_man, "O metropolitano de uma cidade",
         "Uma cidade (vários km)", "Edifícios de uma câmara ou universidade"),
        ("WAN", "Rede alargada", WAN, s_wan, "A rede nacional e internacional",
         "Países e continentes", "A Internet; empresas com várias sedes"),
    ]
    cw, g = 445, 20
    for i, (ab, nm, c, ill, an, reach, ex) in enumerate(scales):
        x, y = 40 + i * (cw + g), 192
        card(x, y, cw, 318, c)
        text(x + 28, y + 44, ab, 30, 800, c)
        text(x + 112, y + 44, nm, 19, 700, INK)
        ill(x, y + 56, c)
        para(x + 28, y + 222, an, cw - 56, 16, 800, c)
        text(x + 28, y + 266, "Alcance:", 14, 800, INK); text(x + 98, y + 266, reach, 14, 500, INK)
        text(x + 28, y + 290, "Exemplo:", 14, 800, INK); text(x + 98, y + 290, ex, 14, 500, INK)
    # seta de escala
    arrow(380, 172, 1878, 172, GRAY, 2, "2 6")
    text(1878, 160, "maior alcance", 12.5, 700, MUTED, "end")

    text(40, 548, "TOPOLOGIAS — COMO SE DESENHAM AS LINHAS", 14, 800, MUTED, extra='letter-spacing="1.2"')
    topos = [
        ("Barramento", SWITCH, t_bus, "Uma só linha com todas as estações ao longo dela",
         "Simples e barata", "Um corte para tudo; todos partilham a linha", "Ethernet antiga em coaxial (hoje rara)"),
        ("Anel", ORANGE, t_ring, "Linha circular: os comboios dão a volta",
         "Com anel duplo, aguenta um corte", "Num anel simples, um corte afeta todos", "Redes de fibra metropolitanas"),
        ("Estrela", BLUE, t_star, "Todas as linhas partem de uma estação central",
         "Uma avaria numa linha só afeta essa estação", "Se o centro falha, tudo para", "Quase todas as LAN atuais (switch)"),
        ("Árvore", LAN, t_tree, "Estrelas ligadas em níveis: núcleo, distribuição e acesso",
         "Cresce com facilidade e organiza redes grandes", "Uma falha num nível alto corta um ramo inteiro", "Empresas, escolas, campus"),
        ("Malha", WAN, t_mesh, "Muitas ligações: há sempre outro caminho",
         "Muito resistente a falhas", "Mais cara e mais complexa", "Backbone da Internet; Wi-Fi mesh"),
    ]
    cw, g = 352, 20
    for i, (nm, c, dg, an, plus, minus, use) in enumerate(topos):
        x, y = 40 + i * (cw + g), 562
        card(x, y, cw, 468, c, band=54)
        text(x + 22, y + 37, nm, 22, 800, "#fff")
        dg(x, y + 62, c)
        yy = para(x + 22, y + 284, an, cw - 44, 15, 800, c) + 8
        yy = pm(x + 22, yy, "+", plus, cw - 44, LAN) + 6
        yy = pm(x + 22, yy, "−", minus, cw - 44, RED) + 10
        text(x + 22, yy, "Onde se usa", 13, 800, MUTED)
        para(x + 22, yy + 20, use, cw - 44, 14, 600, INK)
    footer(4, "Na prática, as redes reais misturam topologias (redes híbridas)")
    end(path)
