from nucleo import *
from ilustracoes import *
from ..local import *

STEPS = [
    (1, "Chegar à rede", "DHCP", LAN, "Balcão que atribui moradas",
     [("PC", "Cheguei! Preciso de uma morada."), ("Router", "Fica com 192.168.1.23. A saída é o 192.168.1.1.")],
     "Acontece ao ligar o Wi-Fi ou o cabo, não a cada clique."),
    (2, "Perguntar a morada", "DNS · porta 53", ORANGE, "Posto de informações",
     [("PC", "Qual é a morada de www.exemplo.pt?"), ("DNS", "É a 203.0.113.10.")],
     "A resposta fica guardada (cache) durante algum tempo."),
    (3, "Encontrar a estação vizinha", "ARP", SWITCH, "Guia de marcha para o 1.º troço",
     [("PC", "Quem tem o 192.168.1.1?"), ("Router", "Sou eu: MAC 3C:22:FB:…")],
     "O destino está noutra rede, por isso tudo segue primeiro para o router."),
    (4, "Reservar e selar", "TCP + TLS · porta 443", BLUE, "Reserva confirmada e carga selada",
     [("PC", "SYN: posso enviar?"), ("Servidor", "SYN-ACK: podes."), ("PC", "ACK: combinado. Agora, TLS: cifrar.")],
     "O cadeado no browser indica que a ligação está cifrada (TLS)."),
    (5, "A viagem", "IP · routers · NAT", WAN, "Estação a estação até ao destino",
     None, "O comando tracert / traceroute mostra as estações do percurso."),
    (6, "A resposta", "HTTP", PINK, "Comboio de regresso com a carga",
     [("PC", "GET /: dá-me a página."), ("Servidor", "200 OK: aqui está.")],
     "O browser monta a página e pede imagens e estilos em mais viagens."),
]
TRIP = ["O router de casa troca o IP de origem (NAT)", "Cada router lê o IP de destino e escolhe o troço seguinte",
        "Em cada troço há uma nova guia MAC"]
REPLY = ["A página vem em muitas carruagens, às vezes por caminhos diferentes", "O TCP põe-nas por ordem e pede as que faltarem"]


LAYER = {1: ("Aplicação", "#db2777"), 2: ("Aplicação", "#db2777"), 3: ("Acesso à rede", "#16a34a"),
         4: ("Transporte (+ TLS)", "#2563eb"), 5: ("Internet", "#0e7490"), 6: ("Aplicação", "#db2777")}


def bubble(x, y, w, who, t, c, right=False):
    bx = x + (22 if right else 0)
    bw = w - 22
    lines = wrap(t, bw - 26, 15, 500)
    h = 34 + len(lines) * 20
    rect(bx, y, bw, h, c if not right else "#fff", c, 1.5, 10, op=0.1 if not right else 1)
    text(bx + 12, y + 20, T(who).upper(), 11.5, 800, c, extra='letter-spacing="0.8"', raw=True)
    for k, l in enumerate(lines):
        text(bx + 12, y + 41 + k * 20, l, 15, 500, INK, raw=True)
    return y + h + 8


def train_right(xfront, ty, color, n=2, s=0.7):
    train_facing_right(xfront, ty, color, n, s, (BLUE, ORANGE, LAN), "Pacote")


def build(path):
    begin()
    header(8, "A viagem de um clique", "O que acontece, passo a passo, quando abres um site no browser", PINK)
    rect(1290, 40, 590, 86, PINK_L, PINK, 2, 16)
    text(1314, 74, "Tudo isto demora, em geral,", 17, 700, INK)
    text(1314, 100, "menos de um segundo.", 17, 800, PINK)

    # ------------------------------------------------ percurso
    card(40, 152, 1840, 296)
    up, dn = 296, 360
    XS = {"pc": 120, "casa": 560, "op": 960, "net": 1360, "srv": 1770}
    track([(XS["pc"] + 40, up), (XS["srv"] - 46, up)], SWITCH, 0.8)
    track([(XS["pc"] + 40, dn), (XS["srv"] - 46, dn)], SWITCH, 0.8)
    text(XS["pc"] + 60, up - 30, "ida →", 13, 800, MUTED)
    text(XS["pc"] + 60, dn + 34, "← volta", 13, 800, MUTED)
    # arco TCP/TLS
    a(f'<path d="M{XS["pc"]},{up-50} Q{(XS["pc"]+XS["srv"])/2},{120} {XS["srv"]},{up-50}" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="8 6"/>')
    pill((XS["pc"] + XS["srv"]) / 2, 192, "ligação TCP + TLS entre o PC e o servidor", BLUE, size=13, cw=330)
    # PC e servidor
    rect(XS["pc"] - 50, up - 50, 100, 120, "#fff", BLUE, 2.5, 12)
    pc(XS["pc"], up + 20, BLUE, 1.7)
    text(XS["pc"], dn + 50, "O teu PC", 15, 800, BLUE, "middle")
    rect(XS["srv"] - 50, up - 50, 100, 120, "#fff", ORANGE, 2.5, 12)
    server(XS["srv"], up + 40, ORANGE, 1.5)
    text(XS["srv"], dn + 50, "Servidor do site", 15, 800, ORANGE, "middle")
    # estações intermédias
    for k, lab, c in [("casa", "Router de casa", ROUTER), ("op", "Router do operador", WAN), ("net", "Routers da Internet", WAN)]:
        x = XS[k]
        rect(x - 44, up - 34, 88, dn - up + 68, "#fff", c, 3, 14)
        router_icon(x, (up + dn) / 2, c, 22)
        text(x, dn + 58, lab, 14.5, 800, c, "middle")
    pill(XS["casa"], up - 50, "DHCP · NAT", ROUTER, size=12, cw=110)
    # DNS
    line(XS["op"] + 44, dn + 8, XS["op"] + 120, dn + 40, ORANGE, 2.5, "5 4")
    rect(XS["op"] + 120, dn + 12, 150, 56, "#fff", ORANGE, 2, 10)
    server(XS["op"] + 148, dn + 58, ORANGE, 0.9, 3)
    text(XS["op"] + 172, dn + 37, "Servidor", 13, 800, ORANGE)
    text(XS["op"] + 172, dn + 55, "DNS", 13, 800, ORANGE)
    # comboios
    train_right(XS["op"] - 58, up, ROUTER, 2, 0.62)
    loco_detailed(XS["net"] + 62, dn, PINK, 0.62)
    for i in range(2):
        wagon(XS["net"] + 62 + 112 + i * 90, dn, PINK, "Página", 80, 28, label_size=11)
    # marcadores numerados
    marks = [(1, XS["casa"] + 64, up - 50), (2, XS["op"] + 290, dn + 40), (3, (XS["pc"] + XS["casa"]) / 2 + 40, up - 40),
             (4, (XS["pc"] + XS["srv"]) / 2 - 190, 192), (5, XS["net"] + 70, up - 46), (6, XS["srv"] - 120, dn + 40)]
    for n, mx, my in marks:
        c = STEPS[n - 1][3]
        a(f'<circle cx="{mx}" cy="{my}" r="17" fill="{c}" stroke="#fff" stroke-width="3"/>')
        text(mx, my + 6, str(n), 16, 800, "#fff", "middle")

    # ------------------------------------------------ cartões dos passos
    cw, g = 296.6, 12
    for i, (n, t, proto, c, an, dlg, note) in enumerate(STEPS):
        x, y = 40 + i * (cw + g), 462
        card(x, y, cw, 568, c, band=8)
        badge(x + 36, y + 46, n, c, 22, 22)
        para(x + 68, y + 42, t, cw - 84, 19, 800, INK, 1.2)
        pw = tw(proto, 12.5, 800) + 22
        rect(x + 20, y + 92, pw, 26, c, None, 0, 13)
        text(x + 20 + pw / 2, y + 109, proto, 12.5, 800, "#fff", "middle")
        yy = para(x + 20, y + 146, an, cw - 40, 16.5, 800, c) + 12
        if dlg:
            for k, (who, s_) in enumerate(dlg):
                yy = bubble(x + 18, yy, cw - 36, who, s_, c, right=(who != "PC"))
        else:
            yy = bullets(x + 22, yy + 14, TRIP, cw - 40, 15.5, INK, c, gap=10) - 6
        if n == 6:
            yy = bullets(x + 22, yy + 14, REPLY, cw - 40, 14, INK, c, gap=5)
        lay, lc = LAYER[n]
        text(x + 20, y + 452, "Camada TCP/IP:", 13, 800, MUTED)
        lw = tw(lay, 13, 800) + 22
        rect(x + 128, y + 434, lw, 26, lc, None, 0, 13, op=0.14)
        text(x + 128 + lw / 2, y + 452, lay, 13, 800, lc, "middle")
        line(x + 20, y + 476, x + cw - 20, y + 476, LINE, 1.5)
        para(x + 20, y + 504, note, cw - 40, 13.5, 500, MUTED)
    footer(8, "Os passos 1 a 3 só se repetem quando necessário; os passos 4 a 6 acontecem em cada visita a um site")
    end(path)
