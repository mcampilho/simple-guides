from core import *
from illustrations import *
from ..local import *

DEEP = "#0f766e"
PARTS = [(1, "Departure and arrival points", "End devices: servers, PCs, mobile phones, IoT", BLUE),
         (2, "The technical stations", "Hub, switch, router, modem / ONT, Wi-Fi, mesh and firewall", ROUTER),
         (3, "The tracks", "Network cable, fibre, coaxial, Wi-Fi, mobile network and backbone", ORANGE),
         (4, "The route map", "PAN, LAN, MAN and WAN scales, and topologies", WAN),
         (5, "From the local network to the Internet", "Switch, VLAN, subnet, routers, bridge and NAT", LAN),
         (6, "The OSI model", "The 7 layers, with protocols and equipment", "#4f46e5"),
         (7, "The TCP/IP model", "4 layers, encapsulation and a journey in sections", DEEP),
         (8, "The journey of a click", "DHCP, DNS, ARP, TCP, TLS and HTTP, step by step", PINK)]
KEY = [("Train", "a communication (data flow)"), ("Carriage", "a data packet"),
       ("Label", "the destination IP address"), ("Waybill", "the MAC address for the section"),
       ("Station", "a device"), ("Platform", "a port (service)"),
       ("Tracks", "the transmission medium"), ("Route map", "the network topology")]


def build(path):
    begin()
    # decorative strips
    a(f'<circle cx="1780" cy="120" r="260" fill="{BLUE}" fill-opacity="0.05"/>')
    a(f'<circle cx="1600" cy="-40" r="200" fill="{WAN}" fill-opacity="0.05"/>')
    text(64, 96, "AN ILLUSTRATED GUIDE TO COMPUTER NETWORKS", 16, 800, ROUTER, extra='letter-spacing="3"')
    text(60, 190, "Networks on Rails", 88, 800, INK)
    text(64, 240, "How networks work, explained with trains, stations and lines", 27, 500, MUTED)
    # train scene
    ty = 476
    a(f'<rect x="0" y="{ty+6}" width="{W}" height="18" fill="{SWITCH}" fill-opacity="0.06"/>')
    track([(30, ty), (1890, ty)], SWITCH, 1.1)
    station(170, ty - 22, None, ORANGE, kind="plain", w=150, h=96)
    server(170, ty - 46, ORANGE, 1.4)
    text(170, ty - 160, "Destination station", 17, 800, ORANGE, "middle")
    text(170, ty - 142, "server", 13, 500, MUTED, "middle")
    hero_train(400, ty, 3, s=1.55, wagon_w=160, gap=16)
    station(1770, ty - 22, None, BLUE, kind="plain", w=150, h=96)
    pc(1770, ty - 56, BLUE, 1.6)
    text(1770, ty - 160, "Departure station", 17, 800, BLUE, "middle")
    text(1770, ty - 142, "your computer", 13, 500, MUTED, "middle")
    # index
    text(64, 556, "IN THIS GUIDE", 15, 800, MUTED, extra='letter-spacing="2"')
    cw, g = 217.75, 14
    for i, (n, t, d, c) in enumerate(PARTS):
        x, y = 40 + i * (cw + g), 574
        card(x, y, cw, 262, c, band=8)
        badge(x + 40, y + 52, n, c, 24, 24)
        yy = para(x + 22, y + 108, t, cw - 40, 18, 800, INK, 1.25)
        para(x + 22, yy + 6, d, cw - 40, 14, 500, MUTED)
    # analogy key
    rect(40, 852, 1840, 180, "#fff", LINE, 2, 18)
    text(68, 892, "The analogy in eight pieces", 20, 800, INK)
    for i, (k, v) in enumerate(KEY):
        x = 68 + (i % 4) * 455
        y = 940 + (i // 4) * 50
        c = [ROUTER, BLUE, TAG_S, LAN, ORANGE, "#4f46e5", SWITCH, WAN][i]
        wk = tw(k, 15, 800) + 26
        rect(x, y - 21, wk, 30, c, None, 0, 15)
        text(x + wk / 2, y - 1, k, 15, 800, "#fff", "middle")
        text(x + wk + 10, y - 1, "= " + T(v), 15.5, 500, INK, raw=True)
    end(path)
