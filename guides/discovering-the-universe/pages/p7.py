"""Part 7: seeing the invisible, the spectrum and the atmosphere."""
from core import *
from illustrations import *
from ..local import *

# name, colour, wavelength, passes (open / partly / blocked), stop y, what it shows, telescopes
BANDS = [("Radio", "#b45309", "metres to kilometres", "open", 575,
          "Cold gas, pulsars, the jets of black holes and the hydrogen in galaxies.", ["SKA", "FAST"]),
         ("Microwaves", "#d97706", "millimetres to centimetres", "partly", 505,
          "The faint glow left by the Big Bang, and cold dust where stars and planets form.", ["ALMA", "Planck", "Event Horizon Telescope"]),
         ("Infrared", "#dc2626", "a thousandth of a mm to 1 mm", "partly", 455,
          "Heat. It sees through dust and reaches the first galaxies, cool planets and brown dwarfs.", ["Webb", "Roman", "Euclid"]),
         ("Visible light", "#16a34a", "400 to 700 nanometres", "open", 575,
          "What our eyes see: stars, planets, nebulae and galaxies.", ["Hubble", "Rubin Observatory", "VLT", "ELT"]),
         ("Ultraviolet", "#7c3aed", "10 to 400 nanometres", "blocked", 400,
          "Hot young stars and the gas around galaxies. The ozone layer blocks it.", ["Hubble"]),
         ("X-rays", "#2563eb", "0.01 to 10 nanometres", "blocked", 345,
          "Gas at millions of degrees: the discs of black holes, exploded stars and galaxy clusters.", ["Chandra", "XMM-Newton", "XRISM"]),
         ("Gamma rays", "#0f766e", "shorter than 0.01 nm", "blocked", 305,
          "The most violent events: exploding stars, colliding neutron stars and jets from black holes.", ["Fermi", "Swift", "INTEGRAL"])]


def arrow_down(x, y1, y2, col, w=7, op=1.0):
    a(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2-12}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>')
    a(f'<path d="M{x-12},{y2-14} L{x},{y2} L{x+12},{y2-14} Z" fill="{col}" opacity="{op}"/>')


def cross(x, y, col="#fff"):
    a(f'<circle cx="{x}" cy="{y}" r="13" fill="#ef4444"/>')
    a(f'<path d="M{x-5},{y-5} L{x+5},{y+5} M{x+5},{y-5} L{x-5},{y+5}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>')


def build(path):
    begin()
    header(7, "Seeing the invisible", "Light comes in many kinds. The air blocks most of them, so we also go to space", SPACE_T)
    px, py, pw, ph = 40, 160, 1840, 430
    gid = "atm7"
    a(f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1430"/><stop offset="0.45" stop-color="#0b1430"/>'
      f'<stop offset="1" stop-color="#2a6fb5"/></linearGradient><clipPath id="c7"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="18"/></clipPath></defs>')
    a(f'<g clip-path="url(#c7)"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="url(#{gid})"/>')
    stars(px, py, pw, 160, 70, 17)
    a(f'<rect x="{px}" y="{py+ph-34}" width="{pw}" height="40" fill="#14532d"/>')
    a(f'<path d="M{px},{py+ph-34} L{px+120},{py+ph-70} L{px+260},{py+ph-34} L{px+1400},{py+ph-34} L{px+1500},{py+ph-92} L{px+1640},{py+ph-34} Z" fill="#166534"/>')
    a('</g>')
    gy = py + ph - 34
    cw = pw / 7
    for i, (name, col, wl, kind, stop, shows, scopes) in enumerate(BANDS):
        x = px + cw * i + cw / 2
        top = py + 62
        if kind == "open":
            arrow_down(x, top, gy - 4, col)
        elif kind == "partly":
            arrow_down(x, top, stop, col, 7, 0.9) if False else a(f'<line x1="{x}" y1="{top}" x2="{x}" y2="{stop}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
            cross(x, stop)
            a(f'<line x1="{x+22}" y1="{stop+14}" x2="{x+22}" y2="{gy-18}" stroke="{col}" stroke-width="3" stroke-dasharray="3 7" stroke-linecap="round"/>')
            arrow_down(x + 22, gy - 40, gy - 4, col, 3)
        else:
            a(f'<line x1="{x}" y1="{top}" x2="{x}" y2="{stop}" stroke="{col}" stroke-width="7" stroke-linecap="round"/>')
            cross(x, stop)
        text(x, py + 42, name, 16.5, 800, "#fff", "middle")
    # drawings
    hubble(px + 4 * cw + cw / 2 + 70, py + 150, 0.42, rot=-30)
    label(px + 4 * cw + cw / 2 + 70, py + 208, "space telescope", LIGHT, 12.5, 700, "middle")
    radio_dish(px + cw / 2 + 60, gy - 22, 0.42)
    dome(px + 3 * cw + cw / 2 + 70, gy - 12, 0.45)
    label(px + 16, py + ph - 130, "ATMOSPHERE", "#e0f2fe", 13, 800)
    label(px + 16, py + 96, "SPACE", DIM, 13, 800)
    label(px + 16, gy + 22, "GROUND", "#bbf7d0", 13, 800)
    label(px + pw - 20, py + ph - 130, "partly: some gets through at dry, high sites", "#e0f2fe", 12.5, 600, "end")
    # cards
    y1 = py + ph + 14
    h1 = 1020 - y1
    g = 10
    cw1 = (1840 - 6 * g) / 7
    for i, (name, col, wl, kind, stop, shows, scopes) in enumerate(BANDS):
        x = 40 + i * (cw1 + g)
        card(x, y1, cw1, h1, col, band=7)
        text(x + 18, y1 + 36, name, 18.5, 800, shade(col, .1))
        para(x + 18, y1 + 58, wl, cw1 - 36, 12.5, 700, MUTED, 1.3)
        text(x + 18, y1 + 100, "IT SHOWS", 11.5, 800, MUTED, extra='letter-spacing="1"')
        para(x + 18, y1 + 120, shows, cw1 - 36, 13.5, 400, INK, 1.38)
        text(x + 18, y1 + h1 - 108, "TELESCOPES", 11.5, 800, MUTED, extra='letter-spacing="1"')
        yy = y1 + h1 - 86
        for s in scopes:
            yy = para(x + 18, yy + 4, s, cw1 - 36, 13.5, 700, shade(col, .15), 1.25) + 4
    footer(7, "Wavelength is the distance between two peaks of a wave: radio waves are the longest, gamma rays the shortest. Telescope names are explained in the next pages.")
    end(path)
