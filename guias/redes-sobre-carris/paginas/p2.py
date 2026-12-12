from nucleo import *
from ilustracoes import *
from ..local import *

TEAL = "#0d9488"


def ok_mark(cx, cy, good=True, r=9):
    c = LAN if good else RED
    a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/>')
    if good:
        a(f'<path d="M{cx-4.5},{cy} L{cx-1},{cy+4} L{cx+5},{cy-4}" stroke="#fff" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    else:
        a(f'<path d="M{cx-4},{cy-4} L{cx+4},{cy+4} M{cx+4},{cy-4} L{cx-4},{cy+4}" stroke="#fff" stroke-width="2.4" stroke-linecap="round"/>')


def eq_card(x, y, w, h, name, layer, color, analogy, items, diagram):
    card(x, y, w, h, color, band=62)
    text(x + 24, y + 41, name, 23, 800, "#fff")
    lw = tw(layer, 12.5, 700) + 22
    rect(x + w - lw - 18, y + 18, lw, 26, "#fff", None, 0, 13)
    text(x + w - lw / 2 - 18, y + 35.5, layer, 12.5, 700, color, "middle")
    para(x + 24, y + 92, analogy, w - 48, 16, 800, color)
    diagram(x, y + 128, w, color)
    bullets(x + 26, y + 312, items, w - 46, 14.5, INK, color, gap=7)


def fan(x, dy, color, copies, table=False):
    cy = dy + 82
    track([(x + 20, cy), (x + 175, cy)], color, 0.7)
    outs = [cy - 52, cy, cy + 52]
    for ty in outs:
        track([(x + 255, cy), (x + 295, ty), (x + 378, ty)], color, 0.7)
    rect(x + 175, cy - 28, 80, 56, color, None, 0, 10)
    for i in range(4):
        a(f'<rect x="{x+187+i*15}" y="{cy+6}" width="11" height="9" rx="2" fill="#fff" fill-opacity="0.8"/>')
    text(x + 215, cy - 4, "HUB" if copies else "SWITCH", 12, 800, "#fff", "middle")
    wagon(x + 40, cy, BLUE, "Pacote", w=62, h=24, label_size=10)
    for i, ty in enumerate(outs):
        pc(x + 408, ty + 6, INK if i == 1 else GRAY, 0.9)
        if copies or i == 1:
            wagon(x + 302, ty, BLUE, "cópia" if copies and i != 1 else "Pacote", w=62, h=24, label_size=10, op=0.55 if copies and i != 1 else 1)
        ok_mark(x + 430, ty - 18, i == 1, 7) if (copies or i == 1) else None
    if table:
        rect(x + 20, dy - 2, 140, 46, "#fff", color, 1.5, 8)
        text(x + 90, dy + 15, "Tabela MAC", 11.5, 800, color, "middle")
        text(x + 90, dy + 33, "…9E:04 → porta 2", 11.5, 600, INK, "middle")


def d_hub(x, dy, w, c):
    fan(x, dy, c, True)


def d_switch(x, dy, w, c):
    fan(x, dy, c, False, True)


def d_router(x, dy, w, c):
    cy = dy + 105
    region(x + 18, dy + 52, 116, 112, LAN_L, LAN, r=12)
    text(x + 30, dy + 72, "LAN", 13, 800, LAN)
    pc(x + 55, dy + 118, LAN, 0.9); laptop(x + 100, dy + 146, LAN, 0.9)
    track([(x + 120, cy), (x + 330, cy)], c, 0.7)
    station(x + 222, cy + 28, None, c, w=72, h=48)
    cloud(x + 380, cy + 6, 1.15, WAN_L, WAN)
    text(x + 380, cy + 46, "Internet", 12.5, 800, WAN, "middle")
    rect(x + 142, dy - 6, 164, 62, c, None, 0, 8)
    text(x + 224, dy + 12, "Tabela de rotas", 11.5, 800, "#fff", "middle")
    text(x + 224, dy + 30, "192.168.1.0/24 → LAN", 11, 600, ROUTER_L, "middle")
    text(x + 224, dy + 46, "resto → operador", 11, 600, ROUTER_L, "middle")


def d_modem(x, dy, w, c):
    cy = dy + 78
    track([(x + 20, cy), (x + 185, cy)], ORANGE, 0.45)
    for k in range(5):
        a(f'<rect x="{x+30+k*32}" y="{cy-2.5}" width="16" height="5" rx="2.5" fill="#fde047"/>')
    track([(x + 265, cy), (x + 425, cy)], BLUE, 1.15)
    rect(x + 185, cy - 34, 80, 68, "#fff", c, 3, 10)
    text(x + 225, cy - 6, "ONT /", 13, 800, c, "middle")
    text(x + 225, cy + 12, "modem", 13, 800, c, "middle")
    text(x + 100, cy - 26, "fibra / coaxial", 13, 700, ORANGE, "middle")
    text(x + 100, cy + 34, "rede do operador", 12, 500, MUTED, "middle")
    text(x + 345, cy - 26, "Ethernet", 13, 700, BLUE, "middle")
    text(x + 345, cy + 34, "rede de casa", 12, 500, MUTED, "middle")
    pill(x + 225, cy + 66, "troca de bitola", c, size=12.5, cw=140)


def d_ap(x, dy, w, c):
    cy = dy + 100
    track([(x + 20, cy), (x + 150, cy)], SWITCH, 0.7)
    text(x + 70, cy - 16, "cabo", 12.5, 700, SWITCH, "middle")
    station(x + 175, cy + 30, None, c, kind="ap", w=72, h=56)
    devs = [(laptop, x + 330, dy + 48), (phone, x + 400, dy + 98), (tablet, x + 320, dy + 156)]
    for f, dx_, dy_ in devs:
        line(x + 215, cy - 8, dx_ - 22, dy_ - 14, c, 2, "4 5")
        f(dx_, dy_, c, 1.0)
    text(x + 300, dy + 104, "rádio", 12.5, 700, c, "middle")


def d_mesh(x, dy, w, c):
    nodes = [(x + 95, dy + 112, "principal"), (x + 238, dy + 50, "satélite"), (x + 372, dy + 118, "satélite")]
    for nx, ny, _ in nodes:
        a(f'<circle cx="{nx}" cy="{ny}" r="58" fill="{c}" fill-opacity="0.07"/>')
    for (x1, y1, _), (x2, y2, _) in [(nodes[0], nodes[1]), (nodes[1], nodes[2]), (nodes[0], nodes[2])]:
        line(x1, y1, x2, y2, c, 2.5, "6 5")
    for nx, ny, lab in nodes:
        a(f'<circle cx="{nx}" cy="{ny}" r="22" fill="#fff" stroke="{c}" stroke-width="3"/>')
        wifi(nx, ny + 8, c, 0.6)
        text(nx, ny + 38, lab, 12, 700, c, "middle")
    track([(x + 20, dy + 112), (x + 73, dy + 112)], SWITCH, 0.6)
    text(x + 238, dy + 128, "ligação entre nós (backhaul)", 11.5, 600, MUTED, "middle")
    phone(x + 330, dy + 50, INK, 0.9)
    a(f'<path d="M{x+318},{dy+60} Q{x+340},{dy+92} {x+350},{dy+92}" fill="none" stroke="{INK}" stroke-width="2" marker-end="url(#ah-{INK[1:]})"/>')


def d_firewall(x, dy, w, c):
    rect(x + 20, dy - 4, w - 40, 76, "#fff", c, 1.5, 10)
    rules = [(True, "Saída para a Internet (ex.: porta 443)"), (True, "Respostas a viagens iniciadas cá dentro"),
             (False, "Entradas não pedidas")]
    for i, (g, t) in enumerate(rules):
        ok_mark(x + 42, dy + 14 + i * 22, g, 8)
        text(x + 58, dy + 19 + i * 22, t, 12.5, 600, INK)
    ty = dy + 140
    track([(x + 20, ty), (x + 425, ty)], SWITCH, 0.7)
    bx = x + 222
    a(f'<rect x="{bx-4}" y="{ty-52}" width="8" height="52" fill="{SWITCH}"/>')
    a(f'<g transform="rotate(-8 {bx} {ty-42})"><rect x="{bx-84}" y="{ty-48}" width="84" height="11" rx="3" fill="#fff" stroke="{c}" stroke-width="2"/>')
    for i in range(4):
        a(f'<rect x="{bx-80+i*21}" y="{ty-47}" width="10" height="9" fill="{c}"/>')
    a('</g>')
    wagon(x + 70, ty, GRAY, "?", w=56, h=24, label_size=11)
    ok_mark(x + 98, ty - 44, False, 8)
    wagon(x + 300, ty, LAN, "OK", w=56, h=24, label_size=11)
    text(x + 40, ty + 20, "Internet", 11.5, 700, MUTED)
    text(x + 425, ty + 20, "LAN", 11.5, 700, MUTED, "end")


def d_home(x, dy, w, c):
    rect(x + 22, dy - 2, w - 44, 168, c, None, 0, 14, op=0.08)
    a(f'<rect x="{x+22}" y="{dy-2}" width="{w-44}" height="168" rx="14" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="7 5"/>')
    mods = [("Modem / ONT", ORANGE), ("Router + NAT", ROUTER), ("Firewall", RED),
            ("Switch (LAN)", SWITCH), ("Access point", PINK), ("Servidor DHCP", LAN)]
    for i, (m, col) in enumerate(mods):
        cx = x + 36 + (i % 3) * 126
        cy = dy + 12 + (i // 3) * 76
        rect(cx, cy, 116, 62, "#fff", col, 2.2, 10)
        a(f'<rect x="{cx}" y="{cy}" width="116" height="10" rx="4" fill="{col}"/>')
        text(cx + 58, cy + 42, m, 13, 800, col, "middle")


def build(path):
    begin()
    header(2, "As estações técnicas", "Os equipamentos que encaminham, ligam e protegem as viagens de dados", ROUTER)
    cards = [
        ("Hub", "Camada 1", MUTED, "Cruzamento que copia o comboio para todas as linhas",
         ["Repete o sinal para todas as portas, sem ler endereços", "Todos partilham a mesma via: colisões e lentidão", "Obsoleto: substituído pelo switch"], d_hub),
        ("Switch", "Camada 2", SWITCH, "Agulhas inteligentes que conhecem cada estação local",
         ["Aprende em que porta está cada MAC", "Envia só para a linha certa: várias viagens em simultâneo", "Os geríveis criam VLANs (linhas separadas)"], d_switch),
        ("Router", "Camada 3", ROUTER, "Estação de intercâmbio entre redes diferentes",
         ["Lê o IP de destino de cada carruagem", "Consulta a tabela de rotas e escolhe a estação seguinte", "Liga redes diferentes: casa ↔ Internet"], d_router),
        ("Modem / ONT", "Camadas 1–2", ORANGE, "Troca de bitola na fronteira com o operador",
         ["ONT: converte a luz da fibra em Ethernet", "Modem de cabo: coaxial → Ethernet (DSL: linha telefónica)", "Marca a fronteira com a rede do operador"], d_modem),
        ("Access point Wi-Fi", "Camada 2", PINK, "Ponte entre os carris e a via sem fios",
         ["Liga os dispositivos sem fios à rede com fios", "Bandas de 2,4, 5 e 6 GHz", "Via partilhada: no mesmo canal, transmite um de cada vez"], d_ap),
        ("Wi-Fi mesh", "Camada 2", WAN, "Estações-satélite que trabalham em equipa",
         ["Vários nós formam uma só rede Wi-Fi (o mesmo nome)", "Ligação entre nós por rádio ou, melhor ainda, por cabo", "O dispositivo passa para o nó mais próximo"], d_mesh),
        ("Firewall", "Camadas 3–7", RED, "Posto de controlo com regras de passagem",
         ["Permite ou bloqueia segundo regras: origem, destino, porta", "Stateful: deixa entrar as respostas ao que saiu", "Pode ser um equipamento ou software no router ou no PC"], d_firewall),
        ("Router doméstico", "Tudo-em-um", TEAL, "Várias estações num só edifício",
         ["A caixa do operador junta todas estas funções", "Por isso o “router” de casa também é switch e AP", "Em modo bridge, desliga-se a parte de router (Parte 5)"], d_home),
    ]
    cw, ch, g = 445, 425, 20
    for i, cd in enumerate(cards):
        c, r = i % 4, i // 4
        eq_card(40 + c * (cw + g), 162 + r * (ch + 15), cw, ch, *cd)
    footer(2, "As camadas indicadas referem-se ao modelo OSI (Parte 6)")
    end(path)
