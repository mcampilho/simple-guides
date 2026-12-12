from core import *
from illustrations import *
from ..local import *

STEPS = [
    (1, "Joining the network", "DHCP", LAN, "The address desk",
     [("PC", "I'm here! I need an address."), ("Router", "Take 192.168.1.23. The way out is 192.168.1.1.")],
     "Happens when you connect Wi-Fi or a cable, not on every click."),
    (2, "Asking for the address", "DNS · port 53", ORANGE, "Information desk",
     [("PC", "What is the address of www.example.com?"), ("DNS", "It's 203.0.113.10.")],
     "The answer is kept (cached) for a while."),
    (3, "Finding the next station", "ARP", SWITCH, "Waybill for the 1st section",
     [("PC", "Who has 192.168.1.1?"), ("Router", "Me: MAC 3C:22:FB:…")],
     "The destination is on another network, so everything goes to the router first."),
    (4, "Booking and sealing", "TCP + TLS · port 443", BLUE, "Booking confirmed, cargo sealed",
     [("PC", "SYN: may I send?"), ("Server", "SYN-ACK: go ahead."), ("PC", "ACK: agreed. Now TLS: encrypt.")],
     "The padlock in the browser shows the connection is encrypted (TLS)."),
    (5, "The journey", "IP · routers · NAT", WAN, "Station by station to the destination",
     None, "The tracert / traceroute command shows the stations along the route."),
    (6, "The reply", "HTTP", PINK, "The return train with the cargo",
     [("PC", "GET /: give me the page."), ("Server", "200 OK: here it is.")],
     "The browser builds the page and fetches images and styles in more journeys."),
]
TRIP = ["The home router swaps the source IP (NAT)", "Each router reads the destination IP and picks the next section",
        "Each section gets a new MAC waybill"]
REPLY = ["The page comes in many carriages, sometimes by different routes", "TCP puts them in order and asks for any missing ones"]


LAYER = {1: ("Application", "#db2777"), 2: ("Application", "#db2777"), 3: ("Network access", "#16a34a"),
         4: ("Transport (+ TLS)", "#2563eb"), 5: ("Internet", "#0e7490"), 6: ("Application", "#db2777")}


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
    train_facing_right(xfront, ty, color, n, s, (BLUE, ORANGE, LAN), "Packet")


def build(path):
    begin()
    header(8, "The journey of a click", "What happens, step by step, when you open a website in your browser", PINK)
    rect(1290, 40, 590, 86, PINK_L, PINK, 2, 16)
    text(1314, 74, "All of this usually takes", 17, 700, INK)
    text(1314, 100, "less than a second.", 17, 800, PINK)

    # ------------------------------------------------ path
    card(40, 152, 1840, 296)
    up, dn = 296, 360
    XS = {"pc": 120, "casa": 560, "op": 960, "net": 1360, "srv": 1770}
    track([(XS["pc"] + 40, up), (XS["srv"] - 46, up)], SWITCH, 0.8)
    track([(XS["pc"] + 40, dn), (XS["srv"] - 46, dn)], SWITCH, 0.8)
    text(XS["pc"] + 60, up - 30, "outbound →", 13, 800, MUTED)
    text(XS["pc"] + 60, dn + 34, "← return", 13, 800, MUTED)
    # TCP/TLS arc
    a(f'<path d="M{XS["pc"]},{up-50} Q{(XS["pc"]+XS["srv"])/2},{120} {XS["srv"]},{up-50}" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="8 6"/>')
    pill((XS["pc"] + XS["srv"]) / 2, 192, "TCP + TLS connection from PC to server", BLUE, size=13, cw=330)
    # PC and server
    rect(XS["pc"] - 50, up - 50, 100, 120, "#fff", BLUE, 2.5, 12)
    pc(XS["pc"], up + 20, BLUE, 1.7)
    text(XS["pc"], dn + 50, "Your PC", 15, 800, BLUE, "middle")
    rect(XS["srv"] - 50, up - 50, 100, 120, "#fff", ORANGE, 2.5, 12)
    server(XS["srv"], up + 40, ORANGE, 1.5)
    text(XS["srv"], dn + 50, "Website server", 15, 800, ORANGE, "middle")
    # intermediate stations
    for k, lab, c in [("casa", "Home router@@short", ROUTER), ("op", "Provider's router", WAN), ("net", "Internet routers", WAN)]:
        x = XS[k]
        rect(x - 44, up - 34, 88, dn - up + 68, "#fff", c, 3, 14)
        router_icon(x, (up + dn) / 2, c, 22)
        text(x, dn + 58, lab, 14.5, 800, c, "middle")
    pill(XS["casa"], up - 50, "DHCP · NAT", ROUTER, size=12, cw=110)
    # DNS
    line(XS["op"] + 44, dn + 8, XS["op"] + 120, dn + 40, ORANGE, 2.5, "5 4")
    rect(XS["op"] + 120, dn + 12, 150, 56, "#fff", ORANGE, 2, 10)
    server(XS["op"] + 148, dn + 58, ORANGE, 0.9, 3)
    text(XS["op"] + 172, dn + 37, "Server", 13, 800, ORANGE)
    text(XS["op"] + 172, dn + 55, "DNS", 13, 800, ORANGE)
    # trains
    train_right(XS["op"] - 58, up, ROUTER, 2, 0.62)
    loco_detailed(XS["net"] + 62, dn, PINK, 0.62)
    for i in range(2):
        wagon(XS["net"] + 62 + 112 + i * 90, dn, PINK, "Page", 80, 28, label_size=11)
    # numbered markers
    marks = [(1, XS["casa"] + 64, up - 50), (2, XS["op"] + 290, dn + 40), (3, (XS["pc"] + XS["casa"]) / 2 + 40, up - 40),
             (4, (XS["pc"] + XS["srv"]) / 2 - 190, 192), (5, XS["net"] + 70, up - 46), (6, XS["srv"] - 120, dn + 40)]
    for n, mx, my in marks:
        c = STEPS[n - 1][3]
        a(f'<circle cx="{mx}" cy="{my}" r="17" fill="{c}" stroke="#fff" stroke-width="3"/>')
        text(mx, my + 6, str(n), 16, 800, "#fff", "middle")

    # ------------------------------------------------ step cards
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
        text(x + 20, y + 452, "TCP/IP layer:", 13, 800, MUTED)
        lw = tw(lay, 13, 800) + 22
        rect(x + 128, y + 434, lw, 26, lc, None, 0, 13, op=0.14)
        text(x + 128 + lw / 2, y + 452, lay, 13, 800, lc, "middle")
        line(x + 20, y + 476, x + cw - 20, y + 476, LINE, 1.5)
        para(x + 20, y + 504, note, cw - 40, 13.5, 500, MUTED)
    footer(8, "Steps 1 to 3 only repeat when needed; steps 4 to 6 happen on every visit to a website")
    end(path)
