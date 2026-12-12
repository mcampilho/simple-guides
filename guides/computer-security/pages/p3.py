"""Part 3: public and private keys (the mailbox)."""
from core import *
from illustrations import *
from ..local import *


def build(path):
    begin()
    header(3, "The letterbox: public and private keys", "A slot where anyone can post letters, and a key that only the owner has", ASYM)
    scene(40, 160, 1100, 520)
    dwelling(1000, 638, 230, 190, "#0f766e")
    # mailbox on a post
    a(f'<rect x="652" y="560" width="12" height="78" fill="#64748b"/>')
    mailbox(658, 500, 1.15, ASYM, letter=True)
    person(800, 638, 1.05, VIOLET)
    key(800, 540, 0.8, ATTACK, angle=-20)
    text(800, 506, "Bruno", 16, 800, VIOLET, "middle")
    for i, (px, c) in enumerate(((220, BLUE), (330, GREEN), (440, AMBER))):
        person(px, 638, 0.85, c)
        envelope(px + 24, 560, 40, 26, "#fff")
    line(470, 560, 600, 470, MUTED, 2, "6 6", arrow=True)
    # balloons
    rect(70, 190, 470, 110, "#fff", ASYM, 1.8, 14)
    text(92, 222, "Slot = public key", 17, 800, ASYM)
    para(92, 248, "Anyone can use it to post a letter. It can be on display by the door, for all to see.", 430, 14, 500, INK, 1.38)
    rect(600, 190, 500, 110, "#fff", ATTACK, 1.8, 14)
    text(622, 222, "Box key = private key", 17, 800, shade(ATTACK, .1))
    para(622, 248, "Only Bruno has it. No one else can take the letters out, not even whoever posted them.", 460, 14, 500, INK, 1.38)
    # alongside: the key pair
    x = 1160
    card(x, 160, 720, 520, ASYM)
    text(x + 28, 200, "On the computer: a key pair", 19, 800, ASYM)
    yy = para(x + 28, 230, "The two keys are created together, by maths, and work as a pair: what one locks, only the other opens.", 664, 14.5, 400, INK, 1.42)
    for i, (t, sub, c, ic) in enumerate((("Public key", "Share it freely: it goes in the site's certificate or in your profile.", ASYM, "slot"),
                                         ("Private key", "It never leaves your device or the server. Whoever has it can pass themselves off as you.", ATTACK, "key"))):
        by = yy + 20 + i * 120
        rect(x + 28, by, 664, 104, tint(c, .9), None, 0, 12)
        if ic == "slot":
            mailbox(x + 80, by + 52, 0.55, c)
        else:
            key(x + 66, by + 52, 1.0, c)
        text(x + 140, by + 40, t, 18, 800, shade(c, .15))
        para(x + 140, by + 66, sub, 530, 14, 500, INK, 1.38)
    para(x + 28, yy + 262, "The best-known methods are called RSA and elliptic curves. Working out the public key from the private one is very easy; the reverse is, in practice, impossible.", 664, 14.5, 400, INK, 1.42)
    text(x + 28, 618, "WHERE IT APPEARS", 12.5, 800, shade(ASYM, .2), extra='letter-spacing="1.5"')
    px = x + 28
    for t in ("HTTPS", "SSH", "WhatsApp and Signal", "ID cards"):
        wk = tw(T(t), 14, 700) + 26
        rect(px, 632, wk, 32, tint(ASYM, .88), None, 0, 16)
        text(px + wk / 2, 653, t, 14, 700, shade(ASYM, .25), "middle")
        px += wk + 10
    # below: hybrid method
    y = 700
    card(40, y, 1340, 320, SYM)
    text(68, y + 40, "In practice, the two locks work together", 19, 800, SYM)
    para(68, y + 68, "The key pair is secure but slow. So it is only used at the start, to agree a symmetric key; after that, everything goes through the fast lock from part 2.", 1280, 14.5, 400, INK, 1.42)
    steps = [("1", "Ana posts a copy of a new key through Bruno's letterbox.", "mail"),
             ("2", "Only Bruno can take it out, with the private key.", "priv"),
             ("3", "Now both have the same key and swap locked boxes, quickly.", "chest")]
    for i, (n, t, ic) in enumerate(steps):
        sx = 68 + i * 440
        rect(sx, y + 120, 410, 176, "#f8fafc", tint(SYM, .5), 1.6, 14)
        badge(sx + 30, y + 150, n, SYM, 18, 19)
        para(sx + 62, y + 156, t, 330, 14.5, 600, INK, 1.38)
        cx, cy = sx + 205, y + 252
        if ic == "mail":
            mailbox(cx - 50, cy - 4, 0.6, ASYM)
            key(cx + 30, cy, 1.0, SYM)
        elif ic == "priv":
            mailbox(cx - 50, cy - 4, 0.6, ASYM, open=True)
            key(cx + 30, cy, 1.0, ATTACK)
        else:
            chest(cx, cy, 1.0, "#92400e", SYM)
        if i < 2:
            text(sx + 425, y + 214, "→", 22, 800, SYM, "middle", raw=True)
    info(1400, y, 480, 320, SIGN, "And the other way round?",
         "If the owner uses the private key to mark something, anyone can check the mark with the public key. That is how digital signatures work, in the next part.", 14.5)
    wax_seal(1640, y + 250, 40, SIGN, "B")
    footer(3, "Today, HTTPS agrees the symmetric key with a related method called Diffie-Hellman (part 9).")
    end(path)
