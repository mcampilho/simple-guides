"""Part 6: the Space Shuttle and the space stations."""
from core import *
from illustrations import *
from ..local import *

NOW = 2026.95
X0, PX = 230, 24.3         # x of the year 1970 and pixels per year

BARS = [("Salyut", USSR, 1971, 1991, "Salyut 1 to 7: the first space station was Salyut 1, in 1971"),
        ("Skylab", USA, 1973, 1979, "Skylab: three crews in 1973 and 1974"),
        ("Space Shuttle", USA, 1981, 2011, "Space Shuttle: 135 flights"),
        ("Mir", USSR, 1986, 2001, "Mir: 15 years in orbit"),
        ("ISS", TEAL, 1998, 2030, "International Space Station: crewed without a break since 2 November 2000"),
        ("Tiangong", CHINA, 2021, 2033, "Tiangong")]


def callout(x, y, w, body, tx, ty, ax, ay):
    para(x, y, body, w, 14, 600, LIGHT, 1.38)
    line(tx, ty, ax, ay, "#fde68a", 1.6, "4 4")
    node(ax, ay, "#fde68a", 4, "#fde68a")


def build(path):
    begin()
    header(6, "The Shuttle and the space stations", "A reusable spaceplane carried the pieces; people have lived in orbit without a break since 2000", TURQUOISE)
    # ---- Space Shuttle
    space(40, 160, 920, 400, seed=61)
    shuttle(500, 330, 3.3, rot=0)
    callout(70, 215, 250, "Cargo bay: 18 m long, for satellites, telescopes and station modules", 250, 262, 470, 296)
    callout(70, 470, 260, "Three main engines at the back, fed by the orange tank it used at launch", 250, 458, 280, 336)
    callout(680, 215, 250, "Launched like a rocket, with two boosters; landed like a glider", 760, 262, 700, 322)
    callout(600, 470, 330, "Black tiles under the belly took the heat of re-entry", 700, 458, 590, 350)
    label(70, 190, "SPACE SHUTTLE · 1981 TO 2011", "#fde68a", 14, 800)
    cw = (920 - 3 * 12) / 4
    for k, (big, small, col) in enumerate([("135", "flights, from April 1981 to July 2011", TURQUOISE),
                                          ("5", "orbiters flew: Columbia, Challenger, Discovery, Atlantis, Endeavour", INDIGO),
                                          ("350+", "people flew on it, from many countries", BLUE),
                                          ("2", "orbiters were lost: Challenger and Columbia", SLATE)]):
        fact(40 + k * (cw + 12), 576, cw, 136, big, small, col, 28)
    # ---- ISS
    space(980, 160, 900, 270, seed=62)
    earth_horizon(980, 160, 900, 270, 800, 460)
    station(1460, 296, 1.3)
    label(1010, 190, "INTERNATIONAL SPACE STATION · SINCE 1998", "#fde68a", 14, 800)
    fw = (900 - 3 * 12) / 4
    for k, (big, small, col) in enumerate([("109 m", "wide, about 420 tonnes", TEAL),
                                          ("400 km", "above the Earth", INDIGO),
                                          ("92 min", "for each lap, 16 sunrises a day", ORANGE),
                                          ("5", "space agencies: NASA, Roscosmos, ESA, JAXA and CSA", BLUE)]):
        fact(980 + k * (fw + 12), 446, fw, 124, big, small, col, 28)
    info(980, 586, 900, 114, TEAL, "Built piece by piece in orbit",
         "The modules were carried up from 1998 to 2011, mostly by the Shuttle and by Russian rockets, and joined by spacewalking astronauts.", 14.5)
    # ---- timeline
    card(40, 720, 1840, 300, MUTED)
    text(68, 756, "Space stations and the Shuttle through time", 18.5, 800, INK)
    for yr in range(1970, 2036, 5):
        x = X0 + (yr - 1970) * PX
        line(x, 780, x, 1000, LINE, 1.5)
        text(x, 774, str(yr), 12.5, 700, MUTED, "middle", raw=True)
    for k, (name, col, y0, y1, desc) in enumerate(BARS):
        y = 788 + k * 34
        text(68, y + 20, name, 14.5, 800, INK)
        xa, xb = X0 + (y0 - 1970) * PX, X0 + (y1 - 1970) * PX
        xn = min(xb, X0 + (NOW - 1970) * PX)
        rect(xa, y + 3, xn - xa, 26, col, None, 0, 13)
        if xb > xn:
            rect(xn, y + 3, xb - xn, 26, tint(col, .8), col, 1.5, 13, dash=True)
        text(xa + 14, y + 21, desc, 13, 700, "#fff") if xn - xa > 420 else text(xb + 10, y + 21, desc, 13, 700, shade(col, .1))
    text(X0 + (NOW - 1970) * PX, 1012, "today", 12, 700, RED, "middle")
    line(X0 + (NOW - 1970) * PX, 780, X0 + (NOW - 1970) * PX, 1000, RED, 1.5, "4 4")
    footer(6, "Dashed bars show the planned end of each programme; the ISS is expected to retire around 2030.")
    end(path)
