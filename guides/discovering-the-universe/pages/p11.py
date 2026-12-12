"""Part 11: landing on Mars."""
from core import *
from illustrations import *
from ..local import *

STEPS = [("1 · Entry", "The capsule hits the thin air at about 20,000 km/h. A heat shield takes the heat."),
         ("2 · Parachute", "About 11 km up, a giant parachute opens at more than twice the speed of sound."),
         ("3 · Shield drops", "The heat shield falls away and a radar looks for the ground."),
         ("4 · Rockets and cables", "Rockets slow the descent stage, which lowers the rover on cables: the sky crane."),
         ("5 · Touchdown", "The cables are cut and the rocket stage flies off. The whole descent takes about seven minutes.")]
LANDINGS = [("1976", "Viking 1 and 2", "USA", "The first working landers. They tested the soil for life and found no clear sign."),
            ("1997", "Pathfinder and Sojourner", "USA", "The first rover on Mars, about the size of a microwave oven."),
            ("2004", "Spirit and Opportunity", "USA", "Twin rovers that found signs of past water. Opportunity worked for 14 years."),
            ("2008", "Phoenix", "USA", "Dug up water ice near the north pole."),
            ("2012", "Curiosity", "USA", "A car-sized rover powered by a nuclear battery, still working in Gale crater."),
            ("2018", "InSight", "USA", "Listened to marsquakes and measured the planet's core."),
            ("2021", "Perseverance and Ingenuity", "USA", "Collects rock samples. Ingenuity made the first powered flight on another planet."),
            ("2021", "Zhurong", "China", "China's first Mars rover, landed at the first attempt.")]
FOUND = [("Water in the past", "River valleys, lake beds and a delta in Jezero crater show that liquid water once flowed on the surface."),
         ("Water today", "Ice at the poles and under the ground. The air is too thin and cold for liquid water to last."),
         ("Ingredients for life", "Clays, salts and organic molecules, the building blocks of life, but no sign of life itself."),
         ("An active planet", "Marsquakes, dust devils and a seasonal change in the methane of the air.")]


def build(path):
    begin()
    header(11, "Landing on Mars", "Landing is the hardest part: about half of all missions sent to Mars have failed", MARS)
    px, py, pw, ph = 40, 160, 1840, 372
    gid = "mars11"
    a(f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1230"/><stop offset="0.6" stop-color="#7c3a2a"/>'
      f'<stop offset="1" stop-color="#d9824a"/></linearGradient><clipPath id="c11"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="18"/></clipPath></defs>')
    a(f'<g clip-path="url(#c11)"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="url(#{gid})"/>')
    stars(px, py, pw, 120, 40, 71)
    a(f'<path d="M{px},{py+ph-52} Q{px+400},{py+ph-84} {px+900},{py+ph-56} T{px+pw},{py+ph-62} L{px+pw},{py+ph} L{px},{py+ph} Z" fill="#b4562f"/>')
    a(f'<path d="M{px},{py+ph-34} Q{px+500},{py+ph-58} {px+1100},{py+ph-30} T{px+pw},{py+ph-40} L{px+pw},{py+ph} L{px},{py+ph} Z" fill="#9a4426"/>')
    a('</g>')
    cw = pw / 5
    ys = [py + 86, py + 98, py + 126, py + 96, py + 214]
    for i, (t, body) in enumerate(STEPS):
        cx = px + cw * i + cw / 2
        if i == 0:
            plasma(cx, ys[0] + 10, 0.7, rot=-55, trail=110)
            capsule(cx, ys[0] + 10, 0.7, rot=-55)
        elif i == 1:
            parachute(cx, ys[1] - 40, 0.9, "#f97316")
            capsule(cx, ys[1] + 26, 0.5, rot=0)
        elif i == 2:
            capsule(cx, ys[2], 0.5, rot=0)
            a(f'<path d="M{cx-34},{ys[2]+54} L{cx-14},{ys[2]+36} M{cx+34},{ys[2]+54} L{cx+14},{ys[2]+36}" stroke="#fde68a" stroke-width="2.5" stroke-dasharray="3 5"/>')
            a(f'<path d="M{cx+50},{ys[2]-20} L{cx+84},{ys[2]-4}" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 4"/>')
        elif i == 3:
            a(f'<g transform="translate({cx} {ys[3]-10})"><rect x="-26" y="-18" width="52" height="22" rx="5" fill="#e2e8f0" stroke="#64748b" stroke-width="2"/>'
              f'<path d="M-20,-18 L-28,-30 M20,-18 L28,-30" stroke="#94a3b8" stroke-width="3"/>'
              f'<path d="M-18,4 Q-18,22 -22,28 M18,4 Q18,22 22,28" stroke="#fde68a" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.8"/></g>')
            a(f'<path d="M{cx-14},{ys[3]+12} L{cx-14},{ys[3]+54} M{cx+14},{ys[3]+12} L{cx+14},{ys[3]+54}" stroke="#cbd5e1" stroke-width="2"/>')
            rover(cx, ys[3] + 86, 0.4)
        else:
            rover(cx, ys[4] + 22, 0.62)
        label(cx, py + 284, t, "#fde68a", 15.5, 800, "middle")
        para(cx, py + 306, body, cw - 56, 12.5, 500, LIGHT, 1.35, "middle")
        if i:
            a(f'<line x1="{px+cw*i}" y1="{py+30}" x2="{px+cw*i}" y2="{py+ph-110}" stroke="#ffffff" stroke-opacity="0.12" stroke-width="1.5"/>')
    label(px + 24, py + 34, "ENTRY, DESCENT AND LANDING", "#fde68a", 14, 800)
    label(px + pw - 24, py + 34, "radio takes 5 to 20 minutes each way, so it lands alone", LIGHT, 13.5, 600, "end")
    # landers
    y0 = py + ph + 16
    lw = 1130
    lh = 1020 - y0
    card(40, y0, lw, lh, MARS, band=7)
    text(68, y0 + 38, "Landers and rovers that worked", 19, 800, MARS)
    rh = (lh - 60) / len(LANDINGS)
    for i, (yr, name, country, body) in enumerate(LANDINGS):
        y = y0 + 56 + i * rh
        if i:
            rect(68, y - 3, lw - 56, 1.2, LINE, None, 0, 0)
        text(68, y + rh / 2 + 6, yr, 16, 800, shade(MARS, .15))
        para(130, y + rh / 2 - 1, name, 300, 14.5, 800, INK, 1.2)
        text(130, y + rh - 11, country, 12.5, 700, MUTED)
        para(450, y + rh / 2 - 3, body, lw - 450 - 26, 13.5, 400, INK, 1.35)
    # found
    x1 = 40 + lw + 16
    w1 = 1840 - lw - 16
    card(x1, y0, w1, lh - 110, TEAL, band=7)
    text(x1 + 28, y0 + 38, "What they have found", 19, 800, TEAL)
    yy = y0 + 64
    for t, body in FOUND:
        text(x1 + 28, yy + 12, t, 15, 800, shade(TEAL, .15))
        yy = para(x1 + 28, yy + 34, body, w1 - 56, 13.5, 400, INK, 1.38) + 12
    info(x1, y0 + lh - 96, w1, 96, ORANGE, "Still to come", "A sample return is undecided. China plans its own for about 2028.", 13.5)
    footer(11, "Mars 3 (1971) landed but fell silent after seconds; Beagle 2 (2003) and Schiaparelli (2016) were lost. Perseverance's samples are cached for a future mission.")
    end(path)
