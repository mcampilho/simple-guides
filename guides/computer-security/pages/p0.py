"""Cover."""
from core import *
from core.layout import GUIDE
from illustrations import *
from ..local import *

PARTS = [(1, "The house", "What we want to protect", SLATE),
         (2, "Locks", "Symmetric encryption", SYM),
         (3, "Letterbox", "Public and private keys", ASYM),
         (4, "Seals", "Digital signatures", SIGN),
         (5, "Licences", "Certificates", CERT),
         (6, "Numbered seals", "Hashes: CRC, SHA-256, BLAKE3", HASH),
         (7, "Moulds", "Storing passwords", VIOLET),
         (8, "Reception", "Authentication and authorisation", AUTH),
         (9, "Handshake", "How TLS works", TLS),
         (10, "Numbered doors", "HTTP/HTTPS, FTP/SFTP, SSH", TURQUOISE),
         (11, "Attacks", "Phishing, ransomware and more", ATTACK),
         (12, "Good habits", "The safe-house checklist and sources", SAFE)]
KEY = [("Encrypt", "lock with a key", SYM), ("Sign", "seal with wax", SIGN),
       ("Hash", "numbered seal", HASH), ("Certificate", "licence on the wall", CERT)]


def build(path):
    begin()
    a(f'<circle cx="1780" cy="110" r="250" fill="{TLS}" fill-opacity="0.05"/>')
    a(f'<circle cx="1590" cy="-40" r="190" fill="{SAFE}" fill-opacity="0.06"/>')
    title = T(GUIDE["name"]).split(" · ")[0]
    text(64, 96, "ILLUSTRATED GUIDE", 16, 800, TLS, extra='letter-spacing="3"')
    text(60, 190, title, 88, 800, INK, raw=True)
    text(64, 240, "Encryption, keys, certificates and hashes explained with houses, doors and locks", 27, 500, MUTED)

    # street
    scene(40, 276, 1840, 290)
    dwelling(220, 524, 170, 120, BROWN, lock=SYM)
    mailbox(400, 470, 1.0, ASYM, letter=True)
    shop(640, 524, 230, 150, TLS, sign="bank.co.uk", sign_size=17, lock=SAFE)
    permit(590, 436, 54, 40, CERT)
    person(820, 524, 1.1, AUTH)
    id_card(868, 466, 0.6, AUTH)
    a(f'<rect x="960" y="324" width="300" height="200" rx="8" fill="#fff" stroke="#94a3b8" stroke-width="3"/>')
    for i, (n, ok) in enumerate(((80, False), (443, True), (22, True))):
        door(990 + i * 92, 410, 56, 114, WOOD, open=not ok, number=n, lock=SAFE if ok else None)
    envelope(1350, 420, 90, 62, "#fff", SLATE, seal=SIGN)
    key(1460, 470, 1.4, AMBER)
    key(1460, 500, 1.4, AMBER)
    padlock(1620, 440, 1.5, SYM)
    wax_seal(1740, 420, 34, SIGN, "B")
    key_card(1760, 500, 0.9, AUTH)

    # index
    text(64, 600, "IN THIS GUIDE", 15, 800, MUTED, extra='letter-spacing="2"')
    n, g = 6, 14
    cw = (1840 - (n - 1) * g) / n
    for i, (k, t, d, c) in enumerate(PARTS):
        x, y = 40 + (i % n) * (cw + g), 616 + (i // n) * 132
        card(x, y, cw, 120, c, band=8)
        badge(x + 36, y + 42, k, c, 19, 19)
        text(x + 66, y + 49, t, 17, 800, INK)
        para(x + 20, y + 86, d, cw - 34, 14, 500, MUTED)
    rect(40, 890, 1840, 120, "#fff", LINE, 2, 18)
    text(68, 928, "The main idea", 20, 800, INK)
    for i, (k, v, c) in enumerate(KEY):
        x = 68 + i * 455
        y = 978
        wk = tw(k, 15, 800) + 26
        rect(x, y - 21, wk, 30, c, None, 0, 15)
        text(x + wk / 2, y - 1, k, 15, 800, "#fff", "middle")
        text(x + wk + 10, y - 1, "= " + T(v), 15.5, 600, INK, raw=True)
    end(path)
