"""Part 8: space telescopes."""
from core import *
from illustrations import *
from ..local import *

# name, colour, icon, who and when, where, light, text, status (True = working)
SCOPES = [("Hubble", BLUE, "tube", "NASA and ESA · 1990", "Earth orbit, 540 km up", "Visible, ultraviolet",
           "A 2.4 m mirror and the sharpest pictures for decades: the Deep Field, the age of the Universe, the speeding-up expansion. Astronauts repaired it five times.", True),
          ("James Webb", AMBER, "webb", "NASA, ESA and CSA · 2021", "1.5 million km away, at L2", "Infrared",
           "A 6.5 m gold mirror behind a sunshield the size of a tennis court. It sees galaxies from 300 million years after the Big Bang and reads the air of exoplanets.", True),
          ("Chandra", VIOLET, "tube", "NASA · 1999", "Long orbit, up to 139,000 km", "X-rays",
           "Shows hot gas around black holes, exploded stars and galaxy clusters. It gave direct evidence of dark matter in the Bullet Cluster.", True),
          ("Fermi", TEAL, "probe", "NASA · 2008", "Earth orbit, 540 km up", "Gamma rays",
           "Maps the whole gamma-ray sky every three hours. In 2017 it caught the flash of two colliding neutron stars that LIGO felt as ripples in space.", True),
          ("Euclid", INDIGO, "probe", "ESA · 2023", "1.5 million km away, at L2", "Visible and infrared",
           "Maps the shapes and distances of billions of galaxies, a 3D chart of a third of the sky, to study dark matter and dark energy.", True),
          ("Roman", RED, "tube", "NASA · 2026", "1.5 million km away, at L2", "Infrared",
           "A mirror as big as Hubble's, with a view 100 times wider. It will survey dark energy and find thousands of planets by microlensing.", True),
          ("TESS", GREEN, "probe", "NASA · 2018", "A high, stretched orbit", "Visible and near infrared",
           "Watches nearly the whole sky for planets crossing their stars. It has found over 1,000 confirmed planets, after the Kepler telescope (2009 to 2018).", True),
          ("Gaia", ORANGE, "probe", "ESA · 2013 to 2025", "1.5 million km away, at L2", "Visible",
           "Measured the position and motion of nearly 2 billion stars, a 3D map of our galaxy. It stopped observing in 2025, but its data are still being released.", False),
          ("SOFIA", SLATE, "plane", "NASA and DLR · 2010 to 2022", "13 km up, in a Boeing 747", "Infrared",
           "A 2.5 m telescope in a jumbo jet, flying above most of the water vapour that blocks infrared light. It found water on the sunlit Moon.", False)]


def plane(cx, cy, s=1.0):
    a(f'<g transform="translate({cx} {cy}) scale({s})">')
    a('<path d="M-70,10 L-92,-26 L-80,-26 L-52,2 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/>')
    a('<path d="M-20,2 L18,52 L36,52 L26,2 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="2"/>')
    a('<ellipse cx="0" cy="0" rx="84" ry="16" fill="#f8fafc" stroke="#64748b" stroke-width="2"/>')
    a('<path d="M60,-6 Q86,0 70,12" fill="none" stroke="#94a3b8" stroke-width="2"/>')
    a('<rect x="-30" y="-10" width="26" height="14" rx="3" fill="#0f172a"/>')
    a('<path d="M-12,-14 L-24,-34 L-14,-34 L4,-12 Z" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>')
    a('</g>')


def build(path):
    begin()
    header(8, "Space telescopes", "Above the air, telescopes see all kinds of light, and see it sharp", SPACE_T)
    n, g = 3, 14
    cw = (1840 - (n - 1) * g) / n
    ch = (1020 - 160 - (n - 1) * g) / n
    for i, (name, col, icon, who, where, light, body, working) in enumerate(SCOPES):
        x = 40 + (i % n) * (cw + g)
        y = 160 + (i // n) * (ch + g)
        card(x, y, cw, ch, col, band=7)
        tx, ty, tw_, th_ = x + 18, y + 22, 168, ch - 44
        space(tx, ty, tw_, th_, r=14, seed=40 + i, n=22)
        mx, my = tx + tw_ / 2, ty + th_ / 2 + 2
        if icon == "tube":
            hubble(mx, my, 0.58, rot=-35)
        elif icon == "webb":
            webb(mx, my + 10, 0.72)
        elif icon == "plane":
            plane(mx, my, 0.85)
        else:
            probe(mx, my, 0.78, rot=-20)
        text(x + 208, y + 44, name, 24, 800, shade(col, .1))
        # status tag
        lab = "working" if working else "retired"
        wk = tw(lab, 12.5, 800) + 22
        rect(x + cw - wk - 20, y + 26, wk, 24, "#dcfce7" if working else "#e2e8f0", None, 0, 12)
        text(x + cw - wk / 2 - 20, y + 43, lab, 12.5, 800, "#166534" if working else "#475569", "middle")
        text(x + 208, y + 68, who, 14, 700, MUTED)
        text(x + 208, y + 88, where, 13, 500, MUTED)
        wk = tw(light, 12.5, 800) + 22
        rect(x + 208, y + 104, wk, 24, tint(col, .86), None, 0, 12)
        text(x + 208 + wk / 2, y + 121, light, 12.5, 800, shade(col, .25), "middle")
        para(x + 208, y + 152, body, cw - 208 - 22, 13.5, 400, INK, 1.4)
    footer(8, "L2: a steady spot 1.5 million km from the Earth, on the side away from the Sun. Dates are launch years.")
    end(path)
