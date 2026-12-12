"""Part 7: storing passwords."""
from core import *
from illustrations import *
from ..local import *


def hourglass(cx, cy, s=1.0, color=HASH):
    w, h = 60 * s, 90 * s
    x, y = cx - w / 2, cy - h / 2
    a(f'<rect x="{x-6*s:.1f}" y="{y-8*s:.1f}" width="{w+12*s:.1f}" height="{8*s:.1f}" rx="3" fill="{WOOD}"/>')
    a(f'<rect x="{x-6*s:.1f}" y="{y+h:.1f}" width="{w+12*s:.1f}" height="{8*s:.1f}" rx="3" fill="{WOOD}"/>')
    a(f'<path d="M{x:.1f},{y:.1f} H{x+w:.1f} Q{x+w:.1f},{cy-10*s:.1f} {cx+5*s:.1f},{cy:.1f} Q{x+w:.1f},{cy+10*s:.1f} {x+w:.1f},{y+h:.1f} H{x:.1f} Q{x:.1f},{cy+10*s:.1f} {cx-5*s:.1f},{cy:.1f} Q{x:.1f},{cy-10*s:.1f} {x:.1f},{y:.1f} Z" fill="#eef2ff" stroke="{color}" stroke-width="{2.4*s:.1f}"/>')
    a(f'<path d="M{x+10*s:.1f},{y+18*s:.1f} H{x+w-10*s:.1f} Q{cx+10*s:.1f},{cy-12*s:.1f} {cx:.1f},{cy-4*s:.1f} Q{cx-10*s:.1f},{cy-12*s:.1f} {x+10*s:.1f},{y+18*s:.1f} Z" fill="#fcd34d"/>')
    a(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{cx:.1f}" y2="{y+h-14*s:.1f}" stroke="#f59e0b" stroke-width="{2*s:.1f}"/>')
    a(f'<path d="M{x+8*s:.1f},{y+h-2*s:.1f} Q{cx:.1f},{y+h-26*s:.1f} {x+w-8*s:.1f},{y+h-2*s:.1f} Z" fill="#fcd34d"/>')


def build(path):
    begin()
    header(7, "Storing passwords", "A well-built site never stores your password: it stores a mould of it", HASH)
    scene(40, 160, 1840, 350, ground=False)

    # A. the doorman keeps moulds
    section(70, 205, "THE PORTER KEEPS MOULDS", shade(HASH, .2))
    para(70, 234, "Arrivals show their key and the porter compares it with the mould. If the board is stolen, the thief gets moulds, not keys.", 540, 14.5, 600, INK, 1.4)
    rect(90, 310, 300, 170, "#fdf6ec", WOOD, 3, 10)
    for i in range(6):
        key_mould(145 + (i % 3) * 100, 352 + (i // 3) * 80, 0.78)
    person(480, 486, 1.15, HASH, hat="#1e293b")
    text(480, 502, "porter", 13.5, 700, MUTED, "middle")

    # B. salt
    x = 680
    section(x, 205, "THE SALT: A MARK ON EACH MOULD", shade(HASH, .2))
    para(x, 234, "Ana and Rui have identical keys, but each mould gets a different number. Nobody can tell the keys match, and moulds made in advance don't work.", 520, 14.5, 600, INK, 1.4)
    for i, (nm, salt, c) in enumerate((("Ana", "#a7", PURPLE), ("Rui", "#3k", TEAL))):
        yy = 350 + i * 80
        text(x + 10, yy + 6, nm, 15, 800, c)
        key(x + 90, yy, 0.8, AMBER)
        line(x + 150, yy, x + 200, yy, MUTED, 2, arrow=True)
        key_mould(x + 270, yy, 0.85)
        a(f'<rect x="{x+322}" y="{yy-14}" width="48" height="28" rx="6" fill="{c}"/>')
        text(x + 346, yy + 6, salt, 14, 800, "#fff", "middle", raw=True)
    text(x + 460, 398, "different", 14, 700, MUTED, "middle")
    text(x + 460, 418, "moulds", 14, 700, MUTED, "middle")

    # C. deliberately slow
    x = 1300
    section(x, 205, "A MOULD THAT IS SLOW TO CHECK", shade(HASH, .2))
    para(x, 234, "For the porter, checking one key takes a moment. Anyone trying millions of keys is stuck there for years.", 540, 14.5, 600, INK, 1.4)
    hourglass(x + 120, 400, 1.0)
    ring_of_keys(x + 320, 380, 1.6, AMBER, 6)
    ring_of_keys(x + 430, 410, 1.3, shade(AMBER, .2), 5)

    # on the computer
    y = 530
    card(40, y, 920, 490, HASH)
    text(68, y + 40, "On the computer", 19, 800, HASH)
    flows = [("WHEN THE ACCOUNT IS CREATED", [("password", SLATE), ("random salt", PURPLE)], "Stored: salt + result"),
             ("WHEN LOGGING IN", [("password typed", SLATE), ("stored salt", PURPLE)], "Matches? You are in.")]
    for k, (lab, ins, out) in enumerate(flows):
        yy = y + 70 + k * 165
        section(68, yy + 10, lab, shade(HASH, .2))
        for j, (t, c) in enumerate(ins):
            by = yy + 26 + j * 62
            rect(68, by, 220, 50, tint(c, .9), c, 1.8, 12)
            clabel(178, by, 50, t, 200, 14.5, shade(c, .2))
        text(305, yy + 86, "→", 22, 800, MUTED, "middle", raw=True)
        rect(325, yy + 40, 280, 72, tint(HASH, .88), HASH, 1.8, 12)
        clabel(465, yy + 40, 72, "slow hash (bcrypt, scrypt, Argon2)", 250, 14.5, shade(HASH, .2))
        text(622, yy + 86, "→", 22, 800, MUTED, "middle", raw=True)
        c = SAFE if k else HASH
        rect(642, yy + 40, 290, 72, "#fff", c, 1.8, 12)
        clabel(787, yy + 40, 72, out, 260, 14.5, shade(c, .2))
    rect(68, y + 405, 864, 66, tint(ATTACK, .92), None, 0, 12)
    para(88, y + 432, "If a service can email you your password, it is storing it as it is: a bad sign.", 830, 14.5, 700, shade(ATTACK, .2), 1.35)

    # good passwords
    x = 980
    card(x, y, 900, 490, SAFE)
    text(x + 28, y + 40, "Good passwords, according to current rules", 19, 800, SAFE)
    bullets(x + 28, y + 76, [
        "Length matters more than symbols: at least 15 characters when it is the only protection.",
        "Several random words make a passphrase that is strong and easy to remember.",
        "A different one for each service. A password manager remembers them for you.",
        "No need to change it every few months: only if a leak is suspected.",
        "Sites should reject passwords that have already appeared in data leaks.",
    ], 520, 14.5, INK, SAFE)
    # examples
    ex = [("Short and predictable", "P@ssw0rd!", ATTACK, 0.18), ("Long and easy to remember", "orange bicycle cloud window", SAFE, 0.92)]
    for i, (lab, pw, c, f) in enumerate(ex):
        yy = y + 330 + i * 76
        text(x + 28, yy, lab, 14, 800, shade(c, .2))
        rect(x + 28, yy + 12, 520, 40, "#f8fafc", "#cbd5e1", 1.5, 10)
        mono(x + 44, yy + 38, T(pw), 15, INK)
        rect(x + 570, yy + 22, 290, 20, "#e2e8f0", None, 0, 10)
        rect(x + 570, yy + 22, 290 * f, 20, c, None, 0, 10)
    padlock(x + 735, y + 200, 1.5, SAFE)
    text(x + 715, y + 330, "STRENGTH", 12.5, 800, MUTED, "middle", extra='letter-spacing="1.5"')

    footer(7, "Source of the rules: NIST SP 800-63B, revision 4 (2025). With a second factor (part 8), the minimum drops to 8 characters.")
    end(path)
