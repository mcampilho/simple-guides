"""Part 6: solar and lunar eclipses."""
import math
from core import *
from illustrations import *
from ..local import *

RED_MOON = "#c2410c"


def poly(pts, fill, op=1.0):
    a('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" fill="{fill}" opacity="{op}"/>')


def solar_disc(cx, cy, r, kind):
    if kind == "(total)":
        a(f'<circle cx="{cx}" cy="{cy}" r="{r*1.55:.1f}" fill="#fde68a" opacity="0.18"/>')
        a(f'<circle cx="{cx}" cy="{cy}" r="{r*1.22:.1f}" fill="#fef3c7" opacity="0.35"/>')
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#020617"/>')
    elif kind == "annular":
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fbbf24"/>')
        a(f'<circle cx="{cx}" cy="{cy}" r="{r*0.84:.1f}" fill="#020617"/>')
    else:
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fbbf24"/>')
        a(f'<circle cx="{cx+r*0.6:.1f}" cy="{cy-r*0.45:.1f}" r="{r}" fill="#020617"/>')


def lunar_disc(cx, cy, r, kind):
    if kind == "(total)":
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{RED_MOON}"/>')
        a(f'<circle cx="{cx-r*0.3:.1f}" cy="{cy-r*0.2:.1f}" r="{r*0.22:.1f}" fill="#7c2d12" opacity="0.6"/>')
    elif kind == "partial":
        cid = f"lp{int(cx)}"
        a(f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>')
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#e7e5e4"/>')
        a(f'<circle cx="{cx-r*1.1:.1f}" cy="{cy-r*0.5:.1f}" r="{r*1.5:.1f}" fill="#7c2d12" opacity="0.85" clip-path="url(#{cid})"/>')
    else:
        a(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#a8a29e"/>')
        a(f'<circle cx="{cx+r*0.3:.1f}" cy="{cy+r*0.2:.1f}" r="{r*0.22:.1f}" fill="#78716c" opacity="0.6"/>')


def build(path):
    begin()
    header(6, "Solar and lunar eclipses", "They happen when the Sun, the Earth and the Moon line up exactly", SHADOWC)
    # ---- solar eclipse
    space(40, 160, 900, 480, seed=21)
    label(70, 200, "SOLAR ECLIPSE · at New Moon", "#fde68a", 16, 800)
    label(70, 222, "Sun → Moon → Earth: the Moon's shadow falls on the Earth", DIM, 13.5, 600)
    sy = 370
    sun(175, sy, 72)
    mx, ex = 560, 820
    poly([(mx, sy - 14), (mx, sy + 14), (ex - 62, sy + 74), (ex - 62, sy - 74)], "#64748b", 0.35)   # penumbra
    poly([(mx, sy - 14), (mx, sy + 14), (ex - 70, sy + 2), (ex - 70, sy - 2)], "#020617", 0.9)      # umbra
    earth(ex, sy, 72, sun_deg=180, axis=False, equator=False)
    a(f'<ellipse cx="{ex-70}" cy="{sy}" rx="4" ry="5" fill="#020617"/>')
    a(f'<ellipse cx="{ex-66}" cy="{sy}" rx="9" ry="56" fill="#0f172a" opacity="0.45"/>')
    moon(mx, sy, 16, sun_deg=180)
    label(mx, sy - 34, "Moon", LIGHT, 14, 800, "middle")
    label(ex, sy - 92, "Earth", LIGHT, 14, 800, "middle")
    label(650, 290, "penumbra", "#cbd5e1", 13, 700, "middle")
    line(700, sy + 4, 700, 438, "#cbd5e1", 1.4)
    label(700, 456, "umbra", "#cbd5e1", 13, 700, "middle")
    for k, (kind, t, sub) in enumerate((("(total)", "Total", "inside the umbra"),
                                         ("annular", "Annular", "Moon further away: ring of fire"),
                                         ("partial", "Partial", "in the penumbra"))):
        cx = 180 + k * 290
        solar_disc(cx, 540, 30, kind)
        label(cx + 50, 534, t, LIGHT, 15, 800)
        label(cx + 50, 554, sub, DIM, 12.5, 600)
    para(70, 604, "The full shadow is narrow: about 270 km at most. Only people inside that strip see a total eclipse.", 840, 13.5, 600, LIGHT, 1.4)
    # ---- lunar eclipse
    space(980, 160, 900, 480, seed=23)
    label(1010, 200, "LUNAR ECLIPSE · at Full Moon", "#fdba74", 16, 800)
    label(1010, 222, "Sun → Earth → Moon: the Moon passes into the Earth's shadow", DIM, 13.5, 600)
    sun(1115, sy, 72)
    ex2, mx2 = 1440, 1770
    poly([(ex2, sy - 58), (ex2, sy + 58), (1860, sy + 104), (1860, sy - 104)], "#64748b", 0.3)   # penumbra
    poly([(ex2, sy - 58), (ex2, sy + 58), (1860, sy + 30), (1860, sy - 30)], "#020617", 0.85)    # umbra
    earth(ex2, sy, 58, sun_deg=180, axis=False, equator=False)
    a(f'<circle cx="{mx2}" cy="{sy}" r="20" fill="{RED_MOON}"/>')
    label(ex2, sy - 78, "Earth", LIGHT, 14, 800, "middle")
    label(mx2, sy - 44, "Moon", LIGHT, 14, 800, "middle")
    label(1620, 300, "penumbra", "#cbd5e1", 13, 700, "middle")
    label(1600, sy + 5, "umbra", "#cbd5e1", 13, 700, "middle")
    for k, (kind, t, sub) in enumerate((("(total)", "Total", "reddish Moon"),
                                         ("partial", "Partial", "only part in the umbra"),
                                         ("penumbral", "Penumbral", "dims only slightly"))):
        cx = 1120 + k * 290
        lunar_disc(cx, 540, 30, kind)
        label(cx + 50, 534, t, LIGHT, 15, 800)
        label(cx + 50, 554, sub, DIM, 12.5, 600)
    para(1010, 604, "Visible from the whole night side of the Earth. The colour comes from sunlight filtered through the Earth's atmosphere.", 840, 13.5, 600, LIGHT, 1.4)
    # ---- why not every month
    y = 660
    card(40, y, 900, 360, INDIGO)
    text(68, y + 38, "Why there isn't an eclipse every month", 18.5, 800, INDIGO)
    para(68, y + 64, "The Moon's orbit is tilted by about 5° relative to the Earth's. At most New and Full Moons, the Moon passes slightly above or below the shadow.", 844, 14.5, 400, INK, 1.42)
    # side view
    space(68, y + 124, 844, 146, r=12, seed=31, n=40)
    by = y + 205
    a(f'<line x1="100" y1="{by}" x2="880" y2="{by}" stroke="#fde68a" stroke-width="1.6" stroke-dasharray="6 6" opacity="0.7"/>')
    label(110, by - 10, "plane of the Earth's orbit", "#fde68a", 12.5, 700)
    for k, (dx, dy, ok, t) in enumerate(((320, -36, False, "ordinary New Moon: the shadow misses"),
                                          (700, 0, True, "New Moon near a node: eclipse"))):
        ex_ = dx + 90
        earth(ex_, by, 26, sun_deg=180, axis=False, equator=False)
        a(f'<line x1="{dx-120}" y1="{by-dy*-1.6:.1f}" x2="{ex_+60}" y2="{by+dy*0.9:.1f}" stroke="#cbd5e1" stroke-width="1.4" opacity="0.7"/>')
        moon(dx, by + dy, 9, sun_deg=180, night=False)
        poly([(dx, by + dy - 6), (dx, by + dy + 6), (ex_ - 24, by + dy + 1), (ex_ - 24, by + dy - 1)], "#020617" if ok else "#475569", 0.9)
        label(dx - 30, y + 258, t, "#86efac" if ok else "#fca5a5", 13, 700, "middle")
    para(68, y + 300, "Alignments only happen near the nodes, the two points where the orbits cross: about twice a year.", 844, 14.5, 700, INK, 1.42)
    # ---- 400 times
    card(960, y, 450, 360, AMBER)
    text(988, y + 38, "A coincidence: 400 times", 18.5, 800, AMBER)
    para(988, y + 66, "The Sun is about 400 times wider than the Moon, but it is also about 400 times further away. So both look the same size in the sky, about half a degree.", 394, 14.5, 400, INK, 1.42)
    eye_y = y + 190
    a(f'<ellipse cx="992" cy="{eye_y}" rx="12" ry="8" fill="#fff" stroke="{INK}" stroke-width="2"/><circle cx="994" cy="{eye_y}" r="4" fill="{INK}"/>')
    for sgn in (-1, 1):
        a(f'<line x1="1004" y1="{eye_y}" x2="1360" y2="{eye_y+sgn*30}" stroke="{MUTED}" stroke-width="1.3" stroke-dasharray="4 4"/>')
    a(f'<circle cx="1360" cy="{eye_y}" r="30" fill="#fbbf24"/>')
    a(f'<circle cx="1066" cy="{eye_y}" r="5.3" fill="#78716c"/>')
    text(1066, eye_y + 30, "Moon", 12.5, 700, MUTED, "middle")
    text(1360, eye_y + 50, "Sun", 12.5, 700, MUTED, "middle")
    para(988, y + 262, "When the Moon is further from the Earth, it looks slightly smaller and doesn't cover the whole Sun: the eclipse is annular.", 394, 14.5, 700, INK, 1.42)
    # ---- safety
    card(1430, y, 450, 360, RED)
    text(1458, y + 38, "Protect your eyes", 18.5, 800, RED)
    bullets(1458, y + 70, ["Never look at the Sun without eclipse glasses meeting ISO 12312-2, not even during a partial eclipse.",
                           "Sunglasses, X-ray film or phones don't protect you.",
                           "A safe alternative: project the Sun's image through a small hole in a piece of card.",
                           "A lunar eclipse can be watched with the naked eye, with no risk at all."], 394, 14.5, INK, RED)
    footer(6, "Diagrams not to scale. There are between 4 and 7 eclipses a year, solar and lunar combined.")
    end(path)
