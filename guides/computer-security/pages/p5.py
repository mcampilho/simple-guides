"""Part 5: certificates (licences) and the chain of trust."""
from core import *
from illustrations import *
from ..local import *


def build(path):
    begin()
    header(5, "Licences: certificates", "How the browser knows it is talking to the real bank and not an impostor", CERT)
    scene(40, 160, 1100, 470)
    shop(400, 588, 380, 300, TLS, sign="bank.co.uk", sign_size=24, lock=SAFE)
    permit(282, 420, 100, 78, CERT)
    line(150, 470, 232, 430, CERT, 1.6)
    rect(56, 470, 150, 44, "#fff", CERT, 1.8, 12)
    text(131, 498, "licence on the wall", 13.5, 800, shade(CERT, .2), "middle")
    person(680, 588, 1.05, SLATE)
    # client balloon
    rect(720, 210, 390, 150, "#fff", SLATE, 1.8, 16)
    text(742, 244, "Before going in, the customer checks:", 15, 800, INK)
    bullets(742, 272, ["is the name on the licence this shop's?", "is it still in date?", "was it issued by someone I trust?"], 350, 14, INK, CERT)
    para(70, 200, "Anyone can paint “Bank” on the front. The licence is what proves who the owner is.", 380, 14.5, 600, INK, 1.4)
    # what is in a certificate
    x = 1160
    card(x, 160, 720, 470, CERT)
    text(x + 28, 200, "What's in a certificate", 19, 800, CERT)
    fields = [("Site name", "bank.co.uk", SLATE),
              ("Site's public key", "the “slot” from part 3", ASYM),
              ("Who issued it", "a certificate authority", CERT),
              ("Validity", "from … to …", AUTH),
              ("Issuer's signature", "the seal from part 4", SIGN)]
    yy = 226
    for t, v, c in fields:
        rect(x + 28, yy, 664, 56, tint(c, .9), None, 0, 10)
        a(f'<rect x="{x+28}" y="{yy}" width="6" height="56" rx="3" fill="{c}"/>')
        text(x + 50, yy + 35, t, 15.5, 800, shade(c, .2))
        text(x + 672, yy + 35, v, 14.5, 600, INK, "end")
        yy += 64
    para(x + 28, yy + 22, "If anyone changes even one letter, the issuer's signature no longer matches.", 664, 14.5, 700, INK, 1.42)
    # chain of trust
    y = 650
    card(40, y, 900, 370, CERT)
    text(68, y + 40, "The chain of trust", 19, 800, CERT)
    para(68, y + 66, "The browser climbs the chain until it reaches a root it trusts.", 840, 14, 600, MUTED, 1.35)
    chain = [("Root authority", "comes pre-installed in the system and browser", "like the State", shade(CERT, .25)),
             ("Intermediate authority", "signed by the root", "like the town council", CERT),
             ("Site's certificate", "signed by the intermediate", "like the shop's licence", tint(CERT, .25))]
    for i, (t, sub, an, c) in enumerate(chain):
        cy = y + 88 + i * 92
        rect(68, cy, 520, 74, tint(c, .85), c, 2, 14)
        permit(108, cy + 37, 48, 40, c)
        text(150, cy + 32, t, 16.5, 800, shade(c, .25))
        text(150, cy + 56, sub, 13.5, 600, INK)
        text(608, cy + 44, an, 14.5, 700, MUTED)
        if i < 2:
            text(328, cy + 90, "↓", 18, 800, CERT, "middle", raw=True)
    # ever shorter validity
    x = 960
    card(x, y, 450, 370, AUTH)
    text(x + 28, y + 40, "Ever-shorter licences", 19, 800, AUTH)
    para(x + 28, y + 68, "Maximum validity of website certificates, set by browsers and authorities:", 394, 14, 400, INK, 1.4)
    bars = [("to Mar 2026", 398), ("from Mar 2026", 200), ("Mar 2027", 100), ("Mar 2029", 47)]
    for i, (t, d) in enumerate(bars):
        by = y + 140 + i * 50
        text(x + 28, by + 22, t, 13.5, 700, INK)
        bw = 170 * d / 398
        rect(x + 160, by + 4, bw, 26, AUTH if i else tint(AUTH, .5), None, 0, 6)
        text(x + 168 + bw, by + 23, f"{d} {T('days')}", 13.5, 800, shade(AUTH, .2), raw=True)
    para(x + 28, y + 352 - 20, "That is why renewal is already automatic.", 394, 13.5, 600, MUTED, 1.35)
    # the padlock
    info(1430, y, 450, 370, ATTACK, "What the padlock doesn't tell you",
         "The padlock guarantees the connection is encrypted and that the licence really belongs to this address. It does not guarantee the shop is honest: a fake site can have a certificate too, if the address is its own (bank-uk-secure.com, for example).", 14.5)
    bx, by = 1458, y + 250
    rect(bx, by, 394, 48, "#f1f5f9", "#cbd5e1", 1.6, 24)
    padlock(bx + 28, by + 26, 0.42, SAFE)
    mono(bx + 52, by + 31, T("bank-uk-secure.com"), 16, shade(ATTACK, .1))
    para(bx, by + 78, "It has a padlock, but it isn't the bank's address.", 394, 13.5, 700, shade(ATTACK, .15), 1.35)
    footer(5, "If the browser warns that the certificate is invalid or for another name, it's like an expired licence or another shop's: don't go in.")
    end(path)
