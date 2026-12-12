from nucleo import *
from ilustracoes import *
from ..local import *

def panel(x, y, w, h, n, title, color):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="#fff" stroke="#e2e8f0" stroke-width="2"/>')
    a(f'<rect x="{x}" y="{y}" width="8" height="{h}" rx="4" fill="{color}"/>')
    badge(x + 46, y + 40, n, color)
    text(x + 80, y + 49, title, 25, 800, INK)

def build(path, standalone=False, n=5):
    begin()
    if standalone:
        text(40, 72, "Redes de computadores explicadas com comboios", 42, 800, INK)
        text(42, 112, "Uma analogia ferroviária: LAN, Internet, switch, VLAN, subnet, router, NAT e bridge", 20, 500, MUTED)
    else:
        header(n, "Da rede local à Internet", "LAN, WAN, switch, VLAN, subnet, routers, bridge e NAT", LAN)
    ty = 152
    track([(1120, ty), (1895, ty)], SWITCH, 0.8)
    hero_train(1190, ty, 3, wagon_w=150, gap=14)
    text(1500, 26, "Comboio = uma comunicação (fluxo de dados)  ·  sentido da marcha ←", 14, 700, ROUTER, "middle")
    PW, PH = 925, 385
    # ---------------------------------------------------------------- CENA 1
    PX, PY, PW, PH = 30, 178, 925, 385
    a(f'<g transform="translate({PX},{PY})">')
    panel(0, 0, PW, PH, 1, "Rede local e Internet", LAN)
    # LAN
    region(24, 80, 300, 285, LAN_L, LAN)
    text(44, 110, "LAN", 22, 800, LAN); text(96, 110, "rede ferroviária local", 13, 500, "#166534")
    track([(70, 178), (290, 178), (290, 335), (70, 335), (70, 178)], LAN)
    house(110, 170, LAN); house(250, 170, LAN)
    pc(110, 312, LAN); pc(250, 312, LAN)
    # balcão DHCP
    a(f'<rect x="130" y="214" width="100" height="58" rx="8" fill="#fff" stroke="{LAN}" stroke-width="2"/>')
    a(f'<rect x="130" y="214" width="100" height="18" rx="8" fill="{LAN}"/>')
    text(180, 228, "DHCP", 12.5, 800, "#fff", "middle")
    text(180, 250, "balcão de", 11.5, 500, "#166534", "middle")
    text(180, 264, "endereços", 11.5, 500, "#166534", "middle")
    wagon(150, 335, LAN, "Pacote", w=74, h=28, label_size=11)
    # ligação ao router
    track([(290, 240), (360, 240)], ROUTER)
    track([(470, 240), (535, 240)], ROUTER)
    station(415, 268, "Router", ROUTER, "estação de intercâmbio", w=100, h=62)
    # WAN / Internet
    region(510, 80, 395, 285, WAN_L, WAN)
    text(530, 110, "WAN / Internet", 21, 800, WAN)
    text(530, 128, "rede ferroviária muito maior", 12.5, 500, "#5b21b6")
    N = {"e": (540, 240), "a": (620, 170), "b": (630, 300), "c": (725, 235), "d": (800, 160), "f": (805, 305), "s": (868, 235)}
    for p, q in [("e", "a"), ("e", "b"), ("a", "c"), ("b", "c"), ("a", "d"), ("c", "d"), ("c", "f"), ("b", "f"), ("d", "s"), ("f", "s")]:
        track([N[p], N[q]], WAN, 0.75)
    for k, (x, y) in N.items():
        if k not in ("e", "s"):
            a(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="{WAN}" stroke-width="3"/>')
    server(868, 262, WAN)
    text(868, 280, "Destino", 11.5, 700, WAN, "middle")
    # dois caminhos diferentes
    a(f'<path d="M556,224 L612,160 L790,150" fill="none" stroke="{RED}" stroke-width="2.5" stroke-dasharray="6 5" marker-end="url(#ah-{RED[1:]})"/>')
    a(f'<path d="M556,258 L625,318 L790,320" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="6 5" marker-end="url(#ah-{BLUE[1:]})"/>')
    text(775, 140, "caminho 1", 12, 700, RED, "middle")
    text(712, 345, "caminho 2", 12, 700, BLUE, "middle")
    a('</g>')

    # ---------------------------------------------------------------- CENA 2
    PX, PY = 965, 178
    a(f'<g transform="translate({PX},{PY})">')
    panel(0, 0, PW, PH, 2, "Switch, subnet e VLAN", BLUE)
    region(24, 76, 877, 292, "#f8fafc", GRAY, dash=True)
    text(44, 100, "Estação local", 14, 700, MUTED)
    # switch
    a(f'<rect x="44" y="180" width="150" height="96" rx="12" fill="{SWITCH}"/>')
    text(119, 212, "Switch", 19, 800, "#fff", "middle")
    for i in range(6):
        c = BLUE if i < 3 else AMBER
        a(f'<rect x="{58+i*22}" y="228" width="16" height="12" rx="2" fill="{c}"/>')
    text(119, 262, "portas", 11, 500, "#cbd5e1", "middle")
    text(119, 300, "encaminha dentro", 12.5, 600, SWITCH, "middle")
    text(119, 316, "da rede local", 12.5, 600, SWITCH, "middle")
    # linhas VLAN
    track([(194, 205), (270, 150), (600, 150)], BLUE)
    track([(194, 255), (270, 320), (600, 320)], AMBER)
    pill(420, 180, "VLAN 10 — Funcionários", BLUE, cw=230)
    pill(420, 352, "VLAN 20 — Visitantes", AMBER, cw=210)
    wagon(470, 150, BLUE, "Pacote", w=74, h=28, label_size=11, tag_lines=["IP dest.", "10.0.10.25"], tag_size=10.5)
    wagon(300, 320, AMBER, "Pacote", w=74, h=28, label_size=11)
    # nota central
    a(f'<rect x="300" y="198" width="265" height="80" rx="12" fill="#fff" stroke="#cbd5e1" stroke-width="1.5"/>')
    text(432, 222, "Em geral: cada VLAN tem", 14, 700, INK, "middle")
    text(432, 241, "a sua própria subnet", 14, 700, INK, "middle")
    text(432, 260, "VLAN = linha lógica separada", 11.5, 500, MUTED, "middle")
    text(432, 273, "Subnet = zona de endereços", 11.5, 500, MUTED, "middle")
    # distritos
    region(612, 92, 275, 120, BLUE_L, BLUE)
    text(630, 120, "Subnet A", 18, 800, BLUE); text(630, 140, "código 10.0.10.0/24", 12.5, 600, "#1e40af")
    for i in range(3): pc(670 + i * 80, 190, BLUE)
    region(612, 236, 275, 120, AMBER_L, AMBER)
    text(630, 264, "Subnet B", 18, 800, AMBER); text(630, 284, "código 10.0.20.0/24", 12.5, 600, "#92400e")
    for i in range(3): laptop(670 + i * 80, 334, AMBER)
    a('</g>')

    # ---------------------------------------------------------------- CENA 3
    PX, PY = 30, 578
    a(f'<g transform="translate({PX},{PY})">')
    panel(0, 0, PW, PH, 3, "Dois routers", ROUTER)
    TY = 245
    region(24, 90, 185, 255, BLUE_L, BLUE)
    text(40, 118, "LAN A", 19, 800, BLUE); text(40, 136, "192.168.1.0/24", 12.5, 600, "#1e40af")
    pc(80, 195, BLUE); pc(150, 195, BLUE); laptop(80, 310, BLUE); laptop(150, 310, BLUE)
    track([(115, 160), (115, 330)], BLUE, 0.7)
    track([(115, TY), (250, TY)], BLUE)
    region(716, 90, 185, 255, ORANGE_L, ORANGE)
    text(732, 118, "LAN B", 19, 800, ORANGE); text(732, 136, "192.168.2.0/24", 12.5, 600, "#9a3412")
    pc(772, 195, ORANGE); pc(842, 195, ORANGE); laptop(772, 310, ORANGE); laptop(842, 310, ORANGE)
    track([(807, 160), (807, 330)], ORANGE, 0.7)
    track([(670, TY), (807, TY)], ORANGE)
    # rede de trânsito
    track([(340, TY), (580, TY)], GRAY)
    pill(460, TY + 36, "rede de trânsito", "#e2e8f0", INK, 13, 700, cw=150)
    station(295, TY + 28, "Router A", ROUTER, w=92, h=60)
    station(625, TY + 28, "Router B", ROUTER, w=92, h=60)
    # placas de destino
    def sign(cx, y, l1, l2):
        a(f'<line x1="{cx}" y1="{y+46}" x2="{cx}" y2="{y+70}" stroke="{SWITCH}" stroke-width="3"/>')
        a(f'<rect x="{cx-92}" y="{y}" width="184" height="48" rx="7" fill="{ROUTER}"/>')
        text(cx, y + 20, l1, 12.5, 700, "#fff", "middle")
        text(cx, y + 38, l2, 12.5, 600, "#cffafe", "middle")
    sign(305, 82, "Destino 192.168.2.0/24", "→ seguir para Router B")
    sign(615, 82, "Destino 192.168.1.0/24", "→ seguir para Router A")
    # firewall
    bx = 520
    a(f'<rect x="{bx-4}" y="{TY-56}" width="8" height="56" fill="{SWITCH}"/>')
    a(f'<g transform="rotate(-12 {bx} {TY-44})"><rect x="{bx-80}" y="{TY-50}" width="80" height="11" rx="3" fill="#fff" stroke="{RED}" stroke-width="2"/>')
    for i in range(4):
        a(f'<rect x="{bx-76+i*20}" y="{TY-49}" width="10" height="9" fill="{RED}"/>')
    a('</g>')
    pill(548, 172, "Firewall / regras", RED, size=13, cw=150)
    wagon(355, TY, ROUTER, "Pacote", w=70, h=28, label_size=11)
    tag(390, TY - 46, ["IP dest.", "192.168.2.20"], 10.5)
    text(462, 370, "Cada router encaminha as carruagens para a rede de destino", 13, 600, MUTED, "middle")
    a('</g>')

    # ---------------------------------------------------------------- CENA 4
    PX, PY = 965, 578
    a(f'<g transform="translate({PX},{PY})">')
    panel(0, 0, PW, PH, 4, "Bridge mode e double NAT", ORANGE)
    a(f'<line x1="462" y1="86" x2="462" y2="365" stroke="#e2e8f0" stroke-width="2"/>')
    # A) bridge
    text(30, 104, "A) Router B em modo bridge / access point", 15.5, 800, INK)
    region(24, 120, 420, 210, BLUE_L, BLUE)
    text(40, 146, "LAN A", 17, 800, BLUE); text(96, 146, "uma única rede: 192.168.1.0/24", 12.5, 600, "#1e40af")
    track([(120, 230), (330, 230)], BLUE)
    station(95, 258, "Router A", ROUTER, w=84, h=56)
    station(355, 258, "Router B", BLUE, "bridge / AP", kind="ap", w=84, h=56)
    laptop(400, 172, BLUE); pc(420, 210, BLUE)
    pc(60, 312, BLUE); laptop(150, 312, BLUE)
    wagon(190, 230, BLUE, "Pacote", w=70, h=26, label_size=11)
    text(234, 354, "Prolonga a mesma rede — sem novo distrito", 13.5, 700, BLUE, "middle")
    # B) double NAT
    text(484, 104, "B) Double NAT", 15.5, 800, INK)
    TY = 205
    track([(500, TY), (556, TY)], ORANGE)
    track([(636, TY), (706, TY)], BLUE)
    track([(786, TY), (840, TY)], WAN)
    pc(492, TY - 12, ORANGE)
    station(596, TY + 24, "Router B", ORANGE, "estação de fronteira", w=80, h=54, kind="nat")
    station(746, TY + 24, "Router A", ROUTER, "estação de fronteira", w=80, h=54, kind="nat")
    # nuvem Internet
    a(f'<path d="M842,{TY+16} a20,20 0 0 1 4,-36 a24,24 0 0 1 44,-4 a16,16 0 0 1 8,40 z" fill="{WAN_L}" stroke="{WAN}" stroke-width="2.5"/>')
    text(872, TY + 38, "Internet", 12.5, 800, WAN, "middle")
    # etiquetas reescritas
    text(484, 298, "A etiqueta de origem é trocada duas vezes:", 12.5, 700, INK)
    chips = [("192.168.2.20", ORANGE_L, ORANGE), ("192.168.1.2", BLUE_L, BLUE), ("203.0.113.5", WAN_L, WAN)]
    for i, (t, f, s) in enumerate(chips):
        cx = 540 + i * 135
        a(f'<rect x="{cx-52}" y="306" width="104" height="26" rx="6" fill="{f}" stroke="{s}" stroke-width="1.8"/>')
        text(cx, 324, t, 12.5, 700, s, "middle")
        if i < 2:
            arrow(cx + 55, 319, cx + 79, 319, INK, 2)
    # aviso
    a(f'<path d="M496,362 L508,341 L520,362 Z" fill="#facc15" stroke="#a16207" stroke-width="1.5" stroke-linejoin="round"/>')
    text(508, 359, "!", 12, 900, "#713f12", "middle")
    text(528, 359, "Pode complicar ligações recebidas", 14, 800, RED)
    a('</g>')

    # ---------------------------------------------------------------- legenda + nota
    LY = 974
    a(f'<rect x="30" y="{LY}" width="1860" height="92" rx="18" fill="#fff" stroke="#e2e8f0" stroke-width="2"/>')
    text(56, LY + 36, "Legenda", 18, 800, INK)
    text(56, LY + 58, "termos-chave", 12.5, 500, MUTED)
    items = [("DHCP", LAN, "balcão que atribui endereços às estações"),
             ("NAT", ORANGE, "estação de fronteira que traduz endereços"),
             ("Router", ROUTER, "encaminha entre redes"),
             ("Switch", SWITCH, "encaminha dentro da rede local"),
             ("Bridge", BLUE, "prolonga a mesma rede")]
    cols = [200, 680, 1160]
    for i, (k, c, d) in enumerate(items):
        x = cols[i % 3]; y = LY + 34 + (i // 3) * 36
        a(f'<rect x="{x}" y="{y-17}" width="70" height="24" rx="6" fill="{c}"/>')
        text(x + 35, y, k, 13, 800, "#fff", "middle")
        text(x + 80, y, "= " + T(d), 15, 500, INK, raw=True)
    # chave da analogia
    x = 1160; y = LY + 70
    text(x, y, "Comboio = comunicação · Carruagem = pacote · Etiqueta = IP", 14, 600, MUTED)
    text(1640, LY + 34, "ⓘ Os pacotes de uma comunicação", 13, 500, MUTED, "start", "italic")
    text(1659, LY + 52, "podem seguir caminhos diferentes", 13, 500, MUTED, "start", "italic")

    if not standalone:
        pass
    end(path)
