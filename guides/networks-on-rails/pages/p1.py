from core import *
from illustrations import *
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
    header(1, "Departure and arrival points", "End devices are the stations where data journeys begin or end", BLUE)

    # ---------------- left column: concepts
    X, CW = 40, 560
    # A) client and server
    card(X, 165, CW, 272, BLUE)
    text(X + 28, 203, "Client and server", 22, 800, INK)
    track([(150, 262), (480, 262)], BLUE, 0.8)
    track([(150, 322), (480, 322)], WAN, 0.8)
    wagon(205, 262, BLUE, "Request", w=86, h=28, label_size=12)
    arrow(300, 240, 350, 240, BLUE, 2.5)
    wagon(370, 322, WAN, "Reply", w=90, h=28, label_size=12)
    arrow(355, 300, 305, 300, WAN, 2.5)
    rect(70, 245, 80, 90, "#fff", BLUE, 2.5, 10)
    laptop(110, 300, BLUE, 1.3)
    text(110, 356, "Client", 15, 800, BLUE, "middle")
    rect(480, 245, 80, 90, "#fff", WAN, 2.5, 10)
    server(520, 322, WAN, 1.3)
    text(520, 356, "Server", 15, 800, WAN, "middle")
    y = para(X + 28, 390, "The client starts the journey (asks); the server waits for arrivals at a platform (port) and replies.", CW - 56, 14.5, 500, INK)
    para(X + 28, y + 2, "The same device can be both client and server.", CW - 56, 14.5, 700, MUTED)

    # B) MAC and IP
    card(X, 452, CW, 270, TAG_S)
    text(X + 28, 490, "Every station has two identities", 22, 800, INK)
    rect(68, 512, 190, 78, SWITCH_L, SWITCH, 2, 10)
    text(163, 545, "MAC", 22, 800, SWITCH, "middle")
    text(163, 572, "3C:22:FB:1A:9E:04", 13, 700, SWITCH, "middle")
    text(280, 532, "Maker's plate", 17, 800, SWITCH)
    para(280, 556, "Burnt into the network card. Used on the local section: the switch follows it.", 300, 14, 500, INK)
    rect(68, 608, 190, 78, TAG, TAG_S, 2, 10)
    text(163, 641, "IP", 22, 800, "#78350f", "middle")
    text(163, 668, "192.168.1.23", 13, 700, "#78350f", "middle")
    text(280, 628, "Current address", 17, 800, "#92400e")
    para(280, 652, "Given by the network (DHCP). Changes when the station moves network.", 290, 14, 500, INK)
    text(X + 28, 710, "There is also IPv6, with longer addresses (e.g. 2001:db8::23).", 13, 500, MUTED)

    # C) ports
    card(X, 737, CW, 293, LAN)
    text(X + 28, 775, "Numbered platforms = ports", 22, 800, INK)
    ports = [("80", "HTTP", "web pages"), ("443", "HTTPS", "secure (encrypted) web pages"),
             ("53", "DNS", "turns names into IP addresses"), ("22", "SSH", "secure remote access")]
    for i, (p, proto, d) in enumerate(ports):
        yy = 808 + i * 46
        rect(68, yy, 64, 34, LAN, None, 0, 7)
        text(100, yy + 23, p, 17, 800, "#fff", "middle")
        rect(140, yy + 13, 46, 8, "#cbd5e1", None, 0, 2)
        text(198, yy + 23, proto, 16, 800, LAN)
        text(268, yy + 23, d, 14.5, 500, INK)
    para(X + 28, 1006, "IP = which station  ·  Port = which platform (service)", CW - 56, 14.5, 700, MUTED)

    # ---------------- device grid
    devs = [
        ("Server", WAN, server, "Large terminus", ["Cable", "Fibre", "Fixed IP"],
         ["Always on, waiting for arrivals", "Stores and serves websites, email, videos and files"]),
        ("Desktop computer", BLUE, pc, "Neighbourhood station", ["Cable", "Wi-Fi"],
         ["Usually a client: it starts the journeys", "With a cable it has the most stable connection"]),
        ("Laptop", ROUTER, laptop, "Mobile station", ["Wi-Fi", "Cable (optional)"],
         ["Changes network: home, school, café", "Gets a new IP address on each network"]),
        ("Mobile phone", PINK, phone, "Station with two lines", ["Wi-Fi", "Mobile network 4G / 5G"],
         ["Wi-Fi at home; the mobile network outside", "Switches line automatically when leaving home"]),
        ("Tablet", AMBER, tablet, "Passenger station", ["Wi-Fi", "4G / 5G (some)"],
         ["Mostly receives: video, apps, reading", "Shares the Wi-Fi line with other devices"]),
        ("Smart TV", ORANGE, tv, "Heavy freight terminal", ["Cable", "Wi-Fi"],
         ["Receives lots of data in a row (streaming)", "For 4K video, a network cable is more reliable"]),
        ("Raspberry Pi", LAN, raspberry, "Small multi-purpose station", ["Cable", "Wi-Fi"],
         ["Can be a client or a server", "E.g. home server, home automation, ad blocking"]),
        ("Smart plug (IoT)", TEAL, smartplug, "Request stop", ["Wi-Fi 2.4 GHz", "Zigbee / Matter"],
         ["Few carriages: short commands (on / off)", "Good practice: keep IoT on its own network or VLAN"]),
        ("Network printer", SWITCH, printer, "Service station", ["Cable", "Wi-Fi"],
         ["Receives jobs from several computers", "A reserved IP makes it easy to find"]),
    ]
    gx, gy, cw, ch, g = 620, 165, 408, 280, 18
    for i, d in enumerate(devs):
        c, r = i % 3, i // 3
        device_card(gx + c * (cw + g), gy + r * (ch + 13), cw, ch, *d)

    footer(1, "End device = station where a data journey begins or ends")
    end(path)
