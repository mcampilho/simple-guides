"""Part 2: symmetric cryptography (the same key locks and unlocks)."""
from core import *
from illustrations import *
from ..local import *


def build(path):
    begin()
    header(2, "Symmetric locks", "The same key locks and unlocks: fast and safe, as long as only the right people have a copy", SYM)
    scene(40, 160, 1840, 400)
    # Ana and Bruno
    dwelling(250, 518, 200, 150, "#b45309")
    person(410, 518, 1.0, BLUE)
    key(410, 420, 0.9, SYM)
    text(410, 395, "Ana", 17, 800, BLUE, "middle")
    dwelling(1670, 518, 200, 150, "#0f766e")
    person(1510, 518, 1.0, VIOLET)
    key(1470, 420, 0.9, SYM)
    text(1510, 395, "Bruno", 17, 800, VIOLET, "middle")
    # courier with the box
    line(470, 470, 1440, 470, MUTED, 2, "8 8")
    chest(960, 452, 1.1, "#92400e", SYM)
    person(870, 518, 0.9, SLATE)
    text(960, 518 + 28, "the box travels locked", 14, 700, MUTED, "middle")
    # intruder
    person(1110, 330, 0.85, ATTACK, hat="#1e293b")
    rect(1150, 230, 330, 64, "#fff", ATTACK, 1.8, 14)
    para(1166, 256, "Sees the box go by but can't open it without the key.", 300, 13.5, 700, shade(ATTACK, .15), 1.3)
    rect(80, 190, 480, 80, "#fff", SYM, 1.8, 14)
    para(100, 220, "Ana and Bruno have copies of the same key. She locks the box; he opens it with his copy.", 520, 15, 600, INK, 1.4)
    # on the computer
    y = 580
    card(40, y, 900, 440, SYM)
    text(68, y + 40, "On the computer: encrypt and decrypt", 19, 800, SYM)
    msg = T("Hi Bruno, the code is 4721")
    ct = AES_DEMO.get(msg, AES_DEMO["Hi Bruno, the code is 4721"])  # fallback: the English message
    rows = [("MESSAGE", msg, False, INK), ("ENCRYPTED WITH THE KEY", ct[:44] + "…", True, SYM), ("DECRYPTED WITH THE SAME KEY", msg, False, INK)]
    yy = y + 80
    for i, (lab, val, is_hex, col) in enumerate(rows):
        rect(68, yy, 844, 72, tint(SYM, .92) if is_hex else "#f8fafc", tint(SYM, .5), 1.6, 12)
        text(88, yy + 26, lab, 12, 800, shade(SYM, .2), extra='letter-spacing="1.2"')
        if is_hex:
            mono(88, yy + 54, val, 17, shade(SYM, .3))
        else:
            text(88, yy + 54, val, 18, 700, INK, raw=True)
        if i < 2:
            key(470, yy + 92, 0.55, SYM, angle=90)
            text(500, yy + 97, "AES" if i == 0 else "AES", 13, 800, SYM, raw=True)
        yy += 114
    para(68, y + 412, "A real example with AES, the most widely used symmetric algorithm. Without the key, the ciphertext looks like noise.", 844, 13, 500, MUTED, 1.35)
    # cards
    x = 960
    info(x, y, 450, 210, SYM, "Fast and used everywhere",
         "It encrypts laptop and phone storage, home Wi-Fi and, once the key is agreed, almost all communication on the internet.", 14.5)
    laptop(x + 80, y + 166, SYM, 1.5)
    phone(x + 190, y + 166, SYM, 1.5)
    wifi(x + 290, y + 186, SYM, 1.4)
    info(x + 470, y, 450, 210, SYM, "The secret is in the key",
         "The design of AES is public and has been studied by thousands of experts. Security comes only from nobody knowing the key.", 14.5)
    for k, (t, c) in enumerate((("design: public", SAFE), ("key: secret", ATTACK))):
        wk = tw(T(t), 14, 800) + 28
        xx = x + 498 + k * 200
        rect(xx, y + 150, wk, 32, tint(c, .88), c, 1.6, 16)
        text(xx + wk / 2, y + 171, t, 14, 800, shade(c, .2), "middle")
    card(x, y + 230, 920, 210, ATTACK)
    text(x + 28, y + 268, "The problem: how to hand over the copy of the key?", 19, 800, ATTACK)
    para(x + 28, y + 296, "If Ana sends the copy with the same courier, whoever intercepts it can open every box. On the internet we talk to sites we have never met: there is no way to swap keys in person. The solution is in the next part.", 600, 14.5, 400, INK, 1.42)
    key(x + 760, y + 340, 1.3, SYM)
    a(f'<line x1="{x+720}" y1="{y+300}" x2="{x+850}" y2="{y+390}" stroke="{ATTACK}" stroke-width="6" stroke-linecap="round"/>')
    a(f'<line x1="{x+850}" y1="{y+300}" x2="{x+720}" y2="{y+390}" stroke="{ATTACK}" stroke-width="6" stroke-linecap="round"/>')
    footer(2, "There are so many possible keys that trying them all would take far longer than the age of the Universe.")
    end(path)
