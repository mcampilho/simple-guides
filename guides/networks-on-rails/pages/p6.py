from core import *
from illustrations import *
from ..local import *

LAYER_COLORS = {7: "#db2777", 6: "#9333ea", 5: "#4f46e5", 4: "#2563eb", 3: "#0e7490", 2: "#16a34a", 1: "#ca8a04"}

LAYERS = [
    (7, "Application", "Application@@blank", "The service requested",
     "What you want to send or receive: a web page, an email, a message.",
     ["Data"], "HTTP / HTTPS, DNS, SMTP, IMAP, FTP, SSH", "Servers, proxies, application firewalls"),
    (6, "Presentation", "Presentation@@blank", "Packing and sealing the cargo",
     "Putting data in a common format, compressing and encrypting it.",
     ["Data"], "TLS (encryption)*, UTF-8, JPEG, MP4", "Software on the devices"),
    (5, "Session", "Session@@blank", "Booking and keeping the journey",
     "Opening, keeping and ending the conversation between two stations.",
     ["Data"], "Session management, RPC, NetBIOS", "Software on the devices"),
    (4, "Transport", "Transport@@blank", "Parcel service",
     "TCP: registered, numbered, signed for. UDP: express, no guarantees. The port gives the platform.",
     ["Segment (TCP)", "Datagram (UDP)"], "TCP, UDP (QUIC runs over UDP)", "Firewalls (port rules), load balancers"),
    (3, "Network", "Network@@blank", "Label with the final destination IP",
     "Routers read it and choose the route between networks. It stays the same end to end.",
     ["Packet"], "IPv4, IPv6, ICMP (ping)", "Routers, layer 3 switches"),
    (2, "Data link", "Data link@@blank", "Waybill for the next section",
     "Carries the MACs of this station and the next. Replaced on every section; the switch follows it.",
     ["Frame"], "Ethernet, Wi-Fi (802.11), VLAN (802.1Q), ARP", "Switches, access points, bridges, network cards"),
    (1, "Physical", "Physical@@blank", "The tracks and signals",
     "Bits turned into electricity, light or radio waves; cables, plugs and frequencies.",
     ["Bits"], "Network cable, fibre, coaxial, radio; RJ45 plug", "Hubs, repeaters, cables, modems / ONT"),
]

COLX = {"layer": 120, "an": 440, "unit": 1010, "proto": 1190, "eq": 1560}


def build(path):
    begin()
    header(6, "The OSI model", "Seven layers to organise a data journey, from the cargo to the tracks", "#4f46e5")
    heads = [("layer", "Layer"), ("an", "In the railway analogy"), ("unit", "Unit"),
             ("proto", "Protocols and examples"), ("eq", "Typical equipment")]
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
    # side arrows: send / receive
    yt, yb = y0 + 10, y0 + 7 * (rh + gap) - gap - 10
    arrow(48, yt, 48, yb, "#4f46e5", 4)
    arrow(90, yb, 90, yt, LAN, 4)
    cy = (yt + yb) / 2
    a(f'<g transform="rotate(-90 32 {cy})"><text x="32" y="{cy}" font-family="{FONT}" font-size="13" font-weight="800" fill="#4f46e5" text-anchor="middle" letter-spacing="1">{esc(T("SENDING: DATA GOES DOWN AND IS PACKED"))}</text></g>')
    a(f'<g transform="rotate(-90 74 {cy})"><text x="74" y="{cy}" font-family="{FONT}" font-size="13" font-weight="800" fill="{LAN}" text-anchor="middle" letter-spacing="1">{esc(T("RECEIVING: IT GOES UP AND IS UNPACKED"))}</text></g>')
    # where it is used
    yb2 = y0 + 7 * (rh + gap) + 6
    rect(40, yb2, 1840, 1032 - yb2, "#eef2ff", "#4f46e5", 2, 16)
    text(66, yb2 + 36, "Where is the OSI model used?", 19, 800, "#4f46e5")
    text(66, yb2 + 60, "It is a reference model:", 14, 500, MUTED)
    tips = [("Teaching and documenting", "Gives everyone the same language to talk about networks."),
            ("Troubleshooting layer by layer", "Signal? (1) · Got an IP? (3) · Site responding? (7)"),
            ("Classifying equipment", "Layer 2 switch, layer 3 router, layer 7 firewall.")]
    for k, (t, d) in enumerate(tips):
        x = 380 + k * 505
        badge(x + 14, yb2 + 44, k + 1, "#4f46e5", 14, 15)
        text(x + 38, yb2 + 36, t, 16, 800, INK)
        para(x + 38, yb2 + 58, d, 450, 14, 500, INK)
    footer(6, "* TLS is often placed at layer 6, but in practice it works between transport and application")
    end(path)
