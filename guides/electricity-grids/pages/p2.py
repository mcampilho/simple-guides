"""Part 2: power stations and energy sources."""
from core import *
from illustrations import *
from ..local import *


def art_hydro(cx, by):
    dam(cx - 30, by, 150, 100)


def art_coal(cx, by):
    thermal_plant(cx - 10, by, 0.66, "#475569")
    a(f'<path d="M{cx-170} {by} L{cx-135} {by-30} L{cx-100} {by} Z" fill="#1f2937"/>')


def art_gas(cx, by):
    thermal_plant(cx + 10, by, 0.66, "#e2e8f0")
    a(f'<circle cx="{cx-150}" cy="{by-30}" r="30" fill="#fed7aa" stroke="#ea580c" stroke-width="2.4"/>')
    a(f'<path d="M{cx-150} {by-5} V{by}" stroke="#94a3b8" stroke-width="5"/>')
    a(f'<path d="M{cx-160} {by-34} q10 -12 20 0" fill="none" stroke="#ea580c" stroke-width="2"/>')


def art_nuclear(cx, by):
    a(f'<path d="M{cx-190} {by} V{by-28} A34 34 0 0 1 {cx-122} {by-28} V{by} Z" fill="#e2e8f0" stroke="#94a3b8" stroke-width="2.2"/>')
    a(f'<path d="M{cx-168} {by-56} v-14 M{cx-156} {by-60} v-14" stroke="#94a3b8" stroke-width="3"/>')
    cooling_tower(cx - 30, by, 80, 84, steam=False)
    cooling_tower(cx + 70, by, 70, 72, steam=False)


def art_wind(cx, by):
    wind_turbine(cx - 80, by, 76, 10)
    wind_turbine(cx + 20, by, 62, 45)
    wind_turbine(cx + 100, by, 52, 80)


def art_solar(cx, by):
    a(f'<circle cx="{cx-150}" cy="{by-96}" r="22" fill="#fbbf24"/>')
    for k in range(8):
        ang = math.radians(k * 45)
        a(f'<path d="M{cx-150+30*math.cos(ang):.1f} {by-96+30*math.sin(ang):.1f} L{cx-150+40*math.cos(ang):.1f} {by-96+40*math.sin(ang):.1f}" stroke="#fbbf24" stroke-width="3" stroke-linecap="round"/>')
    solar_array(cx + 30, by, 250, 70, rows=2, cols=5)


def art_sea(cx, by):
    sea_turbine(cx, by + 10, 330, 140)


def art_bio(cx, by):
    logs(cx - 150, by, 1.0)
    thermal_plant(cx - 20, by, 0.6, "#a8a29e")
    steam_vent(cx + 120, by, 1.0)


SOURCES = [
    ("Hydro (dams)", BLUE, "dispatchable", art_hydro,
     "Water from the reservoir drops down a penstock and spins the turbine. It stores energy as water, and some stations pump it back up.",
     "starts in minutes and stores energy", "needs rivers and valleys; changes the environment"),
    ("Coal", SLATE, "dispatchable", art_coal,
     "It burns coal to boil water; the steam spins the turbine. It was the backbone of electricity for over a century. Portugal closed its coal plants in 2021.",
     "cheap fuel that is easy to store", "emits the most CO₂ per kWh"),
    ("Natural gas", ORANGE, "dispatchable", art_gas,
     "Combined cycle: a gas turbine and, using the leftover heat, a steam one. It is efficient, starts quickly and complements renewables.",
     "efficiency up to about 60 %", "emits CO₂ and depends on imports"),
    ("Nuclear", PURPLE, "constant", art_nuclear,
     "Uranium fission heats water; the steam spins the turbine. A typical reactor delivers about 1 GW non-stop. Portugal has no nuclear plants.",
     "almost no CO₂ and always producing", "radioactive waste; costly, slow construction"),
    ("Wind power", TEAL, "variable", art_wind,
     "The wind turns blades tens of metres long. A modern onshore turbine gives about 3 to 6 MW; offshore, even more.",
     "no fuel and no emissions", "only produces when it is windy"),
    ("Solar photovoltaic", AMBER, "variable", art_solar,
     "Silicon cells convert light into electricity with no moving parts. It ranges from a rooftop panel to plants with millions of panels.",
     "ever cheaper and quicker to install", "daytime only; needs an inverter"),
    ("Tides and waves", INDIGO, "predictable", art_sea,
     "The tide spins underwater turbines; waves move buoys and pistons. La Rance, in France, has worked since 1966. Aguçadoura tested waves in 2008.",
     "tides predictable decades ahead", "few sites and costly equipment"),
    ("Biomass and geothermal", GREEN, "constant", art_bio,
     "Biomass: burns wood and farm waste. Geothermal: uses steam from inside the Earth, as on São Miguel in the Azores.",
     "uses waste; geothermal never stops", "biomass emits CO₂; geothermal only where there is heat"),
]


def build(path):
    begin()
    header(2, "Power stations and energy sources", "Eight ways to spin a generator, or to do without one", GREEN)
    w, h = 445, 425
    for i, (name, c, kind, art, body, plus, minus) in enumerate(SOURCES):
        x = 40 + (i % 4) * (w + 20)
        y = 160 + (i // 4) * (h + 20)
        card(x, y, w, h, c)
        bx, by_, bw, bh = x + 24, y + 16, w - 40, 150
        rect(bx, by_, bw, bh, SKY if name != "Tides and waves" else "#dbeafe", None, 0, 12)
        if name != "Tides and waves":
            a(f'<rect x="{bx}" y="{by_+bh-14}" width="{bw}" height="14" fill="#cfe8c9"/>')
        a(f'<clipPath id="cl{i}"><rect x="{bx}" y="{by_}" width="{bw}" height="{bh}" rx="12"/></clipPath><g clip-path="url(#cl{i})">')
        art(bx + bw / 2, by_ + bh - 14)
        a('</g>')
        # type label
        pw = pill(bx + bw - 62, by_ + 22, kind, c, "#fff", 12.5, 800, 12)
        badge(x + 46, y + 204, i + 1, c, 17, 18)
        text(x + 74, y + 211, name, 20, 800, c)
        yy = para(x + 28, y + 246, body, w - 56, 14.5, 400, INK, 1.42)
        yy = max(yy, y + 336) + 8
        a(f'<circle cx="{x+36}" cy="{yy-4}" r="9" fill="{GREEN}"/>')
        text(x + 36, yy + 1, "+", 14, 800, "#fff", "middle", raw=True)
        yy = para(x + 54, yy, plus, w - 82, 13.5, 600, INK, 1.35) + 8
        a(f'<circle cx="{x+36}" cy="{yy-4}" r="9" fill="{RED}"/>')
        text(x + 36, yy + 1, "−", 14, 800, "#fff", "middle", raw=True)
        para(x + 54, yy, minus, w - 82, 13.5, 600, INK, 1.35)
    footer(2, "Dispatchable: produces when asked. Constant: always produces at the same rate. Variable: depends on wind or Sun.")
    end(path)
