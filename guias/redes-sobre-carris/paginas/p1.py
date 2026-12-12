from nucleo import *
from ilustracoes import *
from ..local import *

TEAL = "#0d9488"


def device_card(x, y, w, h, name, color, icon, analogy, chips, items):
    card(x, y, w, h)
    a(f'<circle cx="{x+62}" cy="{y+68}" r="44" fill="{color}" fill-opacity="0.12" stroke="{color}" stroke-width="2"/>')
    icon(x + 62, y + 84 if icon not in (server,) else y + 86, color, 1.25)
    text(x + 122, y + 56, name, 22, 800, INK)
    para(x + 122, y + 82, analogy, w - 140, 15, 700, color)
    cx = x + 24
    for c in chips:
        cw = tw(c, 12.5, 700) + 20
        rect(cx, y + 124, cw, 24, color, None, 0, 12, op=0.12)
        text(cx + cw / 2, y + 140.5, c, 12.5, 700, color, "middle")
        cx += cw + 8
    bullets(x + 26, y + 184, items, w - 46, 16, INK, color, gap=10)


def build(path):
    begin()
    header(1, "Pontos de partida e de chegada", "Os dispositivos finais são as estações onde as viagens de dados começam ou terminam", BLUE)

    # ---------------- coluna esquerda: conceitos
    X, CW = 40, 560
    # A) cliente e servidor
    card(X, 165, CW, 272, BLUE)
    text(X + 28, 203, "Cliente e servidor", 22, 800, INK)
    track([(150, 262), (480, 262)], BLUE, 0.8)
    track([(150, 322), (480, 322)], WAN, 0.8)
    wagon(205, 262, BLUE, "Pedido", w=86, h=28, label_size=12)
    arrow(300, 240, 350, 240, BLUE, 2.5)
    wagon(370, 322, WAN, "Resposta", w=90, h=28, label_size=12)
    arrow(355, 300, 305, 300, WAN, 2.5)
    rect(70, 245, 80, 90, "#fff", BLUE, 2.5, 10)
    laptop(110, 300, BLUE, 1.3)
    text(110, 356, "Cliente", 15, 800, BLUE, "middle")
    rect(480, 245, 80, 90, "#fff", WAN, 2.5, 10)
    server(520, 322, WAN, 1.3)
    text(520, 356, "Servidor", 15, 800, WAN, "middle")
    y = para(X + 28, 390, "O cliente inicia a viagem (pede); o servidor espera chegadas numa plataforma (porta) e responde.", CW - 56, 14.5, 500, INK)
    para(X + 28, y + 2, "O mesmo dispositivo pode ser cliente e servidor.", CW - 56, 14.5, 700, MUTED)

    # B) MAC e IP
    card(X, 452, CW, 270, TAG_S)
    text(X + 28, 490, "Cada estação tem duas identificações", 22, 800, INK)
    rect(68, 512, 190, 78, SWITCH_L, SWITCH, 2, 10)
    text(163, 545, "MAC", 22, 800, SWITCH, "middle")
    text(163, 572, "3C:22:FB:1A:9E:04", 13, 700, SWITCH, "middle")
    text(280, 532, "Chapa de fábrica", 17, 800, SWITCH)
    para(280, 556, "Gravada na placa de rede. Usada no troço local: o switch guia-se por ela.", 300, 14, 500, INK)
    rect(68, 608, 190, 78, TAG, TAG_S, 2, 10)
    text(163, 641, "IP", 22, 800, "#78350f", "middle")
    text(163, 668, "192.168.1.23", 13, 700, "#78350f", "middle")
    text(280, 628, "Morada atual", 17, 800, "#92400e")
    para(280, 652, "Atribuída pela rede (DHCP). Muda quando a estação muda de rede.", 290, 14, 500, INK)
    text(X + 28, 710, "Também existe IPv6, com moradas maiores (ex.: 2001:db8::23).", 13, 500, MUTED)

    # C) portas
    card(X, 737, CW, 293, LAN)
    text(X + 28, 775, "Plataformas numeradas = portas", 22, 800, INK)
    ports = [("80", "HTTP", "páginas web"), ("443", "HTTPS", "páginas web seguras (cifradas)"),
             ("53", "DNS", "traduz nomes em moradas IP"), ("22", "SSH", "acesso remoto seguro")]
    for i, (p, proto, d) in enumerate(ports):
        yy = 808 + i * 46
        rect(68, yy, 64, 34, LAN, None, 0, 7)
        text(100, yy + 23, p, 17, 800, "#fff", "middle")
        rect(140, yy + 13, 46, 8, "#cbd5e1", None, 0, 2)
        text(198, yy + 23, proto, 16, 800, LAN)
        text(268, yy + 23, d, 14.5, 500, INK)
    para(X + 28, 1006, "IP = qual estação  ·  Porta = qual plataforma (serviço)", CW - 56, 14.5, 700, MUTED)

    # ---------------- grelha de dispositivos
    devs = [
        ("Servidor", WAN, server, "Grande estação terminal", ["Cabo", "Fibra", "IP fixo"],
         ["Sempre ligado, à espera de chegadas", "Guarda e serve sites, e-mail, vídeos e ficheiros"]),
        ("Computador", BLUE, pc, "Estação de bairro", ["Cabo", "Wi-Fi"],
         ["Normalmente é cliente: inicia as viagens", "Com cabo tem a ligação mais estável"]),
        ("Portátil", ROUTER, laptop, "Estação móvel", ["Wi-Fi", "Cabo (opcional)"],
         ["Muda de rede: casa, escola, café", "Recebe uma nova morada IP em cada rede"]),
        ("Telemóvel", PINK, phone, "Estação com duas linhas", ["Wi-Fi", "Rede móvel 4G / 5G"],
         ["Em casa usa Wi-Fi; na rua, a rede móvel", "Troca de linha automaticamente ao sair de casa"]),
        ("Tablet", AMBER, tablet, "Estação de passageiros", ["Wi-Fi", "4G / 5G (alguns)"],
         ["Sobretudo recebe: vídeo, apps, leitura", "Partilha a via Wi-Fi com os outros dispositivos"]),
        ("Smart TV", ORANGE, tv, "Terminal de grandes cargas", ["Cabo", "Wi-Fi"],
         ["Recebe muitos dados seguidos (streaming)", "Para vídeo 4K, o cabo de rede é mais fiável"]),
        ("Raspberry Pi", LAN, raspberry, "Pequena estação polivalente", ["Cabo", "Wi-Fi"],
         ["Pode ser cliente ou servidor", "Ex.: servidor doméstico, domótica, bloqueio de anúncios"]),
        ("Smart plug (IoT)", TEAL, smartplug, "Apeadeiro", ["Wi-Fi 2,4 GHz", "Zigbee / Matter"],
         ["Poucas carruagens: comandos curtos (ligar / desligar)", "Boa prática: separar a IoT numa rede ou VLAN própria"]),
        ("Impressora de rede", SWITCH, printer, "Estação de serviço", ["Cabo", "Wi-Fi"],
         ["Recebe trabalhos de vários computadores", "Um IP reservado ajuda a encontrá-la sempre"]),
    ]
    gx, gy, cw, ch, g = 620, 165, 408, 280, 18
    for i, d in enumerate(devs):
        c, r = i % 3, i // 3
        device_card(gx + c * (cw + g), gy + r * (ch + 13), cw, ch, *d)

    footer(1, "Dispositivo final = estação onde uma viagem de dados começa ou termina")
    end(path)
