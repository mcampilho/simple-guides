"""Part 7: the space programmes of the world."""
from core import *
from illustrations import *
from ..local import *

AGENCIES = [
    ("United States · NASA", USA, "1958",
     ["Mercury, Gemini and Apollo: the only people to walk on the Moon", "Space Shuttle (1981 to 2011) and the largest share of the ISS",
      "Artemis: Orion and the SLS rocket, taking people back to the Moon", "Crew Dragon, a private capsule, has flown NASA crews since 2020"]),
    ("Russia · USSR and Roscosmos", USSR, "1955 / 1992",
     ["First satellite, first human, first woman, first spacewalk and first station", "Soyuz, in service since 1967: the longest-serving crewed spacecraft",
      "Mir, and the ISS segment that keeps the station in orbit", "Still flies crews to the ISS, sometimes with foreign astronauts"]),
    ("Europe · ESA", ESA, "1975",
     ["No capsule of its own: its astronauts fly with the United States and Russia", "Built Spacelab (flown on the Shuttle) and the Columbus lab of the ISS",
      "The European Service Module powers Orion on the way to the Moon", "More than 20 member states; Portugal has been one since 2000"]),
    ("China · CNSA and CMSA", CHINA, "1993",
     ["Yang Liwei flew in 2003: the third country to launch people by itself", "Tiangong station, with crews since 2021",
      "Chang'e 6 brought back samples from the Moon's far side in 2024", "Aims to land astronauts on the Moon before 2030"]),
    ("India · ISRO", INDIA, "1969",
     ["Rakesh Sharma flew on a Soyuz in 1984, the first Indian in space", "Chandrayaan-3 landed near the Moon's south pole in 2023",
      "Gaganyaan: its own crewed capsule, first test flights still to come", "Shubhanshu Shukla reached the ISS in 2025"]),
    ("Japan · JAXA", JAPAN, "2003",
     ["Toyohiro Akiyama flew in 1990, the first Japanese in space", "Kibo, the largest module of the ISS, and the cargo ships that supply it",
      "Hayabusa probes brought back asteroid samples", "Two Japanese astronauts are planned to join Artemis, one of them to land on the Moon"]),
]


VEHICLES = [["Mercury", "Gemini", "Apollo", "Skylab", "Space Shuttle", "Orion", "Crew Dragon", "Starliner"],
            ["Vostok", "Voskhod", "Soyuz", "Salyut", "Mir"],
            ["Spacelab", "ATV", "Columbus", "Orion service module"],
            ["Shenzhou", "Tiangong", "Mengzhou (planned)"],
            ["Gaganyaan (planned)"],
            ["Kibo", "HTV cargo ships"]]


def tags(x, y, w, items, col):
    """Row of small tags that wraps. Returns the y after the last row."""
    cx = x
    for t in items:
        wk = tw(T(t), 13.5, 700) + 24
        if cx + wk > x + w:
            cx, y = x, y + 34
        rect(cx, y, wk, 26, tint(col, .86), None, 0, 13)
        text(cx + wk / 2, y + 18, t, 13.5, 700, shade(col, .25), "middle")
        cx += wk + 8
    return y + 26


def build(path):
    begin()
    header(7, "Space programmes of the world", "Three countries can launch people by themselves; many more fly as partners", INDIA)
    cw, ch = (1840 - 2 * 16) / 3, 410
    for k, (name, col, year, items) in enumerate(AGENCIES):
        x = 40 + (k % 3) * (cw + 16)
        y = 160 + (k // 3) * (ch + 16)
        card(x, y, cw, ch, col, band=0)
        text(x + 28, y + 42, name, 21, 800, col)
        pill(x + cw - 96, y + 34, "since " + year, tint(col, .85), shade(col, .2), 13, 800, cw=150)
        yy = y + 72
        for item in items:
            rect(x + 28, yy - 4, 6, 6, col, None, 0, 3)
            yy = para(x + 46, yy + 8, item, cw - 76, 16.5, 400, INK, 1.4) + 10
        section(x + 28, y + ch - 82, "VEHICLES AND STATIONS", MUTED)
        tags(x + 28, y + ch - 66, cw - 56, VEHICLES[k], col)
    footer(7, "Also flying: Canada (the Canadarm), the United Arab Emirates, Italy, Germany, France and many more, as partners or as ESA members.")
    end(path)
