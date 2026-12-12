"""Part 7: numbers, upcoming eclipses in Portugal and sources."""
from core import *
from illustrations import *
from ..local import *


def build(path):
    begin()
    header(7, "Numbers, dates and sources", "The key values and the next eclipses visible from Portugal", TEAL)
    # ---- upcoming eclipses
    card(40, 160, 1120, 600, SHADOWC)
    text(68, 198, "Upcoming eclipses visible from Portugal", 18.5, 800, SHADOWC)
    rows = [("2 Aug 2027", "Solar eclipse", "(partial)", "In the morning. Total in southern Spain; in the Alentejo and the Algarve the Moon covers more than 90% of the Sun.", "partial", AMBER),
            ("12 Jan 2028", "Lunar eclipse", "(partial)", "Before dawn. Only part of the Moon enters the Earth's shadow.", "lpartial", RED),
            ("26 Jan 2028", "Solar eclipse", "(annular)", "Late afternoon. Ring of fire in the Algarve, southern Baixo Alentejo and Madeira; partial in Lisbon (about 81%).", "annular", ORANGE),
            ("31 Dec 2028", "Lunar eclipse", "(total)", "Early evening. In Lisbon the Moon rises already inside the shadow, reddish.", "ltotal", RED)]
    y = 226
    for k, (date, kind, sub, body, icon, col) in enumerate(rows):
        rect(68, y, 1064, 104, tint(col, .92), None, 0, 12)
        a(f'<rect x="84" y="{y+12}" width="80" height="80" rx="10" fill="{SPACE}"/>')
        from .p6 import solar_disc, lunar_disc
        if icon in ("partial", "annular"):
            solar_disc(124, y + 52, 24, icon)
        else:
            lunar_disc(124, y + 52, 24, "partial" if icon == "lpartial" else "(total)")
        text(186, y + 42, date, 22, 800, shade(col, .25))
        text(186, y + 70, f"{T(kind)} {T(sub)}", 15, 700, INK, raw=True)
        para(420, y + 36, body, 690, 14.5, 400, INK, 1.42)
        y += 114
    para(68, y + 20, "The eclipse of 12 August 2026 was total only in a small corner of the north-east, near Bragança. The next total solar eclipse in mainland Portugal will not come until 2144.", 1064, 14.5, 700, INK, 1.42)
    # ---- key numbers
    x, w = 1180, 700
    card(x, 160, w, 600, TEAL)
    text(x + 28, 198, "Key numbers", 18.5, 800, TEAL)
    groups = [("EARTH", EARTHC, [("Diameter", "12,742 km"), ("Axial tilt", "23.44°"),
                                 ("Rotation (sidereal day)", "23 h 56 min 4 s"), ("Revolution (year)", "365.2422 days"),
                                 ("Distance to the Sun", "147.1 to 152.1 million km")]),
              ("MOON", MOONC, [("Diameter", "3,474 km"), ("Distance to the Earth", "356,500 to 406,700 km"),
                              ("Spin and trip around the Earth", "27.32 days"), ("New Moon to New Moon", "29.53 days"),
                              ("Orbital tilt", "5.1°")])]
    yy = 230
    for g, col, items in groups:
        section(x + 28, yy + 14, g, col)
        yy += 30
        for k, (n, v) in enumerate(items):
            rect(x + 28, yy, w - 56, 40, tint(col, .9) if k % 2 == 0 else "#fff", None, 0, 8)
            text(x + 44, yy + 26, n, 14.5, 600, INK)
            text(x + w - 44, yy + 26, v, 15, 800, shade(col, .2), "end")
            yy += 42
        yy += 16
    # ---- sources
    card(40, 780, 1840, 240, MUTED)
    text(68, 818, "Sources", 18.5, 800, INK)
    src = [("NASA · NSSDCA", "Earth Fact Sheet and Moon Fact Sheet (nssdc.gsfc.nasa.gov)"),
           ("NASA · Fred Espenak", "Solar and lunar eclipse catalogues (eclipse.gsfc.nasa.gov, eclipsewise.com)"),
           ("Instituto Geográfico Nacional (Spain)", "The 2026, 2027 and 2028 eclipses in the Iberian Peninsula (ign.es)"),
           ("Lisbon Astronomical Observatory", "Ephemerides, sunrise and sunset in Lisbon (oal.ul.pt)"),
           ("timeanddate.com", "Local eclipse circumstances in Lisbon, Faro and Funchal"),
           ("ESA and NASA Science", "Axial tilt, seasons, tidal locking and the Moon's recession")]
    for k, (n, t) in enumerate(src):
        cx = 68 + (k % 2) * 910
        cy = 852 + (k // 2) * 52
        text(cx, cy, n, 14.5, 800, INK)
        text(cx, cy + 22, t, 13.5, 400, MUTED)
    footer(7, "Eclipse times and percentages vary by location; check closer to the date with an observatory or timeanddate.com.")
    end(path)
