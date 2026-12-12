"""Part 8: the private era: commercial companies and reusable rockets."""
from core import *
from illustrations import *
from ..local import *

STEPS = [("Launch", "A Falcon 9 lifts off with nine engines on its first stage and a crew capsule on top."),
         ("Separation", "After about two and a half minutes the first stage drops away; the second stage carries the capsule on."),
         ("Landing", "The booster flips, fires its engines to slow down and lands on legs, on land or on a ship at sea."),
         ("Fly again", "After inspection the same booster flies again. The record is 37 flights (August 2026).")]

MILESTONES = [("2004", "SpaceShipOne: first private flight to space"),
              ("Dec 2015", "A Falcon 9 booster lands upright"),
              ("Mar 2017", "First reflight of an orbital booster"),
              ("30 May 2020", "Crew Dragon takes astronauts to the ISS"),
              ("Sep 2021", "Inspiration4: first all-civilian crew"),
              ("Apr 2022", "Axiom-1: first fully private ISS crew"),
              ("Aug 2026", "A booster flies for the 37th time")]

PLAYERS = [("SpaceX · 2002", PRIVATE, "Falcon 9 and Falcon Heavy, the Crew Dragon capsule and Starship, a giant fully reusable rocket still in testing."),
           ("Blue Origin · 2000", INDIGO, "New Shepard takes passengers just above 100 km and lands upright. New Glenn is a large rocket with a reusable first stage."),
           ("Boeing · Starliner", BLUE, "A crew capsule that made its first crewed test flight in 2024. It returned empty after problems with its thrusters."),
           ("Axiom Space", TEAL, "Organises private missions to the ISS and is building commercial modules for a future station."),
           ("Virgin Galactic", RED, "A rocket plane dropped from a carrier aircraft, offering a few minutes of weightlessness at the edge of space.")]


def build(path):
    begin()
    header(8, "The private era", "Space agencies became customers, and rockets that land and fly again made launches cheaper", PRIVATE)
    # ---- reuse diagram
    space(40, 160, 960, 600, seed=81)
    a('<rect x="40" y="520" width="300" height="40" fill="#334155"/>')
    a('<rect x="340" y="520" width="660" height="40" fill="#1e40af"/>')
    a('<path d="M360,534 q14,-8 28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0 t28,0" fill="none" stroke="#60a5fa" stroke-width="2" opacity="0.6"/>')
    a('<rect x="640" y="508" width="210" height="14" rx="3" fill="#94a3b8"/><rect x="655" y="498" width="40" height="10" fill="#64748b"/>')
    a('<path d="M170,396 C 205,270 280,232 330,214 S 560,170 850,172" fill="none" stroke="#fde68a" stroke-width="3" stroke-dasharray="9 7"/>')
    a('<path d="M330,214 C 430,120 640,130 740,330" fill="none" stroke="#fb923c" stroke-width="3" stroke-dasharray="9 7" marker-end="url(#ah-fde68a)"/>')
    a('<path d="M740,548 C 560,590 330,590 180,550" fill="none" stroke="#86efac" stroke-width="3" stroke-dasharray="9 7" marker-end="url(#ah-fde68a)"/>')
    rocket(168, 440, 0.82, rot=0, fire=True)
    booster(330, 214, 0.42, rot=38)
    capsule(868, 172, 0.5, rot=88)
    booster(742, 430, 0.82, rot=0, fire=True)
    for n, bx, by in [(1, 100, 470), (2, 392, 224), (3, 840, 430), (4, 470, 592)]:
        badge(bx, by, n, PRIVATE, 15, 16)
    label(520, 622, "back on the ground: inspected, refuelled and ready to go", "#86efac", 13, 700, "middle")
    cw4 = (960 - 40 - 3 * 10) / 4
    for k, (title, body) in enumerate(STEPS):
        x = 60 + k * (cw4 + 10)
        rect(x, 640, cw4, 106, "#0f1d44", "#334155", 1.5, 12)
        badge(x + 22, 664, k + 1, PRIVATE, 12, 13)
        text(x + 42, 669, title, 14, 800, "#fde68a")
        para(x + 12, 694, body, cw4 - 22, 12, 400, LIGHT, 1.32)
    # ---- right column
    x0, w = 1020, 860
    card(x0, 160, w, 176, PRIVATE)
    text(x0 + 28, 198, "From agency to customer", 18.5, 800, PRIVATE)
    para(x0 + 28, 226, "Before: space agencies designed, owned and flew the rockets, and most were used once. Now: the agency says what it needs, companies compete to provide it and the agency buys the service. After the Shuttle retired in 2011, NASA paid for seats on Soyuz until Crew Dragon began flying astronauts in 2020.", w - 56, 15.5, 400, INK, 1.42)
    card(x0, 352, w, 170, ORANGE)
    text(x0 + 28, 390, "Cost to put 1 kg in low Earth orbit (approximate)", 18.5, 800, ORANGE)
    bw = w - 56 - 160 - 150
    for k, (name, val, col) in enumerate([("Space Shuttle", 54500, SLATE), ("Falcon 9", 2700, PRIVATE)]):
        y = 410 + k * 54
        text(x0 + 28, y + 28, name, 15, 800, INK)
        rect(x0 + 170, y + 4, max(8, bw * val / 54500), 34, col, None, 0, 8)
        text(x0 + 170 + max(8, bw * val / 54500) + 12, y + 28, f"US$ {val:,}", 16, 800, shade(col, .1), raw=True)
    card(x0, 538, w, 222, TEAL)
    text(x0 + 28, 576, "Milestones", 18.5, 800, TEAL)
    for k, (d, t) in enumerate(MILESTONES):
        cx = x0 + 28 + (k // 4) * 420
        cy = 612 + (k % 4) * 34
        text(cx, cy, d, 14, 800, TEAL)
        text(cx + 114, cy, t, 14, 400, INK)    # ---- players
    section(64, 790, "WHO IS FLYING", MUTED)
    cw5 = (1840 - 4 * 14) / 5
    for k, (name, col, body) in enumerate(PLAYERS):
        info(40 + k * (cw5 + 14), 806, cw5, 214, col, name, body, 16)
    footer(8, "Cost figures are rough estimates and vary by source, payload and year. Starship, Starliner and others are still being developed.")
    end(path)
