"""Part 4: stamps and digital signatures."""
from core import *
from illustrations import *
from ..local import *


def doc(cx, cy, w, h, color=SLATE, lines=5, seal=None, broken=False, text_line=None):
    x, y = cx - w / 2, cy - h / 2
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" fill="#fff" stroke="{tint(color, .3)}" stroke-width="2"/>')
    for i in range(lines):
        ww = w * (0.72 if i % 3 else 0.55)
        a(f'<rect x="{x+w*0.12:.1f}" y="{y+h*(0.14+0.11*i):.1f}" width="{ww:.1f}" height="{max(h*0.035, 3):.1f}" rx="2" fill="#cbd5e1"/>')
    if seal:
        wax_seal(x + w * 0.74, y + h * 0.8, min(w, h) * 0.14, seal, "B")
        if broken:
            sx, sy, r = x + w * 0.74, y + h * 0.8, min(w, h) * 0.14
            a(f'<path d="M{sx-r:.1f},{sy-r*0.2:.1f} L{sx-r*0.2:.1f},{sy+r*0.1:.1f} L{sx+r*0.1:.1f},{sy-r*0.4:.1f} L{sx+r:.1f},{sy+r*0.3:.1f}" fill="none" stroke="#fff" stroke-width="3"/>')


def build(path):
    begin()
    header(4, "Seals and digital signatures", "Proving who wrote a message and that nobody changed it on the way", SIGN)
    scene(40, 160, 1840, 380, ground=False)
    # 1. the owner seals
    person(190, 470, 1.1, VIOLET)
    text(190, 498, "Bruno", 16, 800, VIOLET, "middle")
    doc(350, 380, 130, 170, seal=SIGN)
    a(f'<rect x="248" y="398" width="16" height="44" rx="5" fill="{shade(SIGN, .35)}"/>')
    wax_seal(256, 452, 18, SIGN, "B")
    text(350, 500, "seals with the signet only he has", 14, 700, shade(SIGN, .2), "middle")
    # 2. the public pattern
    x = 640
    rect(x, 210, 330, 270, "#fff", SIGN, 2, 16)
    text(x + 165, 244, "THE SIGNET'S PUBLIC PATTERN", 12.5, 800, shade(SIGN, .2), "middle", extra='letter-spacing="1.2"')
    wax_seal(x + 165, 330, 52, tint(SIGN, .2), "B")
    para(x + 30, 410, "On display for all: anyone can compare the seal with this pattern.", 270, 13.5, 600, INK, 1.35)
    # 3. check: intact vs altered
    for i, (ok, t, c) in enumerate(((True, "The seal matches and is intact: it was Bruno and nothing changed.", SAFE),
                                    (False, "Someone tampered with the letter: the seal broke. Don't trust it.", ATTACK))):
        cx = 1210 + i * 420
        doc(cx, 340, 120, 160, seal=SIGN, broken=not ok)
        if not ok:
            a(f'<rect x="{cx-40}" y="{300}" width="70" height="12" rx="3" fill="{tint(ATTACK, .5)}"/>')
        mark = "✓" if ok else "✗"
        a(f'<circle cx="{cx+70}" cy="270" r="22" fill="{c}"/>')
        text(cx + 70, 279, mark, 24, 900, "#fff", "middle", raw=True)
        rect(cx - 160, 440, 320, 70, tint(c, .9), None, 0, 12)
        para(cx - 144, 466, t, 290, 14, 700, shade(c, .2), 1.35)
    line(520, 380, 620, 380, MUTED, 2, "6 6", arrow=True)
    line(990, 380, 1120, 380, MUTED, 2, "6 6", arrow=True)
    # on the computer
    y = 560
    card(40, y, 1240, 460, SIGN)
    text(68, y + 40, "On the computer: sign and verify", 19, 800, SIGN)
    # sign
    section(68, y + 84, "SIGN", shade(SIGN, .2))
    boxes = [("Document", SLATE), ("Digest (hash)", HASH), ("Sealed with the private key", ATTACK), ("Signature", SIGN)]
    bx = 68
    for i, (t, c) in enumerate(boxes):
        wk = 250
        rect(bx, y + 100, wk, 70, tint(c, .9), c, 1.8, 12)
        clabel(bx + wk / 2, y + 100, 70, t, wk - 30, 15, shade(c, .2))
        if i < 3:
            text(bx + wk + 16, y + 143, "→", 22, 800, MUTED, "middle", raw=True)
        bx += wk + 32
    # verify
    section(68, y + 214, "VERIFY", shade(SIGN, .2))
    rows = [("Document received", SLATE, "Digest computed now", HASH),
            ("Signature received", SIGN, "Checked with the public key", ASYM)]
    for i, (t1, c1, t2, c2) in enumerate(rows):
        yy = y + 230 + i * 84
        rect(68, yy, 250, 66, tint(c1, .9), c1, 1.8, 12)
        clabel(193, yy, 66, t1, 220, 15, shade(c1, .2))
        text(334, yy + 42, "→", 22, 800, MUTED, "middle", raw=True)
        rect(350, yy, 300, 66, tint(c2, .9), c2, 1.8, 12)
        clabel(500, yy, 66, t2, 270, 15, shade(c2, .2))
    a(f'<path d="M650,{y+263} C700,{y+263} 700,{y+300} 730,{y+300}" fill="none" stroke="{MUTED}" stroke-width="2"/>')
    a(f'<path d="M650,{y+347} C700,{y+347} 700,{y+310} 730,{y+310}" fill="none" stroke="{MUTED}" stroke-width="2"/>')
    rect(730, y + 270, 220, 70, "#fff", INK, 1.8, 12)
    text(840, y + 312, "Do they match?", 17, 800, INK, "middle")
    for k, (t, c) in enumerate((("Yes: valid signature", SAFE), ("No: reject", ATTACK))):
        yy = y + 250 + k * 64
        line(950, y + 305, 980, yy + 24, MUTED, 2)
        rect(980, yy, 270, 48, tint(c, .88), c, 1.6, 12)
        text(1115, yy + 30, t, 14.5, 800, shade(c, .2), "middle")
    para(68, y + 420, "A signature only fits that document: changing a comma gives a different digest and verification fails.", 1180, 14, 600, MUTED, 1.35)
    # cards
    x = 1300
    info(x, y, 580, 230, SIGN, "Where it is used",
         "Signing PDFs with an electronic ID card or a mobile signature; software updates (your phone only installs those signed by the maker); websites' certificates (part 5).", 14.5)
    id_card(x + 110, y + 170, 0.9, SIGN)
    phone(x + 230, y + 170, SIGN, 1.6)
    permit(x + 340, y + 170, 80, 60, CERT)
    info(x, y + 250, 580, 210, ATTACK, "Look after the private key",
         "Whoever steals the signet can seal letters in the owner's name, and the seal looks perfect. That is why private keys live in protected chips, like the one in a card or phone.", 14.5)
    person(x + 470, y + 440, 0.8, ATTACK, hat="#1e293b")
    wax_seal(x + 520, y + 384, 18, SIGN, "B")
    footer(4, "The digital signature is made over the document's digest (hash): it is faster and just as secure.")
    end(path)
