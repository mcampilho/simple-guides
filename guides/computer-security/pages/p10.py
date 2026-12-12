"""Part 10: protocols with and without a lock."""
from core import *
from illustrations import *
from ..local import *
from core.svg import real_width


def proto(x, y, w, h, name, port, body, ok):
    c = SAFE if ok else ATTACK
    rect(x, y, w, h, tint(c, .93), tint(c, .5), 1.6, 14)
    if ok:
        padlock(x + 30, y + 34, 0.5, c)
    else:
        a(f'<g opacity="0.9">')
        padlock(x + 30, y + 34, 0.5, c, open=True)
        a('</g>')
    text(x + 58, y + 40, name, 19, 900, shade(c, .2), raw=True)
    pw = real_width(name, 19, 900)
    lab = T("port") + f" {port}"
    a(f'<rect x="{x+66+pw:.1f}" y="{y+22}" width="{real_width(lab, 13, 800)+20:.1f}" height="24" rx="12" fill="#fff" stroke="{tint(c, .4)}" stroke-width="1.4"/>')
    text(x + 76 + pw, y + 39, lab, 13, 800, shade(c, .2), raw=True)
    para(x + 20, y + 74, body, w - 40, 14, 400, INK, 1.38)


def build(path):
    begin()
    header(10, "Protocols with and without a lock", "HTTP and HTTPS, FTP, FTPS and SFTP, Telnet and SSH: the difference is the lock", TLS)
    scene(40, 160, 1840, 320)
    para(70, 204, "A server's address is like a building's street address; the port is the door number inside. Each service answers at a well-known door.", 560, 15.5, 600, INK, 1.42)
    para(70, 330, "Without a lock, anyone on the way can read and change everything, passwords included. With a lock, they only see that there's a conversation.", 560, 15, 700, shade(TLS, .2), 1.42)
    bx, bw = 700, 1150
    a(f'<rect x="{bx}" y="200" width="{bw}" height="240" rx="8" fill="#fff" stroke="#94a3b8" stroke-width="3"/>')
    a(f'<rect x="{bx-10}" y="190" width="{bw+20}" height="18" rx="6" fill="#94a3b8"/>')
    doors = [(80, "HTTP", False), (443, "HTTPS", True), (21, "FTP", False), (22, "SSH · SFTP", True), (23, "Telnet", False)]
    for i, (n, name, ok) in enumerate(doors):
        dx = bx + 70 + i * 220
        c = SAFE if ok else ATTACK
        door(dx, 270, 84, 168, WOOD, open=not ok, number=n, lock=SAFE if ok else None)
        text(dx + 42, 470, name, 15, 800, shade(c, .2), "middle", raw=True)
        if not ok:
            envelope(dx + 130, 330, 44, 30, "#fff", tint(ATTACK, .3))
            a(f'<circle cx="{dx+150}" cy="378" r="11" fill="{tint(ATTACK, .45)}"/>')
            a(f'<path d="M{dx+136},{410} Q{dx+150},{388} {dx+164},{410} Z" fill="{tint(ATTACK, .45)}"/>')

    # table
    y = 500
    card(40, y, 1840, 520, TLS)
    text(68, y + 40, "The most common pairs", 19, 800, TLS)
    text(560, y + 40, "WITHOUT A LOCK", 13, 800, shade(ATTACK, .2), "middle", extra='letter-spacing="1.5"')
    text(1365, y + 40, "WITH A LOCK", 13, 800, shade(SAFE, .2), "middle", extra='letter-spacing="1.5"')
    rows = [
        ("Web pages", [("HTTP", 80, "Pages and whatever you type into forms travel in plain view.", False)],
         [("HTTPS", 443, "The same HTTP, but inside a TLS connection (part 9). It's the browser padlock. Today it's the norm: browsers warn when a site doesn't use it.", True)]),
        ("Files", [("FTP", 21, "Files and the password travel in the clear. Still found on old hosting: avoid.", False)],
         [("FTPS", "21 · 990", "Good old FTP with TLS on top, as in HTTPS; the server presents a certificate.", True),
          ("SFTP", 22, "Despite the name, it isn't FTP: it's a different protocol that runs inside SSH.", True)]),
        ("Remote terminal", [("Telnet", 23, "Every command and the password go in the clear. Today it survives only on old equipment.", False)],
         [("SSH", 22, "Encrypted terminal; you log in with a password or a key pair (part 3). On first connection it shows the server's “fingerprint”: worth confirming.", True)]),
    ]
    for i, (cat, bad, good) in enumerate(rows):
        ry = y + 62 + i * 148
        text(68, ry + 72, cat, 17, 800, INK)
        x = 250
        for nm, pt, body, ok in bad:
            proto(x, ry, 560, 134, nm, pt, body, ok)
        text(838, ry + 76, "→", 26, 800, MUTED, "middle", raw=True)
        gw = (1850 - 870 - 16 * (len(good) - 1)) / len(good)
        for k, (nm, pt, body, ok) in enumerate(good):
            proto(870 + k * (gw + 16), ry, gw, 134, nm, pt, body, ok)

    footer(10, "Others with a lock: email over TLS (IMAPS 993, SMTPS 465), DNS over HTTPS and VPNs. The port number is a convention; what protects you is the encryption.")
    end(path)
