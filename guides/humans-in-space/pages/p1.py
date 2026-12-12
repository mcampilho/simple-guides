"""Part 1: the first travellers: satellites, first humans and the animals that went first."""
from core import *
from illustrations import *
from ..local import *

EVENTS = [("4 Oct 1957", "Sputnik 1", "The first artificial satellite: 83 kg, with a radio that beeped for about three weeks", "sputnik", USSR),
          ("3 Nov 1957", "Laika, on Sputnik 2", "The first animal in orbit: a dog from Moscow's streets", "dog", USSR),
          ("12 Apr 1961", "Yuri Gagarin", "The first human in space: Vostok 1, one orbit in 108 minutes", "capsule", USSR),
          ("5 May 1961", "Alan Shepard", "The first American in space: a 15-minute flight that did not reach orbit", "rocket", USA),
          ("20 Feb 1962", "John Glenn", "The first American in orbit: three orbits in Friendship 7", "orbit", USA),
          ("16 Jun 1963", "Valentina Tereshkova", "The first woman in space: almost three days and 48 orbits in Vostok 6", "woman", USSR),
          ("18 Mar 1965", "Alexei Leonov", "The first spacewalk: 12 minutes outside Voskhod 2", "walk", USSR),
          ("20 Jul 1969", "Apollo 11", "The first humans on the Moon: Neil Armstrong and Buzz Aldrin", "moon", USA)]

ANIMALS = [("Fruit flies", "20 Feb 1947", "The first animals in space, on a captured German V-2 rocket. Recovered alive.", "fly", True),
           ("Laika", "3 Nov 1957", "Sputnik 2. She died a few hours after launch: the craft was never meant to come back.", "dog", False),
           ("Belka and Strelka", "19 Aug 1960", "A day in orbit (17 orbits) and back alive: proof that a living being can return.", "dog", True),
           ("Ham", "31 Jan 1961", "A chimpanzee. In a 16-minute flight he did tasks in weightlessness, before Shepard flew.", "chimp", True),
           ("Enos", "29 Nov 1961", "A chimpanzee. Two orbits of the Earth, the dress rehearsal for John Glenn.", "chimp", True),
           ("Félicette", "18 Oct 1963", "The first cat in space, launched by France on a flight that did not reach orbit.", "cat", True)]


def icon(kind, cx, cy, color):
    if kind == "sputnik":
        sputnik(cx + 8, cy, 0.85)
    elif kind == "dog":
        dog(cx, cy, 0.95)
    elif kind == "capsule":
        a(f'<circle cx="{cx}" cy="{cy}" r="27" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/>')
        a(f'<circle cx="{cx+8}" cy="{cy-6}" r="7" fill="#93c5fd" stroke="#475569" stroke-width="1.5"/>')
        a(f'<path d="M{cx-27},{cy} L{cx+27},{cy}" stroke="#94a3b8" stroke-width="1.5"/>')
    elif kind == "rocket":
        rocket(cx, cy, 0.4, fire=True)
    elif kind == "orbit":
        orbit(cx, cy, 46, 18, "#94a3b8", 1.6, "4 5", 0.9)
        earth(cx, cy, 20, sun_deg=180, axis=False, equator=False, night=False)
        capsule(cx + 44, cy + 2, 0.3, rot=70)
    elif kind == "woman":
        astronaut(cx, cy + 6, 0.62, suit="#fbcfe8")
    elif kind == "walk":
        line(cx - 50, cy + 18, cx - 8, cy + 4, "#fde68a", 2, "5 4")
        capsule(cx - 52, cy + 20, 0.4, rot=90)
        astronaut(cx + 8, cy + 6, 0.62, rot=-25)
    elif kind == "moon":
        moon(cx, cy, 30, sun_deg=180)
        a(f'<ellipse cx="{cx+10}" cy="{cy-6}" rx="5" ry="3" fill="#1e293b" opacity="0.55"/>')


def build(path):
    begin()
    header(1, "The first travellers", "From the first satellite to the first human in orbit: the Space Race, 1957 to 1969", INDIGO)
    space(40, 160, 1840, 360, seed=3)
    cw = 1800 / 8
    line(70, 262, 1850, 262, "#334155", 2, "6 6")
    for i, (date, who, body, ic, col) in enumerate(EVENTS):
        x = 60 + i * cw
        cx = x + cw / 2 - 6
        node(cx, 262, "#fde68a", 7, "#fde68a")
        icon(ic, cx, 212, col)
        pill(cx, 304, date, col, "#fff", 13.5, 800)
        yy = para(x + 10, 354, who, cw - 24, 17, 800, "#fff", 1.25)
        para(x + 10, yy + 8, body, cw - 26, 13.5, 400, LIGHT, 1.4)
    text(64, 506, "The Soviet Union scored the first firsts; the United States answered with the Moon.", 13.5, 600, DIM)
    # ---- animals
    section(64, 560, "THE ANIMALS THAT WENT FIRST", MUTED)
    info(40, 580, 520, 440, INDIGO, "Why animals first?",
         "Nobody knew whether a living being could survive the launch, weightlessness, radiation and the return. Animals answered those questions before any person took the risk.", 15)
    bullets(68, 790, ["Launch: could a body withstand the acceleration and the vibration?",
                      "Weightlessness: could it breathe, eat and swallow?",
                      "Return: would the capsule and the parachute work?",
                      "Turtles flew around the Moon in 1968 (Zond 5), months before Apollo 8."],
            460, 16, INK, INDIGO, 1.4, 14)
    cw2 = (1300 - 5 * 12) / 6
    for i, (name, date, body, ic, back) in enumerate(ANIMALS):
        x = 580 + i * (cw2 + 12)
        card(x, 580, cw2, 440, GREEN if back else RED)
        rect(x + 14, 596, cw2 - 28, 120, SPACE, None, 0, 12)
        cx, cy = x + cw2 / 2, 656
        {"fly": fly, "dog": dog, "chimp": chimp, "cat": cat}[ic](cx, cy, 1.15)
        yy = para(x + 18, 752, name, cw2 - 30, 18, 800, INK, 1.25)
        text(x + 18, yy + 14, date, 14, 700, MUTED)
        para(x + 18, yy + 44, body, cw2 - 34, 15, 400, INK, 1.42)
        pill(x + cw2 / 2, 992, "returned alive" if back else "did not return", GREEN if back else RED, "#fff", 12.5, 800)
    footer(1, "Dates are launch dates. Several other animals, from monkeys to mice, flew in the same years.")
    end(path)
