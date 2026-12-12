from nucleo import *
from ilustracoes import *
from ..local import *

BROWN = "#92400e"


def ic_twisted(cx, cy, c):
    a(f'<circle cx="{cx}" cy="{cy}" r="38" fill="#fff" stroke="{c}" stroke-width="4"/>')
    cols = ["#f97316", "#22c55e", "#3b82f6", "#92400e"]
    for i, col in enumerate(cols):
        ang = math.pi / 4 + i * math.pi / 2
        px, py = cx + 17 * math.cos(ang), cy + 17 * math.sin(ang)
        a(f'<circle cx="{px-5:.1f}" cy="{py:.1f}" r="6.5" fill="{col}"/><circle cx="{px+5:.1f}" cy="{py:.1f}" r="6.5" fill="#fff" stroke="{col}" stroke-width="2.5"/>')


def ic_fiber(cx, cy, c):
    a(f'<circle cx="{cx}" cy="{cy}" r="38" fill="#1f2937"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="28" fill="#fde68a"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="18" fill="#e0f2fe" stroke="#7dd3fc" stroke-width="2"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#fde047" stroke="#facc15" stroke-width="5" stroke-opacity="0.5"/>')


def ic_coax(cx, cy, c):
    a(f'<circle cx="{cx}" cy="{cy}" r="38" fill="#1f2937"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="30" fill="#cbd5e1" stroke="#94a3b8" stroke-width="5" stroke-dasharray="3 3"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="22" fill="#fff"/>')
    a(f'<circle cx="{cx}" cy="{cy}" r="7" fill="#d97706"/>')


def ic_wifi(cx, cy, c):
    a(f'<circle cx="{cx}" cy="{cy}" r="38" fill="{c}" fill-opacity="0.12" stroke="{c}" stroke-width="2"/>')
    wifi(cx, cy + 14, c, 1.15)


def ic_tower(cx, cy, c):
    a(f'<circle cx="{cx}" cy="{cy}" r="38" fill="{c}" fill-opacity="0.12" stroke="{c}" stroke-width="2"/>')
    a(f'<path d="M{cx-14},{cy+26} L{cx},{cy-18} L{cx+14},{cy+26} M{cx-9},{cy+10} L{cx+9},{cy+10} M{cx-5},{cy-2} L{cx+5},{cy-2}" stroke="{c}" stroke-width="3" fill="none" stroke-linejoin="round"/>')
    a(f'<circle cx="{cx}" cy="{cy-20}" r="4" fill="{c}"/>')
    for r in (10, 17):
        a(f'<path d="M{cx-r},{cy-20-r*0.6} A{r},{r} 0 0 0 {cx-r},{cy-20+r*0.6}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" transform="translate({r*0.45},0)"/>')
        a(f'<path d="M{cx+r},{cy-20-r*0.6} A{r},{r} 0 0 1 {cx+r},{cy-20+r*0.6}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" transform="translate({-r*0.45},0)"/>')


def ic_globe(cx, cy, c):
    a(f'<circle cx="{cx}" cy="{cy}" r="38" fill="{c}" fill-opacity="0.12" stroke="{c}" stroke-width="3"/>')
    a(f'<ellipse cx="{cx}" cy="{cy}" rx="16" ry="38" fill="none" stroke="{c}" stroke-width="2"/>')
    a(f'<line x1="{cx-38}" y1="{cy}" x2="{cx+38}" y2="{cy}" stroke="{c}" stroke-width="2"/>')
    a(f'<path d="M{cx-34},{cy-16} Q{cx},{cy-8} {cx+34},{cy-16} M{cx-34},{cy+16} Q{cx},{cy+24} {cx+34},{cy+16}" fill="none" stroke="{c}" stroke-width="2"/>')
    for (px, py) in [(-20, -22), (14, 8), (24, -20)]:
        node(cx + px, cy + py, c, 4)


def bullet_train(x, ty, c, s=1.0):
    a(f'<g transform="translate({x},{ty}) scale({s})">')
    a(f'<path d="M0,-10 L0,-38 L120,-38 Q160,-36 172,-10 Z" fill="{c}" stroke="#0f172a" stroke-opacity="0.3"/>')
    a('<path d="M128,-34 Q150,-32 160,-20 L128,-20 Z" fill="#e0f2fe"/>')
    a('<rect x="8" y="-32" width="110" height="10" rx="3" fill="#e0f2fe"/>')
    a('<rect x="0" y="-18" width="166" height="4" fill="#fff" fill-opacity="0.6"/>')
    for cx in (18, 36, 130, 148):
        a(f'<circle cx="{cx}" cy="-6" r="5" fill="#1f2937"/>')
    a('</g>')
    for k in range(3):
        line(x - 10 - k * 4, ty - 32 + k * 8, x - 50 - k * 8, ty - 32 + k * 8, c, 2.5)


def an_cable(x, y, c):
    track([(x, y + 70), (x + 330, y + 70)], c, 0.8)
    wagon(x + 60, y + 70, c, "Pacote", 70, 26, label_size=11)
    wagon(x + 150, y + 70, c, "Pacote", 70, 26, label_size=11)
    text(x + 300, y + 46, "≤ 100 m", 13, 800, c, "end")


def an_fiber(x, y, c):
    track([(x, y + 70), (x + 330, y + 70)], c, 0.8)
    bullet_train(x + 110, y + 70, c, 0.95)
    for k in range(4):
        a(f'<rect x="{x+10+k*80}" y="{y+76}" width="34" height="4" rx="2" fill="#fde047"/>')


def an_coax(x, y, c):
    track([(x, y + 70), (x + 330, y + 70)], BROWN, 0.8)
    for i, hx in enumerate((x + 40, x + 150, x + 260)):
        house(hx, y + 40, BROWN)
        line(hx, y + 42, hx, y + 60, BROWN, 2, "3 3")
    wagon(x + 70, y + 70, c, "", 50, 22)
    wagon(x + 190, y + 70, c, "", 50, 22)


def an_wifi(x, y, c):
    a(f'<path d="M{x+10},{y+70} Q{x+165},{y+10} {x+320},{y+70}" fill="none" stroke="{c}" stroke-width="3" stroke-dasharray="7 6"/>')
    wagon(x + 140, y + 38, c, "a falar", 70, 24, label_size=11)
    for i in range(2):
        wagon(x + 10 + i * 76, y + 86, GRAY, "à espera", 70, 24, label_size=10)
    rect(x + 300, y + 34, 10, 36, SWITCH, None, 0, 3)
    a(f'<circle cx="{x+305}" cy="{y+28}" r="7" fill="{LAN}"/>')


def an_mobile(x, y, c):
    a(f'<path d="M{x+10},{y+70} Q{x+90},{y+20} {x+165},{y+50}" fill="none" stroke="{c}" stroke-width="3" stroke-dasharray="7 6"/>')
    phone(x + 12, y + 80, c, 0.9)
    a(f'<path d="M{x+170},{y+70} L{x+180},{y+22} L{x+190},{y+70} M{x+174},{y+52} L{x+186},{y+52}" stroke="{c}" stroke-width="3" fill="none"/>')
    track([(x + 196, y + 70), (x + 330, y + 70)], ORANGE, 0.55)
    text(x + 90, y + 92, "rádio", 12.5, 700, c, "middle")
    text(x + 262, y + 92, "fibra", 12.5, 700, ORANGE, "middle")


def an_backbone(x, y, c):
    for k in range(4):
        track([(x, y + 22 + k * 20), (x + 330, y + 22 + k * 20)], c, 0.45)
    bullet_train(x + 40, y + 42, c, 0.6)
    bullet_train(x + 190, y + 82, c, 0.6)


COLS = [(40, "Meio"), (420, "Analogia ferroviária"), (790, "Como transmite"), (1110, "Velocidade típica"),
        (1340, "Alcance"), (1560, "Uso típico")]


def build(path):
    begin()
    header(3, "Os carris", "Cabos, ondas de rádio e grandes linhas: os meios por onde viajam os dados", ORANGE)
    rect(1290, 38, 590, 92, ORANGE_L, ORANGE, 2, 16)
    text(1314, 72, "Regra de ouro", 15, 800, ORANGE)
    para(1314, 98, "Um comboio só anda à velocidade do troço mais lento do percurso.", 550, 18, 700, INK)
    for x, t in COLS:
        text(x + (24 if x == 40 else 0), 188, T(t).upper(), 13, 800, MUTED, extra='letter-spacing="1"', raw=True)
    rows = [
        ("Cabo de rede", "Par entrançado · Cat5e/6/6a · RJ45", BLUE, ic_twisted, an_cable, "Linha regional: fiável e constante",
         "Impulsos elétricos em 4 pares de fios de cobre entrançados (o entrançado reduz interferências).",
         ["Cat5e: 1 Gbit/s", "Cat6a: 10 Gbit/s"], ["Até 100 m por troço"],
         "Casas e escritórios: PCs, TVs, consolas, access points. Pode levar energia (PoE)."),
        ("Fibra óptica", "Monomodo · multimodo", ORANGE, ic_fiber, an_fiber, "Alta velocidade movida a luz",
         "Impulsos de luz num fio de vidro muito fino. Imune a interferências elétricas.",
         ["1 Gbit/s a centenas", "de Gbit/s por fibra"], ["Multimodo: centenas de m", "Monomodo: dezenas de km"],
         "Ligação do operador até casa (FTTH), centros de dados e backbones."),
        ("Cabo coaxial", "Condutor central + malha", BROWN, ic_coax, an_coax, "Linha antiga reconvertida, partilhada pelo bairro",
         "Sinais elétricos de alta frequência num condutor central protegido por uma malha metálica.",
         ["Centenas de Mbit/s", "a ~1 Gbit/s (DOCSIS)"], ["Centenas de metros;", "mais com amplificadores"],
         "TV e Internet por cabo. A capacidade do troço é partilhada entre vizinhos."),
        ("Wi-Fi", "Rádio · 2,4 / 5 / 6 GHz", PINK, ic_wifi, an_wifi, "Via única partilhada: um de cada vez",
         "Ondas de rádio pelo ar. Paredes, distância e outros aparelhos enfraquecem o sinal.",
         ["Dezenas a centenas de", "Mbit/s; Wi-Fi 6/7 pode", "passar 1 Gbit/s"], ["Dezenas de metros", "dentro de casa"],
         "Portáteis, telemóveis, tablets e IoT. Todos os aparelhos no mesmo canal partilham-no."),
        ("Rede móvel", "4G · 5G", WAN, ic_tower, an_mobile, "Ramal rádio até à antena; depois, fibra",
         "Rádio entre o aparelho e a antena; a antena liga-se à rede do operador por fibra.",
         ["4G: dezenas de Mbit/s", "5G: centenas de Mbit/s", "ou mais"], ["Centenas de metros a", "vários km da antena"],
         "Telemóveis, tablets e routers 4G/5G em locais sem fibra."),
        ("Backbone", "A espinha dorsal da Internet", ROUTER, ic_globe, an_backbone, "Linhas principais com muitas vias",
         "Muitas fibras de grande capacidade; cada fibra leva vários feixes de luz (cores) em paralelo.",
         ["Terabits por segundo", "no total"], ["Milhares de km,", "incluindo cabos", "submarinos"],
         "Ligar cidades, operadores e continentes. Os operadores trocam tráfego em pontos de troca (IXP)."),
    ]
    y0, rh, gap = 204, 132, 6.5
    for i, (name, sub, c, ic, an, an_t, how, speed, reach, use) in enumerate(rows):
        y = y0 + i * (rh + gap)
        card(40, y, 1840, rh, c, r=14)
        ic(100, y + rh / 2, c)
        text(160, y + 56, name, 22, 800, c)
        para(160, y + 80, sub, 230, 13.5, 600, MUTED)
        an(420, y + 4, c)
        text(420, y + 122, an_t, 13.5, 700, c)
        para(790, y + 44, how, 290, 14.5, 500, INK)
        for k, s_ in enumerate(speed):
            text(1110, y + 44 + k * 20, s_, 15, 700 if k == 0 or len(speed) < 3 else 600, INK)
        for k, s_ in enumerate(reach):
            text(1340, y + 44 + k * 20, s_, 15, 600, INK)
        para(1560, y + 44, use, 300, 14.5, 500, INK)
    footer(3, "Mbit/s = milhões de bits por segundo  ·  Gbit/s = mil milhões  ·  Tbit/s = um bilião")
    end(path)
