"""Part 10: probes to the planets, the Sun and small bodies."""
from core import *
from core.svg import wrap
from illustrations import *
from ..local import *

KINDS = {"flyby": ("flyby", SLATE), "orbiter": ("orbiter", BLUE), "lander": ("lander", GREEN), "sample": ("sample return", ORANGE),
         "impact": ("impact", RED), "interstellar": ("interstellar", VIOLET)}

# column: title, icon, colour, missions (name, year, kind, note)
COLUMNS = [
    ("The Sun", "sun", AMBER, [
        ("Parker Solar Probe", "2018", "orbiter", "Dives into the Sun's atmosphere, 6.1 million km from its surface."),
        ("Solar Orbiter", "2020", "orbiter", "Took the first pictures of the Sun's poles."),
        ("SOHO", "1995", "orbiter", "Has watched the Sun for 30 years.")]),
    ("Mercury", "mercury", SLATE, [
        ("Mariner 10", "1974", "flyby", "The first visit. It mapped about half of the surface."),
        ("MESSENGER", "2011", "orbiter", "Mapped the whole planet and found ice in shadowed craters."),
        ("BepiColombo", "2026", "orbiter", "ESA and JAXA. It entered orbit in November 2026.")]),
    ("Venus", "venus", ORANGE, [
        ("Venera 7", "1970", "lander", "The first soft landing on another planet."),
        ("Magellan", "1990", "orbiter", "Mapped nearly all the surface with radar."),
        ("Akatsuki", "2015", "orbiter", "Studied the fast winds in the clouds of Venus.")]),
    ("Mars", "mars", RED, [
        ("Mariner 4", "1965", "flyby", "The first close-up pictures of another planet."),
        ("Viking 1 and 2", "1976", "lander", "The first working landers on Mars."),
        ("Rovers and orbiters", "to now", "lander", "See the next page.")]),
    ("Jupiter", "jupiter", AMBER, [
        ("Pioneer 10", "1973", "flyby", "The first spacecraft to reach Jupiter."),
        ("Galileo", "1995", "orbiter", "Eight years in orbit; dropped a probe into the air."),
        ("Juno", "2016", "orbiter", "Studies its gravity, magnetic field and storms."),
        ("Europa Clipper", "2024", "orbiter", "On its way. Due in 2030 to study the ocean of Europa."),
        ("JUICE", "2023", "orbiter", "ESA. Due in 2031 to visit its icy moons.")]),
    ("Saturn", "saturn", OCHRE, [
        ("Voyager 1 and 2", "1980", "flyby", "Showed the rings and moons up close."),
        ("Cassini–Huygens", "2004", "orbiter", "Thirteen years at Saturn. Huygens landed on Titan in 2005."),
        ("Dragonfly", "2028", "lander", "Planned. A rotorcraft that will fly on Titan.")]),
    ("Uranus and Neptune", "ice", TEAL, [
        ("Voyager 2", "1986 and 1989", "flyby", "The only visit so far to Uranus and Neptune."),
        ("Uranus orbiter", "planned", "orbiter", "The top priority of the latest US plan for planetary science.")]),
    ("Pluto", "pluto", PURPLE, [
        ("New Horizons", "2015", "flyby", "Flew past Pluto and Charon, then visited a Kuiper belt object, Arrokoth.")]),
    ("Comets and asteroids", "comet", INDIGO, [
        ("Rosetta and Philae", "2014", "lander", "The first orbiter and the first landing on a comet."),
        ("Hayabusa2", "2020", "sample", "Brought back rock from asteroid Ryugu."),
        ("OSIRIS-REx", "2023", "sample", "Returned about 120 g from asteroid Bennu."),
        ("DART", "2022", "impact", "Hit a small asteroid and changed its orbit.")]),
    ("Beyond", "voyager", VIOLET, [
        ("Voyager 1", "1977", "interstellar", "In interstellar space since 2012. One light-day away since 18 November 2026."),
        ("Voyager 2", "1977", "interstellar", "In interstellar space since 2018.")]),
]


def icon(kind, x, y, col):
    if kind == "sun":
        sun(x - 58, y, 40, rays=False)
    elif kind == "mercury":
        world(x, y, 11, "#a8a29e")
    elif kind == "venus":
        world(x, y, 26, "#fcd34d")
    elif kind == "mars":
        world(x, y, 18, "#ea580c")
    elif kind == "jupiter":
        world(x, y, 32, "#e8c39a", [(-.4, .2, "#b45309"), (.3, .2, "#b45309")])
    elif kind == "saturn":
        world(x, y, 22, "#f0d9a0", [(0, .2, "#d6b97a")], "#e8d3a0", tilt=-15)
    elif kind == "ice":
        world(x - 20, y, 18, "#67e8f9")
        world(x + 24, y, 17, "#3b82f6")
    elif kind == "pluto":
        world(x, y, 12, "#d6b99a")
        world(x + 20, y + 14, 4, "#a8a29e")
    elif kind == "comet":
        comet(x + 24, y, 0.3, rot=-10)
        asteroid(x - 28, y + 14, 9, seed=3)
    else:
        voyager(x, y, 0.28, rot=-20)


def build(path):
    begin()
    header(10, "Probes to the planets and the Sun", "Robot explorers have visited every planet, the Sun, comets and asteroids", PROBE)
    n, g = len(COLUMNS), 10
    cw = (1840 - (n - 1) * g) / n
    hy, hh = 160, 84
    for i, (title, ic, col, missions) in enumerate(COLUMNS):
        x = 40 + i * (cw + g)
        space(x, hy, cw, hh, r=14, seed=60 + i, n=14)
        a(f'<defs><clipPath id="hc{i}"><rect x="{x}" y="{hy}" width="{cw}" height="{hh}" rx="14"/></clipPath></defs><g clip-path="url(#hc{i})">')
        icon(ic, x + cw / 2, hy + hh / 2, col)
        a('</g>')
        yy = hy + hh + 10
        tl = wrap(title, cw - 16, 16, 800)
        for ln in tl:
            text(x + cw / 2, yy + 18, ln, 16, 800, shade(col, .1), "middle", raw=True)
            yy += 19
        yy += 14
        for name, year, kind, note in missions:
            kl, kc = KINDS[kind]
            nl, tl2 = len(wrap(name, cw - 24, 16, 800)), len(wrap(note, cw - 24, 13.5, 400))
            h = 28 + nl * 19.5 + 22 + tl2 * 18 + 14
            card(x, yy, cw, h, kc, band=5)
            y2 = para(x + 14, yy + 26, name, cw - 24, 16, 800, INK, 1.2)
            text(x + 14, y2 + 9, f"{T(year)} · {T(kl)}", 12.5, 700, shade(kc, .1), raw=True)
            para(x + 14, y2 + 33, note, cw - 24, 13.5, 400, INK, 1.33)
            yy += h + 8
    # legend
    lx = 40
    for k, (kl, kc) in KINDS.items():
        wk = tw(kl, 12.5, 700) + 40
        rect(lx, 1000, 12, 12, kc, None, 0, 6)
        text(lx + 18, 1011, kl, 12.5, 700, MUTED)
        lx += wk + 20
    footer(10, "Only the main missions are shown. Years are launch years, except where the year of arrival or the first flyby is clearer.")
    end(path)
