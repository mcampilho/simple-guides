"""Part 10: how far we have gone: distances, Voyager 1 and the sources."""
import math
from core import *
from illustrations import *
from ..local import *

LX0, LPX = 110, 190          # x of 100 km and pixels per decade on the distance ruler


def lx(km):
    return LX0 + (math.log10(km) - 2) * LPX


MARKS = [(400, "Space stations", "about 400 km", True, TEAL),
         (35786, "TV satellites", "35,786 km", False, INDIGO),
         (406771, "Farthest people: Artemis II", "406,771 km (2026)", True, USA),
         (54.6e6, "Mars, at its closest", "54.6 million km", False, RED),
         (149.6e6, "The Sun", "149.6 million km", True, AMBER),
         (25.9e9, "Voyager 1", "25.9 billion km (18 Nov 2026)", False, ORANGE)]

TICKS = [(100, "100 km"), (1e3, "1,000"), (1e4, "10,000"), (1e5, "100,000"), (1e6, "1 million"), (1e7, "10 million"),
         (1e8, "100 million"), (1e9, "1 billion"), (1e10, "10 billion"), (1e11, "100 billion")]

SOURCES = [("NASA", "History of spaceflight, Apollo, Artemis, the Space Shuttle and the ISS (nasa.gov)"),
           ("NASA · Voyager mission", "Status page: one light-day reached on 18 November 2026 (science.nasa.gov)"),
           ("ESA, Roscosmos, CMSA, ISRO, JAXA", "Programme histories and mission pages"),
           ("Wikipedia", "Space exploration; Space Shuttle; List of spaceflight-related accidents and incidents"),
           ("AIAA and SpaceX", "Falcon 9 booster reuse records (aiaa.org)"),
           ("Space.com and NPR", "Artemis II and Shenzhou-23 mission reports, 2026")]


def build(path):
    begin()
    header(10, "How far we have gone", "People have gone as far as the Moon; machines have gone about 60,000 times farther", OCHRE)
    # ---- distance ruler
    space(40, 160, 1840, 400, seed=101)
    label(70, 192, "DISTANCE FROM THE EARTH, ON A SCALE WHERE EACH STEP IS TEN TIMES FARTHER", "#fde68a", 14, 800)
    y0 = 370
    line(lx(100), y0, lx(25.9e9) + 20, y0, "#475569", 3)
    line(lx(100), y0, lx(406771), y0, "#4ade80", 9)
    line(lx(406771), y0, lx(25.9e9), y0, "#fb923c", 9, "2 14")
    for km, name in TICKS:
        x = lx(km)
        line(x, y0 - 8, x, y0 + 8, "#94a3b8", 2)
        text(x, y0 + 30, name, 12.5, 600, DIM, "middle")
    label(lx(5e3), y0 + 64, "people have been this far", "#86efac", 15, 800, "middle")
    label(lx(2e8), y0 + 64, "only machines have gone beyond", "#fdba74", 15, 800, "middle")
    for km, name, val, up, col in MARKS:
        x = lx(km)
        ty = 238 if up else 478
        by = y0 - 12 if up else y0 + 12
        line(x, y0, x, ty + (30 if up else -22), col, 2)
        node(x, y0, "#fff", 8, col)
        text(x, ty + (6 if up else 12), name, 15, 800, "#fff", "middle")
        text(x, ty + (26 if up else 32), val, 13, 600, LIGHT, "middle")
    # ---- Voyager
    space(40, 580, 920, 440, seed=102)
    voyager(770, 790, 2.2, rot=-18)
    label(70, 616, "IN HONOUR OF VOYAGER 1", "#fde68a", 14, 800)
    para(70, 652, "On 18 November 2026 Voyager 1 became the first human-made object to be one light-day from the Earth: 25.9 billion km.", 450, 17, 700, "#fff", 1.38)
    para(70, 756, "It left the Sun's neighbourhood in 2012. Radio signals travel at the speed of light and still take a whole day to reach it. Launched in 1977, it is still sending data, although NASA has been switching off instruments to save power. Voyager 2 will reach the same distance in 2035.", 450, 14.5, 400, LIGHT, 1.45)
    # ---- facts
    fw = (900 - 2 * 14) / 3
    for k, (big, small, col) in enumerate([("28", "people have flown to the Moon: 24 on Apollo and 4 on Artemis II", USA),
                                          ("12", "of them walked on it, between 1969 and 1972", INDIGO),
                                          ("26 years", "of people living on the ISS without a break, since 2 November 2000", TEAL)]):
        fact(980 + k * (fw + 14), 580, fw, 150, big, small, col, 30)
    # ---- sources
    card(980, 746, 900, 274, MUTED)
    text(1008, 784, "Sources", 18.5, 800, INK)
    for k, (n, t) in enumerate(SOURCES):
        cx = 1008 + (k % 2) * 440
        cy = 820 + (k // 2) * 66
        text(cx, cy, n, 14, 800, INK)
        para(cx, cy + 20, t, 410, 12.5, 400, MUTED, 1.25)
    footer(10, "Distances are averages or the value on the date shown. About 700 people have been to space; only 28 have left low Earth orbit.")
    end(path)
