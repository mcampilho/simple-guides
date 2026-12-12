"""Part 5: to the Moon: Mercury, Gemini, Apollo 11, Apollo 13 and Artemis."""
from core import *
from illustrations import *
from ..local import *

LADDER = [("Mercury · 1961 to 1963", INDIGO, "One astronaut. Show that a person can fly in space and come back."),
          ("Gemini · 1965 to 1966", VIOLET, "Two astronauts. Long flights, spacewalks and the first dockings in orbit."),
          ("Apollo · 1968 to 1972", USA, "Three astronauts. The way to the Moon, the landing and the return.")]

STEPS = [("Launch", "A Saturn V rocket, 111 m tall with three stages, lifts the three astronauts from Florida on 16 July 1969."),
         ("Towards the Moon", "The third stage fires again and sends the ship to the Moon. The trip takes about three days."),
         ("Lunar orbit", "Michael Collins stays in the command module Columbia while Armstrong and Aldrin enter the lunar module Eagle."),
         ("Landing", "Eagle lands in the Sea of Tranquility on 20 July. Armstrong steps out first, hours later."),
         ("Back home", "The ascent stage docks with Columbia and the ship returns. Splashdown in the Pacific on 24 July.")]


def build(path):
    begin()
    header(5, "To the Moon", "Mercury, Gemini and Apollo took twelve people to walk on the Moon; Artemis is taking people back", USA)
    # ---- ladder
    cw = (1100 - 2 * 14) / 3
    for k, (title, col, body) in enumerate(LADDER):
        x = 40 + k * (cw + 14)
        card(x, 160, cw, 140, col)
        text(x + 28, 196, title, 18.5, 800, col)
        para(x + 28, 224, body, cw - 52, 15, 400, INK, 1.4)
    # ---- Apollo 11 diagram
    space(40, 320, 1100, 470, seed=51)
    moon(990, 440, 34, sun_deg=180)
    earth(130, 440, 62, sun_deg=180, axis=False, equator=False, night=False)
    orbit(990, 440, 66, 52, "#94a3b8", 1.6, "5 5", 0.8)
    a('<path d="M160,382 C 360,330 700,330 958,404" fill="none" stroke="#fde68a" stroke-width="2.6" stroke-dasharray="9 7" marker-end="url(#ah-fde68a)"/>')
    a('<path d="M962,476 C 700,540 360,540 168,500" fill="none" stroke="#86efac" stroke-width="2.6" stroke-dasharray="9 7" marker-end="url(#ah-fde68a)"/>')
    rocket(78, 366, 0.36, rot=-8, fire=True)
    capsule(222, 506, 0.34, rot=-62)
    badges = [(1, 96, 400), (2, 545, 346), (3, 990, 372), (4, 958, 444), (5, 545, 527)]
    for n, bx, by in badges:
        badge(bx, by, n, USA, 15, 16)
    label(560, 388, "Earth to Moon: about 384,000 km, not to scale", DIM, 13, 700, "middle")
    cw5 = (1100 - 40 - 4 * 10) / 5
    for k, (title, body) in enumerate(STEPS):
        x = 60 + k * (cw5 + 10)
        rect(x, 590, cw5, 184, "#0f1d44", "#334155", 1.5, 12)
        badge(x + 24, 616, k + 1, USA, 13, 14)
        text(x + 46, 622, title, 14, 800, "#fde68a")
        para(x + 14, 654, body, cw5 - 26, 13, 400, LIGHT, 1.38)
    # ---- Artemis
    section(64, 828, "THE RETURN: ARTEMIS", MUTED)
    col3 = (1100 - 2 * 14) / 3
    arte = [("Artemis I · 2022", BLUE, "The first flight of the Orion capsule and the SLS rocket, with no crew, around the Moon and back."),
            ("Artemis II · April 2026", INDIGO, "Four astronauts flew around the Moon and back in about ten days. They went 406,771 km from the Earth, the farthest any people have been."),
            ("Next", TEAL, "Landings near the Moon's south pole, and a station in lunar orbit. China also aims to land its own astronauts before 2030.")]
    for k, (title, col, body) in enumerate(arte):
        info(40 + k * (col3 + 14), 842, col3, 178, col, title, body, 14.5)
    # ---- right column
    x0, w = 1160, 720
    card(x0, 160, w, 290, BLUE)
    text(x0 + 28, 198, "The crew of Apollo 11", 18.5, 800, BLUE)
    crew = [("Neil Armstrong", "commander", "The first person on the Moon. His first step was at 02:56 UTC on 21 July (20 July in the United States)."),
            ("Buzz Aldrin", "lunar module pilot", "The second. Together they walked for 2 h 31 min and brought back 21.5 kg of rock and soil."),
            ("Michael Collins", "command module pilot", "He orbited alone for a day, in charge of the ship that would bring all three home.")]
    for k, (name, role, body) in enumerate(crew):
        y = 214 + k * 78
        rect(x0 + 28, y, w - 56, 70, tint(BLUE, .93), None, 0, 12)
        text(x0 + 44, y + 28, name, 16.5, 800, INK, raw=True)
        text(x0 + 44, y + 52, role, 13, 700, BLUE)
        para(x0 + 250, y + 26, body, w - 300, 13.5, 400, INK, 1.38)
    card(x0, 470, w, 180, TEAL)
    fw = (w - 56 - 2 * 12) / 3
    for k, (big, small, col) in enumerate([("6", "landings: Apollo 11, 12, 14, 15, 16 and 17", USA),
                                          ("12", "people have walked on the Moon, all of them between 1969 and 1972", INDIGO),
                                          ("382 kg", "of Moon rock and soil brought back by the six missions", TEAL)]):
        fact(x0 + 28 + k * (fw + 12), 490, fw, 140, big, small, col, 30)
    card(x0, 670, w, 350, ORANGE)
    text(x0 + 28, 708, "Two other Apollo missions", 18.5, 800, ORANGE)
    rows = [("Apollo 8 · December 1968", "The first people to leave Earth orbit and circle the Moon. They took the Earthrise photograph.", INDIGO),
            ("Apollo 13 · April 1970", "An oxygen tank exploded on the way to the Moon. The crew used the lunar module as a lifeboat and came home safely, after passing 400,171 km from the Earth.", RED)]
    y = 732
    for t, b, col in rows:
        rect(x0 + 28, y, w - 56, 134, tint(col, .93), None, 0, 12)
        text(x0 + 44, y + 30, t, 16.5, 800, shade(col, .1))
        para(x0 + 44, y + 58, b, w - 88, 14.5, 400, INK, 1.4)
        y += 146
    footer(5, "Apollo 17 (December 1972) was the last landing of the programme. Distances and times are rounded.")
    end(path)
