from nucleo import *
from ilustracoes import *
from ..local import *

LAYER_COLORS = {7: "#db2777", 6: "#9333ea", 5: "#4f46e5", 4: "#2563eb", 3: "#0e7490", 2: "#16a34a", 1: "#ca8a04"}

LAYERS = [
    (7, "Aplicação", "Application", "O serviço pedido",
     "O que se quer enviar ou receber: uma página web, um e-mail, uma mensagem.",
     ["Dados"], "HTTP / HTTPS, DNS, SMTP, IMAP, FTP, SSH", "Servidores, proxies, firewalls de aplicação"),
    (6, "Apresentação", "Presentation", "Embalar e selar a carga",
     "Pôr os dados num formato comum, comprimi-los e cifrá-los.",
     ["Dados"], "TLS (cifra)*, UTF-8, JPEG, MP4", "Software dos dispositivos"),
    (5, "Sessão", "Session", "Reservar e manter a viagem",
     "Abrir, manter e terminar a conversa entre as duas estações.",
     ["Dados"], "Gestão de sessões, RPC, NetBIOS", "Software dos dispositivos"),
    (4, "Transporte", "Transport", "Serviço de encomendas",
     "TCP: registado, numerado, com aviso de receção. UDP: expresso, sem garantias. A porta indica a plataforma.",
     ["Segmento (TCP)", "Datagrama (UDP)"], "TCP, UDP (o QUIC funciona sobre UDP)", "Firewalls (regras por porta), balanceadores de carga"),
    (3, "Rede", "Network", "Etiqueta com o IP de destino final",
     "Os routers leem-na e escolhem a rota entre redes. Mantém-se de ponta a ponta.",
     ["Pacote"], "IPv4, IPv6, ICMP (ping)", "Routers, switches de camada 3"),
    (2, "Ligação de dados", "Data link", "Guia de marcha para o troço seguinte",
     "Leva os MAC da estação atual e da vizinha. É trocada em cada troço; o switch guia-se por ela.",
     ["Trama"], "Ethernet, Wi-Fi (802.11), VLAN (802.1Q), ARP", "Switches, access points, bridges, placas de rede"),
    (1, "Física", "Physical", "Os carris e os sinais",
     "Bits transformados em eletricidade, luz ou ondas de rádio; cabos, fichas e frequências.",
     ["Bits"], "Cabo de rede, fibra, coaxial, rádio; ficha RJ45", "Hubs, repetidores, cabos, modems / ONT"),
]

COLX = {"layer": 120, "an": 440, "unit": 1010, "proto": 1190, "eq": 1560}


def build(path):
    begin()
    header(6, "O modelo OSI", "Sete camadas para organizar uma viagem de dados, da carga aos carris", "#4f46e5")
    heads = [("layer", "Camada"), ("an", "Na analogia ferroviária"), ("unit", "Unidade"),
             ("proto", "Protocolos e exemplos"), ("eq", "Equipamentos típicos")]
    for k, t in heads:
        text(COLX[k] + (0 if k != "layer" else 4), 182, T(t).upper(), 13, 800, MUTED, extra='letter-spacing="1"', raw=True)
    y0, rh, gap = 196, 98, 6
    for i, (n, nm, en, lead, desc, unit, proto, eq) in enumerate(LAYERS):
        c = LAYER_COLORS[n]
        y = y0 + i * (rh + gap)
        rect(110, y, 1770, rh, "#fff", LINE, 2, 14)
        a(f'<path d="M124,{y} L420,{y} L420,{y+rh} L124,{y+rh} Q110,{y+rh} 110,{y+rh-14} L110,{y+14} Q110,{y} 124,{y} Z" fill="{c}"/>')
        text(140, y + 66, str(n), 46, 800, "#fff")
        text(196, y + 50, nm, 22, 800, "#fff")
        text(196, y + 72, en, 14, 500, "#fff", extra='fill-opacity="0.8"')
        text(COLX["an"], y + 36, lead, 17, 800, c)
        para(COLX["an"], y + 60, desc, 540, 14.5, 500, INK)
        for k, u in enumerate(unit):
            text(COLX["unit"], y + 44 + k * 22 + (11 if len(unit) == 1 else 0), u, 15.5, 700, INK)
        para(COLX["proto"], y + 44, proto, 340, 15, 600, INK)
        para(COLX["eq"], y + 44, eq, 300, 14.5, 500, INK)
        if i < 6:
            line(COLX["unit"] - 18, y + 18, COLX["unit"] - 18, y + rh - 18, LINE, 2)
    # setas laterais envio / receção
    yt, yb = y0 + 10, y0 + 7 * (rh + gap) - gap - 10
    arrow(48, yt, 48, yb, "#4f46e5", 4)
    arrow(90, yb, 90, yt, LAN, 4)
    cy = (yt + yb) / 2
    a(f'<g transform="rotate(-90 32 {cy})"><text x="32" y="{cy}" font-family="{FONT}" font-size="13" font-weight="800" fill="#4f46e5" text-anchor="middle" letter-spacing="1">{esc(T("ENVIO: OS DADOS DESCEM E SÃO EMBALADOS"))}</text></g>')
    a(f'<g transform="rotate(-90 74 {cy})"><text x="74" y="{cy}" font-family="{FONT}" font-size="13" font-weight="800" fill="{LAN}" text-anchor="middle" letter-spacing="1">{esc(T("RECEÇÃO: SOBEM E SÃO DESEMBALADOS"))}</text></g>')
    # onde se usa
    yb2 = y0 + 7 * (rh + gap) + 6
    rect(40, yb2, 1840, 1032 - yb2, "#eef2ff", "#4f46e5", 2, 16)
    text(66, yb2 + 36, "Onde se usa o modelo OSI?", 19, 800, "#4f46e5")
    text(66, yb2 + 60, "É um modelo de referência:", 14, 500, MUTED)
    tips = [("Ensinar e documentar", "Dá a todos a mesma linguagem para falar de redes."),
            ("Diagnosticar por camadas", "Há sinal? (1) · Tem IP? (3) · O site responde? (7)"),
            ("Classificar equipamentos", "Switch de camada 2, router de camada 3, firewall de camada 7.")]
    for k, (t, d) in enumerate(tips):
        x = 380 + k * 505
        badge(x + 14, yb2 + 44, k + 1, "#4f46e5", 14, 15)
        text(x + 38, yb2 + 36, t, 16, 800, INK)
        para(x + 38, yb2 + 58, d, 450, 14, 500, INK)
    footer(6, "* O TLS costuma ser associado à camada 6, mas na prática funciona entre o transporte e a aplicação")
    end(path)
