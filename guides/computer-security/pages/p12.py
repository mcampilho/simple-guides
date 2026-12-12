"""Part 12: good practices and sources."""
from core import *
from illustrations import *
from ..local import *

TIPS = [
    ("Automatic updates", "System, browser and apps: most attacks use flaws that are already fixed.", BLUE),
    ("Password manager", "A long, different password per service, without having to memorise them.", HASH),
    ("Second factor or passkeys", "Email and bank first: they are the accounts that open the others.", AUTH),
    ("Backups", "Regular, with at least one kept off the computer.", TEAL),
    ("Look at the address", "Before typing any details, check the site's name. Be wary of urgency.", ATTACK),
    ("Certificate warnings", "If the browser warns the connection isn't secure, don't carry on.", CERT),
    ("Home Wi-Fi", "WPA2 or WPA3 encryption and your own router password, not the factory one.", PURPLE),
    ("Official sources only", "Apps and programs from the makers' stores and sites; unexpected attachments, no.", OCHRE),
    ("Encrypted disk and locked screen", "If the laptop or phone is lost, the data stays locked.", SYM),
    ("Email is the master key", "Whoever controls it can reset the passwords to almost everything.", RED),
]

SOURCES = [
    ("NIST SP 800-63B, rev. 4 (2025)", "password and authentication rules", "pages.nist.gov/800-63-4"),
    ("CA/Browser Forum, ballot SC081v3", "ever-shorter certificate validity", "cabforum.org"),
    ("RFC 8446", "TLS version 1.3", "rfc-editor.org/rfc/rfc8446"),
    ("OWASP", "storing passwords; the most common risks", "owasp.org"),
    ("FIDO Alliance", "passkeys", "fidoalliance.org/passkeys"),
    ("SHAttered (2017)", "the first SHA-1 collision", "shattered.io"),
    ("BLAKE3 team", "the BLAKE3 hash function", "github.com/BLAKE3-team/BLAKE3"),
    ("Let's Encrypt", "free, automatic certificates", "letsencrypt.org"),
    ("NCSC and ENISA", "advice for the public in the UK and EU", "ncsc.gov.uk · enisa.europa.eu"),
]


def build(path):
    begin()
    header(12, "Good habits and sources", "Ten habits that close almost every door, and where to learn more", SAFE)
    card(40, 160, 1180, 860, SAFE)
    text(68, 200, "The safe-house checklist", 19, 800, SAFE)
    for i, (t, body, c) in enumerate(TIPS):
        col, row = i % 2, i // 2
        x, y = 68 + col * 576, 236 + row * 154
        rect(x, y, 552, 138, tint(c, .93), None, 0, 14)
        a(f'<rect x="{x+20}" y="{y+34}" width="34" height="34" rx="8" fill="#fff" stroke="{c}" stroke-width="2.6"/>')
        text(x + 37, y + 60, "✓", 22, 900, c, "middle", raw=True)
        yy = para(x + 72, y + 56, t, 460, 17, 800, shade(c, .2), 1.25)
        para(x + 72, yy + 6, body, 460, 14.5, 400, INK, 1.4)

    info(1240, 160, 640, 300, ATTACK, "If something goes wrong",
         "Change the password on the affected account and on any that shared it; turn on a second factor; tell your bank if payment details are involved. In the UK, fraud and cybercrime are reported to Report Fraud (reportfraud.police.uk); in Scotland, to Police Scotland on 101.", 14.5)

    door(1290, 354, 56, 100, WOOD, open=True)
    padlock(1318, 346, 0.6, ATTACK, open=True)
    line(1370, 406, 1440, 406, MUTED, 2.2, arrow=True)
    door(1460, 354, 56, 100, WOOD, lock=SAFE)
    clabel(1700, 354, 100, "change the lock and tell whoever needs to know", 250, 14.5, shade(SAFE, .2), 700)
    card(1240, 480, 640, 540, SLATE)
    text(1268, 520, "Sources and further reading", 19, 800, INK)
    y = 556
    for name, what, url in SOURCES:
        text(1268, y, name, 14.5, 800, INK)
        text(1268, y + 20, what, 13, 400, MUTED)
        text(1852, y + 20, T(url) if "ncsc" in url else url, 12.5, 600, shade(BLUE, .1), "end", raw=True)
        y += 50
    footer(12, "No lock is perfect: the aim is to be a harder house than the neighbour's, and to know what to do if someone gets in.")
    end(path)
