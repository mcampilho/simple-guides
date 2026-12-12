from core import *
from illustrations import *
from ..local import *
from .p6 import LAYER_COLORS

OSI = [(7, "Application"), (6, "Presentation"), (5, "Session"), (4, "Transport"), (3, "Network"), (2, "Data link"), (1, "Physical")]
TCPIP = [("Application", (7, 5), "#db2777", "HTTP / HTTPS, DNS, SMTP, SSH, TLS", "The service requested and the cargo"),
         ("Transport", (4, 4), "#2563eb", "TCP, UDP, QUIC", "Registered parcel or express; ports"),
         ("Internet", (3, 3), "#0e7490", "IPv4, IPv6, ICMP", "IP label and routes between networks"),
         ("Network access", (2, 1), "#16a34a", "Ethernet, Wi-Fi, fibre, 4G / 5G", "The section's waybill and the tracks")]
DEEP = "#0f766e"


def build(path):
    begin()
    header(7, "The TCP/IP model", "The four layers the Internet actually uses, and how a journey is packed", DEEP)

    # ------------------------------------------------ OSI ↔ TCP/IP
    card(40, 160, 860, 870)
    text(66, 200, "OSI (7 layers) and TCP/IP (4 layers)", 22, 800, INK)
    text(80, 236, "OSI · reference", 13, 800, MUTED, extra='letter-spacing="1"')
    text(440, 236, "TCP/IP · what is used in practice", 13, 800, MUTED, extra='letter-spacing="1"')
    y0, bh, g = 250, 80, 6
    ytop = {n: y0 + i * (bh + g) for i, (n, _) in enumerate(OSI)}
    for name, (hi, lo), c, proto, an in TCPIP:
        ya, yb = ytop[hi], ytop[lo] + bh
        a(f'<path d="M318,{ya} L432,{ya} L432,{yb} L318,{yb} Z" fill="{c}" fill-opacity="0.10"/>')
    for n, nm in OSI:
        c = LAYER_COLORS[n]
        y = ytop[n]
        rect(70, y, 248, bh, c, None, 0, 10)
        text(92, y + 52, str(n), 30, 800, "#fff")
        text(130, y + 48, nm, 17, 800, "#fff")
    for name, (hi, lo), c, proto, an in TCPIP:
        ya, yb = ytop[hi], ytop[lo] + bh
        rect(432, ya, 440, yb - ya, "#fff", c, 3, 12)
        a(f'<rect x="432" y="{ya}" width="12" height="{yb-ya}" rx="6" fill="{c}"/>')
        my = (ya + yb) / 2
        text(462, my - 14, name, 22, 800, c)
        text(462, my + 10, proto, 14.5, 700, INK)
        text(462, my + 32, an, 14, 500, MUTED)
        if name == "Application":
            for k, (bx, by_) in enumerate([(770, ya + 120), (808, ya + 120), (789, ya + 90)]):
                rect(bx, by_, 34, 28, c, None, 0, 4, op=0.25 + 0.2 * k)
        if name == "Network access":
            track([(462, yb - 28), (850, yb - 28)], c, 0.6)
    yb = ytop[1] + bh + 22
    rect(66, yb, 808, 1010 - yb, "#f0fdfa", DEEP, 1.5, 12)
    text(88, yb + 30, "Where is it used?", 16, 800, DEEP)
    para(88, yb + 54, "Everywhere: Windows, macOS, Linux, Android and iOS all include the TCP/IP stack, and it is what makes the Internet work. OSI is the map used for teaching and troubleshooting.", 760, 14.5, 500, INK)
    text(88, 1000, "Note: some books use 5 layers, splitting Physical from Data link.", 13, 500, MUTED, style="italic")

    # ------------------------------------------------ encapsulation
    X = 920
    card(X, 160, 960, 450)
    text(X + 26, 200, "Encapsulation: how the cargo is packed", 22, 800, INK)
    text(X + 26, 226, "Each layer adds its own header, like boxes inside boxes.", 14.5, 500, MUTED)
    BX = {"eth": (1090, 1170), "ip": (1170, 1250), "tcp": (1250, 1330), "dados": (1330, 1460), "fcs": (1460, 1505)}
    COL = {"eth": "#16a34a", "ip": "#0e7490", "tcp": "#2563eb", "dados": "#db2777", "fcs": "#16a34a"}
    LAB = {"eth": "MAC", "ip": "IP", "tcp": "TCP", "dados": "Data", "fcs": "FCS"}
    rows = [("Data", ["dados"], "The cargo: e.g. a request for a page"),
            ("Segment", ["tcp", "dados"], "+ TCP header: ports and numbering"),
            ("Packet", ["ip", "tcp", "dados"], "+ IP header: label with source and destination"),
            ("Frame", ["eth", "ip", "tcp", "dados", "fcs"], "+ MAC waybill and a final check (FCS)")]
    for i, (nm, parts, d) in enumerate(rows):
        y = 250 + i * 64
        text(X + 26, y + 32, nm, 17, 800, INK)
        for p in parts:
            x1, x2 = BX[p]
            rect(x1, y + 6, x2 - x1 - 3, 40, COL[p], None, 0, 6, op=1 if p != "dados" else 0.85)
            text((x1 + x2 - 3) / 2, y + 31, LAB[p], 13, 800, "#fff", "middle")
        para(1525, y + 24, d, 340, 14, 500, INK)
    y = 250 + 4 * 64
    text(X + 26, y + 32, "Bits", 17, 800, INK)
    track([(1090, y + 36), (1505, y + 36)], "#ca8a04", 0.7)
    text(1297, y + 22, "0 1 1 0 1 0 0 1 1 1 0 1 0 0 1 0 1 1", 14, 700, "#a16207", "middle")
    para(1525, y + 24, "Signals on the tracks: electricity, light or radio", 340, 14, 500, INK)
    rect(X + 26, 578 - 6, 908, 0, LINE)
    text(X + 26, 590, "At the destination, it is unpacked in reverse: bits → frame → packet → segment → data.", 14.5, 700, DEEP)

    # ------------------------------------------------ journey hop by hop
    card(X, 626, 960, 404)
    text(X + 26, 666, "A journey in sections", 22, 800, INK)
    text(X + 26, 692, "What changes and what stays the same between stations", 14.5, 500, MUTED)
    ty = 790
    xs = [985, 1235, 1525, 1810]
    track([(xs[0] + 20, ty), (xs[3] - 30, ty)], SWITCH, 0.8)
    rect(xs[0] - 34, ty - 66, 68, 66, "#fff", BLUE, 2.5, 10)
    pc(xs[0], ty - 18, BLUE, 1.2)
    text(xs[0], ty + 24, "Your PC", 14, 800, BLUE, "middle")
    station(xs[1], ty + 6, "Home router@@short", ROUTER, w=84, h=56, label_size=14)
    station(xs[2], ty + 6, "Provider's router", WAN, w=84, h=56, label_size=14)
    rect(xs[3] - 34, ty - 66, 68, 66, "#fff", ORANGE, 2.5, 10)
    server(xs[3], ty - 12, ORANGE, 1.15)
    text(xs[3], ty + 24, "Server", 14, 800, ORANGE, "middle")
    wagon(1080, ty, ROUTER, "Packet", 76, 28, label_size=11)
    # IP bar
    yb = 846
    rect(xs[0] - 30, yb, xs[3] - xs[0] + 60, 34, TAG, TAG_S, 1.5, 8)
    text((xs[0] + xs[3]) / 2, yb + 22, "Destination IP 203.0.113.10 — stays the same from start to finish", 14.5, 800, "#78350f", "middle")
    # MAC per hop
    macs = [("MAC: PC → router", 0), ("MAC: router → provider", 1), ("MAC: … → server", 2)]
    for t, k in macs:
        x1, x2 = xs[k] + 8, xs[k + 1] - 8
        rect(x1, yb + 44, x2 - x1, 34, LAN_L, LAN, 1.5, 8)
        text((x1 + x2) / 2, yb + 66, t, 13.5, 800, "#166534", "middle")
    text((xs[0] + xs[3]) / 2, yb + 104, "The MAC waybill is replaced on every section", 14.5, 800, LAN, "middle")
    para(X + 26, 1000, "Note: at home, NAT swaps the source IP on the way out (Part 5). The destination IP does not change.", 900, 13.5, 500, MUTED)
    footer(7, "TCP/IP was defined by the IETF (RFC 1122) and is the basis of the whole Internet")
    end(path)
