from nucleo import *
from ilustracoes import *
from ..local import *

DEEP = "#0f766e"
PARTS = [(1, "Pontos de partida e de chegada", "Dispositivos finais: servidores, PCs, telemóveis, IoT", BLUE),
         (2, "As estações técnicas", "Hub, switch, router, modem / ONT, Wi-Fi, mesh e firewall", ROUTER),
         (3, "Os carris", "Cabo de rede, fibra, coaxial, Wi-Fi, rede móvel e backbone", ORANGE),
         (4, "O mapa das linhas", "Escalas PAN, LAN, MAN, WAN e topologias", WAN),
         (5, "Da rede local à Internet", "Switch, VLAN, subnet, routers, bridge e NAT", LAN),
         (6, "O modelo OSI", "As 7 camadas, com protocolos e equipamentos", "#4f46e5"),
         (7, "O modelo TCP/IP", "4 camadas, encapsulamento e viagem por troços", DEEP),
         (8, "A viagem de um clique", "DHCP, DNS, ARP, TCP, TLS e HTTP, passo a passo", PINK)]
KEY = [("Comboio", "uma comunicação (fluxo de dados)"), ("Carruagem", "um pacote de dados"),
       ("Etiqueta", "o endereço IP de destino"), ("Guia de marcha", "o endereço MAC do troço"),
       ("Estação", "um dispositivo"), ("Plataforma", "uma porta (serviço)"),
       ("Carris", "o meio de transmissão"), ("Mapa de linhas", "a topologia da rede")]


def build(path):
    begin()
    # faixas decorativas
    a(f'<circle cx="1780" cy="120" r="260" fill="{BLUE}" fill-opacity="0.05"/>')
    a(f'<circle cx="1600" cy="-40" r="200" fill="{WAN}" fill-opacity="0.05"/>')
    text(64, 96, "GUIA ILUSTRADO DE REDES DE COMPUTADORES", 16, 800, ROUTER, extra='letter-spacing="3"')
    text(60, 190, "Redes sobre carris", 88, 800, INK)
    text(64, 240, "Como funcionam as redes, explicado com comboios, estações e linhas", 27, 500, MUTED)
    # cena do comboio
    ty = 476
    a(f'<rect x="0" y="{ty+6}" width="{W}" height="18" fill="{SWITCH}" fill-opacity="0.06"/>')
    track([(30, ty), (1890, ty)], SWITCH, 1.1)
    station(170, ty - 22, None, ORANGE, kind="plain", w=150, h=96)
    server(170, ty - 46, ORANGE, 1.4)
    text(170, ty - 160, "Estação de destino", 17, 800, ORANGE, "middle")
    text(170, ty - 142, "servidor", 13, 500, MUTED, "middle")
    hero_train(400, ty, 3, s=1.55, wagon_w=160, gap=16)
    station(1770, ty - 22, None, BLUE, kind="plain", w=150, h=96)
    pc(1770, ty - 56, BLUE, 1.6)
    text(1770, ty - 160, "Estação de origem", 17, 800, BLUE, "middle")
    text(1770, ty - 142, "o teu computador", 13, 500, MUTED, "middle")
    # índice
    text(64, 556, "NESTE GUIA", 15, 800, MUTED, extra='letter-spacing="2"')
    cw, g = 217.75, 14
    for i, (n, t, d, c) in enumerate(PARTS):
        x, y = 40 + i * (cw + g), 574
        card(x, y, cw, 262, c, band=8)
        badge(x + 40, y + 52, n, c, 24, 24)
        yy = para(x + 22, y + 108, t, cw - 40, 18, 800, INK, 1.25)
        para(x + 22, yy + 6, d, cw - 40, 14, 500, MUTED)
    # chave da analogia
    rect(40, 852, 1840, 180, "#fff", LINE, 2, 18)
    text(68, 892, "A analogia em oito peças", 20, 800, INK)
    for i, (k, v) in enumerate(KEY):
        x = 68 + (i % 4) * 455
        y = 940 + (i // 4) * 50
        c = [ROUTER, BLUE, TAG_S, LAN, ORANGE, "#4f46e5", SWITCH, WAN][i]
        wk = tw(k, 15, 800) + 26
        rect(x, y - 21, wk, 30, c, None, 0, 15)
        text(x + wk / 2, y - 1, k, 15, 800, "#fff", "middle")
        text(x + wk + 10, y - 1, "= " + T(v), 15.5, 500, INK, raw=True)
    end(path)
