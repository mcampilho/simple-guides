"""Part 8: authentication and authorisation."""
from core import *
from illustrations import *
from ..local import *


def fingerprint(cx, cy, s=1.0, color=AUTH):
    for k in range(5):
        r = (6 + 7 * k) * s
        a(f'<path d="M{cx-r:.1f},{cy+r*0.3:.1f} A{r:.1f},{r*1.15:.1f} 0 1 1 {cx+r:.1f},{cy+r*0.3:.1f}" fill="none" stroke="{color}" stroke-width="{3*s:.1f}" stroke-linecap="round"/>')


def bubble(cx, cy, w, h, t, color=AUTH):
    a(f'<rect x="{cx-w/2:.1f}" y="{cy-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h/2:.1f}" fill="#fff" stroke="{color}" stroke-width="2.2"/>')
    a(f'<path d="M{cx-8:.1f},{cy+h/2-1:.1f} L{cx-14:.1f},{cy+h/2+14:.1f} L{cx+6:.1f},{cy+h/2-1:.1f} Z" fill="#fff" stroke="{color}" stroke-width="2.2" stroke-linejoin="round"/>')
    a(f'<rect x="{cx-10:.1f}" y="{cy+h/2-3:.1f}" width="18" height="5" fill="#fff"/>')
    text(cx, cy + 7, t, 20, 900, shade(color, .2), "middle", raw=True)


def mark(cx, cy, ok):
    c = SAFE if ok else ATTACK
    a(f'<circle cx="{cx}" cy="{cy}" r="15" fill="{c}"/>')
    text(cx, cy + 6, "✓" if ok else "✗", 17, 900, "#fff", "middle", raw=True)


def build(path):
    begin()
    header(8, "Authentication and authorisation", "First prove who you are; then decide what you may do", AUTH)
    scene(40, 160, 1840, 360)

    # 1. reception
    section(70, 205, "1 · AUTHENTICATION", shade(AUTH, .2))
    para(70, 234, "Who are you? Reception checks your ID before letting you in.", 460, 15, 600, INK, 1.4)
    person(250, 396, 1.2, SLATE)
    rect(150, 400, 220, 78, WOOD, None, 0, 6)
    rect(140, 392, 240, 14, shade(WOOD, .2), None, 0, 4)
    text(260, 450, "RECEPTION", 13, 800, "#fde68a", "middle", extra='letter-spacing="2"')
    person(500, 478, 1.25, AUTH)
    id_card(420, 372, 0.75, AUTH)

    # 2. card
    line(570, 380, 650, 380, MUTED, 2.2, "7 6", arrow=True)
    section(680, 205, "2 · YOU GET A CARD", shade(AUTH, .2))
    para(680, 234, "The card remembers you've already identified yourself, so you needn't show ID at every door. On a computer this is called a session.", 420, 15, 600, INK, 1.4)
    key_card(860, 395, 1.6, AUTH, T("FLOOR 2"))
    line(1000, 380, 1080, 380, MUTED, 2.2, "7 6", arrow=True)

    # 3. doors
    section(1110, 205, "3 · AUTHORISATION", shade(AUTH, .2))
    para(1110, 234, "What may you do? Each door decides whether that card opens it.", 330, 15, 600, INK, 1.4)
    bx, bw = 1470, 380
    a(f'<rect x="{bx}" y="196" width="{bw}" height="282" rx="8" fill="#fff" stroke="#94a3b8" stroke-width="3"/>')
    floors = [("Floor 3 · safe", False), ("Floor 2 · your room", True), ("Floor 1 · gym", True)]
    for i, (lab, ok) in enumerate(floors):
        fy = 200 + i * 92
        if i:
            a(f'<line x1="{bx}" y1="{fy-2}" x2="{bx+bw}" y2="{fy-2}" stroke="#cbd5e1" stroke-width="2.5"/>')
        door(bx + 24, fy + 18, 42, 66, WOOD if ok else SLATE, lock=None if ok else ATTACK)
        text(bx + 86, fy + 56, lab, 15, 700, INK)
        mark(bx + bw - 34, fy + 50, ok)
    para(1110, 360, "Being authenticated doesn't open everything: a guest's card doesn't open the safe.", 330, 14, 700, shade(AUTH, .2), 1.35)

    # cards at the bottom
    y = 540
    card(40, y, 900, 480, AUTH)
    text(68, y + 40, "Three kinds of proof", 19, 800, AUTH)
    kinds = [("Something you know", "password, PIN", "sabe"), ("Something you have", "phone, security key, card", "tem"),
             ("Something you are", "fingerprint, face", "é")]
    for i, (t, ex, k) in enumerate(kinds):
        cx = 68 + i * 290
        rect(cx, y + 64, 270, 190, tint(AUTH, .92), None, 0, 14)
        if k == "sabe":
            bubble(cx + 135, y + 116, 110, 46, "• • • •")
        elif k == "tem":
            phone(cx + 100, y + 122, AUTH, 1.3)
            key(cx + 170, y + 124, 0.9, AMBER)
        else:
            fingerprint(cx + 135, y + 122, 1.05)
        text(cx + 135, y + 198, t, 16.5, 800, shade(AUTH, .2), "middle")
        clabel(cx + 135, y + 206, 40, ex, 240, 13.5, MUTED, 600)
    yy = para(68, y + 290, "Two-factor authentication (2FA): combining two proofs of different kinds. Whoever finds out the password still lacks the phone.", 840, 15, 600, INK, 1.4)
    rect(68, yy + 6, 840, 128, "#f8fafc", None, 0, 12)
    section(88, yy + 34, "NOT ALL SECOND FACTORS ARE EQUAL", MUTED)
    rows = [("Code by text", "the weakest: the number can be hijacked (SIM swap)", ATTACK),
            ("Authenticator app", "better: the code is generated on the phone itself", AMBER),
            ("Security key or passkey", "the strongest: fake sites can't fool it", SAFE)]
    for i, (t, d, c) in enumerate(rows):
        ry = yy + 62 + i * 26
        a(f'<circle cx="96" cy="{ry-5}" r="6" fill="{c}"/>')
        text(112, ry, t, 14, 800, shade(c, .15))
        text(112 + 200, ry, d, 13.5, 500, INK)

    # passkeys
    x = 960
    info(x, y, 450, 480, AUTH, "Passkeys",
         "A key that only turns in the genuine lock: taken to a fake shop, it opens nothing. That is why it resists phishing (part 11). It uses the key pair from part 3: the private key stays on the phone or computer and the site keeps only the public one. It is unlocked with a fingerprint, face or PIN.", 14.5)
    door(x + 60, y + 300, 60, 104, WOOD, lock=SAFE)
    key(x + 160, y + 352, 1.1, SAFE)
    mark(x + 214, y + 318, True)
    shop(x + 340, y + 404, 140, 110, ATTACK, sign="b4nk", sign_size=14, lock=SLATE)
    mark(x + 414, y + 300, False)
    clabel(x + 130, y + 412, 50, "genuine door: opens", 200, 13.5, shade(SAFE, .2), 700)
    clabel(x + 340, y + 412, 50, "fake shop: won't open", 190, 13.5, shade(ATTACK, .2), 700)

    # sessions and privilege
    x = 1430
    card(x, y, 450, 480, AUTH)
    yy = para(x + 28, y + 38, "Sessions and privileges", 420, 18.5, 800, AUTH, 1.25)
    yy = para(x + 28, yy + 8, "A session is like a hotel wristband: valid until the end of your stay. That is why you should log out on shared computers.", 394, 14.5, 400, INK, 1.42)
    a(f'<rect x="{x+60}" y="{yy+14}" width="150" height="26" rx="13" fill="{AUTH}"/>')
    a(f'<rect x="{x+182}" y="{yy+18}" width="18" height="18" rx="4" fill="#fde68a"/>')
    yy = para(x + 28, yy + 78, "Least privilege: each person and each program gets only the keys it needs. The cleaner's key opens the rooms, but not the safe.", 394, 14.5, 400, INK, 1.42)
    ring_of_keys(x + 120, yy + 40, 1.3, AMBER, 4)
    padlock(x + 300, yy + 50, 0.9, ATTACK)
    mark(x + 340, yy + 24, False)

    footer(8, "Authentication: “who are you?”. Authorisation: “what may you do?”. Often shortened to authn and authz.")
    end(path)
