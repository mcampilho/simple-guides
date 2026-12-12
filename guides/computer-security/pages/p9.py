"""Part 9: the TLS handshake."""
from core import *
from illustrations import *
from ..local import *

YEL, RED_, BLU = "#facc15", "#dc2626", "#2563eb"
ORA, GRN, BRW = "#f97316", "#16a34a", "#7c4a1e"


def pot(cx, cy, color, s=1.0, label=None):
    """Paint tin."""
    w, h = 44 * s, 40 * s
    x, y = cx - w / 2, cy - h / 2
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{5*s:.1f}" fill="{color}"/>')
    a(f'<ellipse cx="{cx:.1f}" cy="{y:.1f}" rx="{w/2:.1f}" ry="{7*s:.1f}" fill="{shade(color, .2)}"/>')
    a(f'<path d="M{x+4*s:.1f},{y:.1f} Q{cx:.1f},{y-26*s:.1f} {x+w-4*s:.1f},{y:.1f}" fill="none" stroke="#64748b" stroke-width="{2*s:.1f}"/>')
    if label:
        text(cx, cy + h / 2 + 18, label, 12.5, 700, MUTED, "middle")


def msg_box(x, y, w, h, color, title, body, n):
    rect(x, y, w, h, tint(color, .92), color, 1.8, 14)
    badge(x - 2, y + 4, n, color, 17, 17)
    yy = para(x + 30, y + 30, title, w - 50, 16, 800, shade(color, .2), 1.25)
    para(x + 30, yy + 4, body, w - 50, 14, 400, INK, 1.38)


def build(path):
    begin()
    header(9, "The TLS handshake", "What happens in the milliseconds before the padlock appears in the browser", TLS)

    # sequence diagram
    card(40, 160, 1120, 860, TLS)
    text(68, 200, "Client and server agree on a new lock", 19, 800, TLS)
    cxl, cxr = 210, 990
    laptop(cxl, 292, TLS, 3.0)
    text(cxl, 334, "Your browser", 15, 800, INK, "middle")
    shop(cxr, 306, 170, 100, TLS, sign="bank.co.uk", sign_size=15)
    text(cxr, 334, "The bank's server", 15, 800, INK, "middle")
    for cx in (cxl, cxr):
        a(f'<line x1="{cx}" y1="350" x2="{cx}" y2="1000" stroke="#cbd5e1" stroke-width="3" stroke-dasharray="2 8" stroke-linecap="round"/>')

    msg_box(300, 362, 600, 104, TLS, "“Hello! I know these locks”",
            "The browser says which versions and ciphers it can use and sends its half of the secret mix straight away.", 1)
    line(cxl, 482, cxr - 6, 482, TLS, 2.6, arrow=True)
    msg_box(290, 500, 640, 126, TLS, "“Hello! Let's use this one. Here is my licence”",
            "The server picks the lock and sends its certificate (part 5), its half of the mix and a signature made with the private key (part 4).", 2)
    line(cxr, 642, cxl + 6, 642, TLS, 2.6, arrow=True)
    msg_box(80, 664, 520, 126, CERT, "The browser checks the licence",
            "Right name? In date? A chain up to a trusted root? Does the signature match the certificate's public key?", 3)
    rect(140, 810, 920, 82, tint(ASYM, .9), ASYM, 1.8, 14)
    badge(138, 814, 4, ASYM, 17, 17)
    para(170, 840, "Each side adds its secret part to the half it received: both reach the same key, which never crossed the network.", 870, 15, 700, shade(ASYM, .2), 1.35)
    # encrypted conversation
    a(f'<rect x="{cxl}" y="928" width="{cxr-cxl}" height="44" rx="22" fill="{SYM}"/>')
    badge(cxl - 30, 932, 5, SYM, 17, 17)
    padlock(cxl + 50, 954, 0.55, "#ffffff")
    text((cxl + cxr) / 2 + 20, 957, "Conversation encrypted with that symmetric key (part 2)", 16, 800, "#fff", "middle")

    # paint mixing
    x = 1180
    card(x, 160, 700, 500, ASYM)
    text(x + 28, 200, "The paint-mixing trick", 19, 800, ASYM)
    para(x + 28, 228, "How to agree a secret in plain sight (the Diffie-Hellman method). Mixing paint is easy; separating it again is impossible.", 644, 14.5, 400, INK, 1.4)
    cA, cM, cB = x + 130, x + 350, x + 570
    text(cA, 318, "Ana", 16, 800, RED_, "middle")
    text(cM, 318, "IN PLAIN SIGHT", 12.5, 800, MUTED, "middle", extra='letter-spacing="1.5"')
    text(cB, 318, "Bruno", 16, 800, BLU, "middle")
    # row 1
    pot(cM, 372, YEL, 1.0, "shared colour")
    pot(cA - 30, 372, RED_, 0.9)
    pot(cA + 30, 372, YEL, 0.9)
    pot(cB - 30, 372, YEL, 0.9)
    pot(cB + 30, 372, BLU, 0.9)
    text(cA, 410, "+ own secret colour", 12.5, 700, MUTED, "middle")
    text(cB, 410, "+ own secret colour", 12.5, 700, MUTED, "middle")
    # row 2: they swap
    pot(cA, 468, ORA, 1.0)
    pot(cB, 468, GRN, 1.0)
    line(cA + 34, 462, cB - 36, 490, MUTED, 2, arrow=True)
    line(cB - 34, 462, cA + 36, 490, MUTED, 2, arrow=True)
    text(cM, 456, "they swap mixes", 13, 700, MUTED, "middle")
    # row 3: result
    pot(cA - 30, 548, GRN, 0.9)
    pot(cA + 30, 548, RED_, 0.9)
    pot(cB - 30, 548, ORA, 0.9)
    pot(cB + 30, 548, BLU, 0.9)
    text(cA + 80, 556, "=", 22, 800, INK, "middle", raw=True)
    text(cB - 80, 556, "=", 22, 800, INK, "middle", raw=True)
    pot(cA + 125, 548, BRW, 1.0)
    pot(cB - 125, 548, BRW, 1.0)
    text(cM, 556, "the same colour!", 15, 800, shade(ASYM, .2), "middle")
    para(x + 28, 614, "A spy sees the yellow, the orange and the green, but cannot get to the brown.", 644, 14, 700, MUTED, 1.35)

    # final cards
    info(x, 680, 340, 340, TLS, "Fast",
         "In the current version (TLS 1.3) a single round trip is enough before the encrypted conversation starts. On later visits, sometimes not even that.", 14.5)
    info(x + 360, 680, 340, 340, TLS, "Forward secrecy",
         "Each connection uses a fresh mix, thrown away afterwards. If the server's private key is ever stolen, old conversations stay locked.", 14.5)
    # illustration: a round trip
    laptop(x + 70, 930, TLS, 1.8)
    shop(x + 270, 948, 80, 64, TLS)
    a(f'<path d="M{x+110},{900} Q{x+170},{860} {x+228},{900}" fill="none" stroke="{TLS}" stroke-width="2.6" marker-end="url(#ah-{TLS[1:]})"/>')
    a(f'<path d="M{x+228},{960} Q{x+170},{1000} {x+112},{960}" fill="none" stroke="{TLS}" stroke-width="2.6" marker-end="url(#ah-{TLS[1:]})"/>')
    # illustration: one key per connection
    xx = x + 360
    for i, (c, lab) in enumerate(((AMBER, "yesterday"), (SYM, "earlier"), (ASYM, "now"))):
        kx = xx + 70 + i * 100
        key(kx - 22, 920, 0.95, c)
        text(kx, 970, lab, 13, 700, MUTED, "middle")
        if i < 2:
            a(f'<line x1="{kx-34}" y1="902" x2="{kx+30}" y2="940" stroke="{ATTACK}" stroke-width="3" opacity="0.7"/>')
    footer(9, "TLS (Transport Layer Security) is the “S” in HTTPS, FTPS and many other secure protocols (part 10). Specification: RFC 8446.")
    end(path)
