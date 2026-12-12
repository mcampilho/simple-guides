"""Part 11: common attacks."""
from core import *
from illustrations import *
from ..local import *


def hook(cx, cy, s=1.0, color=SLATE):
    a(f'<line x1="{cx:.1f}" y1="{cy-60*s:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" stroke="{color}" stroke-width="{2*s:.1f}"/>')
    a(f'<path d="M{cx:.1f},{cy:.1f} V{cy+16*s:.1f} A{9*s:.1f},{9*s:.1f} 0 1 1 {cx-18*s:.1f},{cy+16*s:.1f} L{cx-14*s:.1f},{cy+10*s:.1f}" fill="none" stroke="{color}" stroke-width="{3*s:.1f}" stroke-linecap="round"/>')


def gift(cx, cy, s=1.0, color=PURPLE):
    w, h = 80 * s, 60 * s
    x, y = cx - w / 2, cy - h / 2
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{4*s:.1f}" fill="{color}"/>')
    a(f'<rect x="{x-4*s:.1f}" y="{y-12*s:.1f}" width="{w+8*s:.1f}" height="{16*s:.1f}" rx="{3*s:.1f}" fill="{shade(color, .15)}" transform="rotate(-8 {x:.1f} {y:.1f})"/>')
    a(f'<rect x="{cx-6*s:.1f}" y="{y:.1f}" width="{12*s:.1f}" height="{h:.1f}" fill="#fcd34d"/>')
    a(f'<rect x="{x+10*s:.1f}" y="{y+2*s:.1f}" width="{26*s:.1f}" height="{12*s:.1f}" rx="{6*s:.1f}" fill="#111827"/>')
    for ex in (x + 17 * s, x + 29 * s):
        a(f'<circle cx="{ex:.1f}" cy="{y+8*s:.1f}" r="{3*s:.1f}" fill="#fff"/>')
        a(f'<circle cx="{ex+1*s:.1f}" cy="{y+8*s:.1f}" r="{1.4*s:.1f}" fill="#111827"/>')


def note(cx, cy, s=1.0):
    a(f'<rect x="{cx-26*s:.1f}" y="{cy-32*s:.1f}" width="{52*s:.1f}" height="{64*s:.1f}" rx="3" fill="#fff7ed" stroke="{ATTACK}" stroke-width="2" transform="rotate(6 {cx:.1f} {cy:.1f})"/>')
    text(cx, cy + 12 * s, "€€€", 18 * s, 900, ATTACK, "middle", raw=True)


def clipboard(cx, cy, s=1.0):
    a(f'<rect x="{cx-16*s:.1f}" y="{cy-20*s:.1f}" width="{32*s:.1f}" height="{42*s:.1f}" rx="3" fill="#fff" stroke="{SLATE}" stroke-width="2"/>')
    a(f'<rect x="{cx-8*s:.1f}" y="{cy-24*s:.1f}" width="{16*s:.1f}" height="{8*s:.1f}" rx="2" fill="{SLATE}"/>')
    for k in range(3):
        a(f'<rect x="{cx-10*s:.1f}" y="{cy-8*s+k*9*s:.1f}" width="{20*s:.1f}" height="{3*s:.1f}" rx="1" fill="#cbd5e1"/>')


def car(cx, by, s=1.0, color=BLUE):
    a(f'<path d="M{cx-44*s:.1f},{by-12*s:.1f} V{by-30*s:.1f} L{cx-26*s:.1f},{by-32*s:.1f} L{cx-14*s:.1f},{by-50*s:.1f} H{cx+20*s:.1f} L{cx+32*s:.1f},{by-32*s:.1f} L{cx+44*s:.1f},{by-30*s:.1f} V{by-12*s:.1f} Z" fill="{color}"/>')
    a(f'<rect x="{cx-10*s:.1f}" y="{by-46*s:.1f}" width="{26*s:.1f}" height="{12*s:.1f}" rx="2" fill="#bae6fd"/>')
    for wx in (cx - 24 * s, cx + 24 * s):
        a(f'<circle cx="{wx:.1f}" cy="{by-10*s:.1f}" r="{9*s:.1f}" fill="#1f2937"/>')


def art(i, x, y, w, h):
    cx, by = x + w / 2, y + h - 10
    if i == 0:      # phishing
        envelope(cx - 70, y + h / 2 + 12, 90, 60, "#fff", SLATE)
        hook(cx - 70, y + h / 2 + 2, 1.0, SLATE)
        shop(cx + 90, by, 120, 90, ATTACK, sign="b4nk.co.uk", sign_size=13)
    elif i == 1:    # man in the middle
        person(cx - 130, by, 0.9, PURPLE)
        person(cx + 130, by, 0.9, TEAL)
        person(cx, by, 1.0, ATTACK, hat="#1e293b")
        envelope(cx - 70, by - 50, 46, 30)
        envelope(cx + 46, by - 60, 46, 30, "#fff7ed", ATTACK)
        line(cx - 44, by - 50, cx - 24, by - 50, MUTED, 2, arrow=True)
        line(cx + 72, by - 60, cx + 100, by - 60, MUTED, 2, arrow=True)
    elif i == 2:    # brute force
        door(cx + 30, y + 14, 56, h - 22, WOOD, lock=SLATE)
        ring_of_keys(cx - 60, y + h / 2 - 12, 1.6, AMBER, 7)
    elif i == 3:    # reuse
        key(cx - 150, y + h / 2, 1.0, AMBER)
        for k, dx in enumerate((-10, 70, 150)):
            line(cx - 84, y + h / 2, cx + dx - 34, y + h / 2 + (k - 1) * 22, MUTED, 1.6, "4 5", arrow=True)
        dwelling(cx - 10, by, 56, 46, BROWN)
        car(cx + 76, by, 0.8)
        shop(cx + 150, by, 56, 60, SLATE)
    elif i == 4:    # Trojan horse
        dwelling(cx + 80, by, 90, 70, BROWN)
        gift(cx - 50, by - 34, 1.1)
    elif i == 5:    # ransomware
        door(cx - 70, y + 14, 60, h - 22, WOOD)
        padlock(cx - 40, y + h / 2 + 10, 1.2, ATTACK)
        note(cx + 70, y + h / 2, 1.0)
    elif i == 6:    # social engineering
        door(cx - 120, y + 14, 56, h - 22, WOOD)
        person(cx + 10, by, 1.05, AMBER, hat="#f59e0b")
        clipboard(cx + 60, by - 40, 1.0)
        a(f'<rect x="{cx-26}" y="{by-28}" width="70" height="16" rx="3" fill="#fff" opacity="0.9"/>')
        text(cx + 9, by - 16, "ENGINEER", 10.5, 900, shade(AMBER, .3), "middle")
    else:           # DDoS
        shop(cx + 110, by, 110, 90, SAFE, sign="shop", sign_size=13)
        for k in range(9):
            px = cx - 150 + (k % 5) * 36 + (k // 5) * 16
            person(px, by - (k // 5) * 18 + 4, 0.62, tint(ATTACK, .15 + 0.08 * (k % 3)))


ATTACKS = [
    ("Phishing",
     "A letter with the bank's logo asks you to “confirm your details” at a fake branch.",
     "Emails, texts and sites imitating real services to steal passwords or card details.",
     "Be wary of urgency; always go in by the address you know; passkeys."),
    ("Man in the middle",
     "A fake postman opens the letters, reads them, changes them and seals them again.",
     "Someone between you and the site, for example on a fake Wi-Fi network, reads or changes what passes.",
     "HTTPS, and take certificate warnings seriously (parts 5 and 9)."),
    ("Brute force",
     "Trying the keys on a huge ring one by one until one turns.",
     "Programs that try millions of passwords, starting with the most common.",
     "Long passwords, a limit on attempts, a second factor."),
    ("Reusing passwords",
     "The same key opens the house, the car and the office: lose it once and that is that.",
     "Passwords stolen from one site are tried on many others.",
     "A different one per service, kept in a manager."),
    ("Trojan horse",
     "A present left at the door, with someone hiding inside.",
     "Programs and attachments that look useful but install something malicious.",
     "Install only from official stores and sites; keep everything updated."),
    ("Ransomware",
     "Someone changes your front-door lock and demands money for the new key.",
     "It encrypts the computer's files and demands a ransom to give them back.",
     "Backups kept off the computer; updates."),
    ("Social engineering",
     "A fake electricity engineer asks to come in and read the meter.",
     "Calls or messages from fake tech support, a colleague or the boss, always urgent.",
     "Check through another channel. No one legitimate asks for passwords or codes."),
    ("Denial of service (DDoS)",
     "An organised crowd blocks the shop door and customers can't get in.",
     "Thousands of computers send requests at once until the site stops responding.",
     "It's down to whoever runs the service: filters and delivery networks."),
]


def build(path):
    begin()
    header(11, "Common attacks", "The most common tricks, their equivalent in the house and how to protect yourself", ATTACK)
    cw, ch, gap = 445, 422, 20
    for i, (name, house, real, prot) in enumerate(ATTACKS):
        x = 40 + (i % 4) * (cw + gap)
        y = 160 + (i // 4) * (ch + 18)
        card(x, y, cw, ch, ATTACK)
        rect(x + 16, y + 14, cw - 30, 122, "#fef2f2", None, 0, 12)
        art(i, x + 16, y + 14, cw - 30, 122)
        yy = para(x + 28, y + 168, name, cw - 50, 18.5, 800, ATTACK, 1.2)
        text(x + 28, yy + 12, "IN THE HOUSE", 11.5, 800, MUTED, extra='letter-spacing="1.5"')
        yy = para(x + 28, yy + 32, house, cw - 50, 13.5, 600, INK, 1.36)
        text(x + 28, yy + 8, "ON THE COMPUTER", 11.5, 800, MUTED, extra='letter-spacing="1.5"')
        para(x + 28, yy + 28, real, cw - 50, 13.5, 400, INK, 1.36)
        rect(x + 20, y + ch - 82, cw - 34, 68, tint(SAFE, .9), None, 0, 12)
        padlock(x + 44, y + ch - 46, 0.42, SAFE)
        para(x + 64, y + ch - 56, prot, cw - 94, 13.5, 700, shade(SAFE, .25), 1.32)
    footer(11, "Almost all of them start by fooling a person, not a machine: if in doubt, stop and check another way.")
    end(path)
