"""Computer security: colours with a meaning and small page blocks."""
from core.palette import (INK, MUTED, LINE, RED, ORANGE, AMBER, BLUE, GREEN, TEAL, PURPLE,
                           INDIGO, VIOLET, OCHRE, TURQUOISE, PINK, SLATE, BROWN)
from core.svg import a, text, para, rect, badge, T, tw
from illustrations.biology import tint, shade

# colours with a meaning in this guide
SYM, ASYM, SIGN, CERT = TEAL, PURPLE, OCHRE, GREEN
HASH, AUTH, TLS, ATTACK = INDIGO, ORANGE, BLUE, RED
SAFE, WOOD = GREEN, BROWN


def step(n, x, y, w, title, body, color, size=15):
    """Numbered step: returns the y that follows."""
    badge(x + 20, y + 6, n, color, 18, 19)
    yy = para(x + 52, y + 13, title, w - 52, 18, 800, color, 1.25)
    return para(x + 52, yy + 6, body, w - 52, size, 400, INK, 1.4) + 16


def section(x, y, label, color=MUTED):
    text(x, y, label, 15, 800, color, extra='letter-spacing="2"')


def info(x, y, w, h, color, title, body, size=14.5):
    """White card with a colour band, title and text. Returns the y after the text."""
    from core.layout import card
    card(x, y, w, h, color)
    yy = para(x + 28, y + 38, title, w - 56, 18.5, 800, color, 1.25)
    return para(x + 28, yy + 8, body, w - 56, size, 400, INK, 1.42)


def analogy(x, y, w, h, real, house, color):
    """Strip 'in the house <-> on the computer'."""
    rect(x, y, w, h, tint(color, .9), None, 0, 14)
    hw = (w - 60) / 2
    text(x + 22, y + 28, "IN THE HOUSE", 12.5, 800, shade(color, .2), extra='letter-spacing="1.5"')
    para(x + 22, y + 52, house, hw - 10, 15, 600, INK, 1.38)
    text(x + w / 2 + 8, y + h / 2 + 8, "↔", 26, 800, color, "middle", raw=True)
    text(x + w / 2 + 38, y + 28, "ON THE COMPUTER", 12.5, 800, shade(color, .2), extra='letter-spacing="1.5"')
    para(x + w / 2 + 38, y + 52, real, hw - 10, 15, 600, INK, 1.38)


def scene(x, y, w, h, color=None, fill="#eef6ff", ground=True):
    """Scene panel with a light sky and ground."""
    rect(x, y, w, h, fill, None, 0, 18)
    if ground:
        a(f'<path d="M{x},{y+h-42} H{x+w} V{y+h-18} Q{x+w},{y+h} {x+w-18},{y+h} H{x+18} Q{x},{y+h} {x},{y+h-18} Z" fill="#e2e8f0"/>')
        a(f'<rect x="{x}" y="{y+h-42}" width="{w}" height="3" fill="#cbd5e1"/>')


# real values calculated once (AES-GCM with a sample key; BLAKE3), to avoid depending on libraries
# (the keys are the message in each language, as the page shows it)
AES_DEMO = {
    "Olá Bruno, o código é 4721": "41d0767f956ef1c866c78515770cf25a61273f3447a1a386a0aa84b1f49770480c7747dd491683225443631adf",
    "Hi Bruno, the code is 4721": "46d5959cc759edd22488dd5d7d0cf2f6b626763a5ba15418b2afe265d00154b79d30389d3a333ca47aa6",
    "Hola Bruno, el código es 4721": "46d3d9bf956ef1c866c785157d40b1fa11f0323a4fee404af3be87b4f7cec67ca53e1acd0a0fa87c23a73dde027b",
}
BLAKE3_DEMO = {
    "Pagar 100 € ao Bruno": "327091540bea2b1ae6e18d3212fd004b8665c59fcb3a5854fecb1986aaf8791d",
    "Pagar 900 € ao Bruno": "84c71a0f8b0967a4791b24c21b4d3c69c0598269e86c70e981f5e02cd0ee2e7d",
    "Pay €100 to Bruno": "8873feb35bcd49da5c058414b08c68899b3818a68480334c2a559ddfc9c7e85c",
    "Pay €900 to Bruno": "f108aeace2cd6cabe7bf2df2397811b47c6cafcd26c4d4de3c2440792acaa994",
    "Pagar 100 € a Bruno": "ce39013f79a6075555f0cb34c04b49274ddaea96492b1c16daf8f8a50771b16c",
    "Pagar 900 € a Bruno": "c4a9ff89a215543fdaf3592d3156d79ed35498992770b26249798dd9d2dfe1f2",
}


def mono(x, y, s, size=15, color=INK, anchor="start", weight=600):
    """Monospaced text (not translated)."""
    from core.svg import esc
    a(f'<text x="{x:.1f}" y="{y:.1f}" font-family="DejaVu Sans Mono, monospace" font-size="{size}" '
      f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}" xml:space="preserve">{esc(s)}</text>')


def chest(cx, cy, s=1.0, color="#92400e", lock="#0e7490"):
    """Locked chest/box with a padlock."""
    w, h = 90 * s, 60 * s
    x, y = cx - w / 2, cy - h / 2
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{8*s:.1f}" fill="{color}"/>')
    a(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h*0.38:.1f}" rx="{8*s:.1f}" fill="{shade(color, .2)}"/>')
    for fx in (0.18, 0.82):
        a(f'<rect x="{x+w*fx-4*s:.1f}" y="{y:.1f}" width="{8*s:.1f}" height="{h:.1f}" fill="#fcd34d" opacity="0.8"/>')
    from illustrations.security import padlock
    padlock(cx, cy + 6 * s, 0.55 * s, lock)


def clabel(cx, top, h, t, maxw, size=15, color=INK, weight=800, lh=1.25):
    """Text centred (horizontally and vertically) in a box with top at top and height h."""
    from core.svg import wrap
    lines = wrap(t, maxw, size, weight)
    y0 = top + h / 2 - (len(lines) - 1) * size * lh / 2 + size * 0.35
    for i, ln in enumerate(lines):
        text(cx, y0 + i * size * lh, ln, size, weight, color, "middle", raw=True)
