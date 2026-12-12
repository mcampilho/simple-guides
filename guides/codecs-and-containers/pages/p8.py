"""Part 8: streaming (segments and adaptive bitrate) and text encoding."""
from core import *
from illustrations import *
from ..local import *

LADDER = [("4K", "15 Mbit/s", 1.0), ("1080p", "5 Mbit/s", 0.72), ("720p", "3 Mbit/s", 0.52), ("480p", "1,5 Mbit/s", 0.36)]
PICK = [3, 2, 1, 1, 2, 1, 0]   # index of the quality chosen for each segment
QCOL = [VIDEO, STREAM, TEAL, SLATE]


def mono(x, y, s, size=12.5, color=INK, weight=600):
    a(f'<text x="{x:.1f}" y="{y:.1f}" font-family="DejaVu Sans Mono, monospace" font-size="{size}" font-weight="{weight}" fill="{color}" xml:space="preserve">{esc(s)}</text>')


def ladder(x, y):
    """Grid of segments x qualities, with the chosen path."""
    sw, rh = 56, 40
    for r, (lab, rate, s) in enumerate(LADDER):
        yy = y + r * (rh + 8)
        text(x, yy + 18, lab, 14.5, 800, QCOL[r], raw=True)
        text(x, yy + 35, rate, 12, 600, MUTED, raw=True)
        for k in range(len(PICK)):
            xx = x + 92 + k * (sw + 6)
            h = rh * (0.45 + 0.55 * s)
            chosen = PICK[k] == r
            shipping_container(xx, yy + rh - h, sw, h, QCOL[r], None, op=1.0 if chosen else 0.25, ribs=chosen)
            if chosen:
                a(f'<rect x="{xx-3}" y="{yy+rh-h-3:.1f}" width="{sw+6}" height="{h+6:.1f}" rx="4" fill="none" stroke="{AMBER}" stroke-width="2.5"/>')
    for k in range(len(PICK)):
        text(x + 92 + k * (56 + 6) + 56 / 2, y + 4 * (rh + 8) + 12, f"{(k)*4}–{(k+1)*4} s", 11.5, 600, MUTED, "middle", raw=True)


def stream_region():
    region(40, 160, 1840, 440, tint(STREAM, .95), tint(STREAM, .6))
    text(68, 202, "STREAMING · A FLEET OF LORRIES INSTEAD OF ONE SHIP", 17, 800, shade(STREAM, .1), extra='letter-spacing="1.5"')
    para(68, 232, "The video goes in chunks, and each chunk rides in a bigger or smaller lorry depending on the road.", 1140, 16, 600, INK, 1.35)
    ladder(68, 262)
    text(68 + 92, 486, "4-second segments, each prepared in several qualities", 12.5, 600, MUTED, style="italic")
    # road with lorries
    rx0, rx1, ry = 650, 1210, 440
    road(rx0, rx1, ry)
    for k, (q, xx, s) in enumerate(((1, 660, 0.48), (2, 815, 0.42), (1, 955, 0.48))):
        truck(xx, ry, s, cab=shade(STREAM, .1), box=QCOL[q], label=LADDER[q][0], length=200)
    tv(1160, 330, INK, 1.1)
    text(1160, 404, "the player", 13.5, 700, INK, "middle")
    # buffer
    bx, by = 1010, 294
    text(bx - 330, by - 4, "buffer", 13.5, 800, STREAM)
    for k in range(6):
        fill = STREAM if k < 4 else "#fff"
        a(f'<rect x="{bx-330+k*30}" y="{by+6}" width="26" height="22" rx="4" fill="{fill}" stroke="{STREAM}" stroke-width="1.5"/>')
    para(bx - 140, by + 8, "A few seconds already downloaded. If it empties, the spinner appears.", 220, 12.5, 600, MUTED, 1.3)
    # manifest and protocols (right)
    cx = 1240
    card(cx, 186, 616, 392, STREAM)
    text(cx + 26, 224, "HLS and DASH: the manifest", 19, 800, STREAM)
    para(cx + 26, 252, "They're the fleet's rules. Segments travel in fMP4 or TS containers and the manifest is a text file.", 560, 14, 400, INK, 1.4)
    rect(cx + 26, 300, 564, 118, "#1e293b", None, 0, 8)
    for k, (ln, c) in enumerate([("#EXTM3U", "#cbd5e1"), ("#EXT-X-STREAM-INF:BANDWIDTH=5000000", "#a5b4fc"),
                                 ("1080p/playlist.m3u8", "#a7f3d0"), ("#EXT-X-STREAM-INF:BANDWIDTH=3000000", "#a5b4fc"),
                                 ("720p/playlist.m3u8", "#a7f3d0")]):
        mono(cx + 40, 322 + k * 20, ln, 12.5, c)
    rows = [("HLS", ".m3u8", "Apple, 2009. iPhone, Safari and many TVs."),
            ("MPEG-DASH", ".mpd", "ISO standard from 2012. YouTube and Netflix.")]
    for k, (n, e, d) in enumerate(rows):
        yy = 448 + k * 56
        text(cx + 26, yy + 6, n, 16, 800, INK, raw=True)
        ext_pill(cx + 140, yy + 1, e, STREAM, 12.5)
        para(cx + 220, yy + 6, d, 370, 13.5, 400, INK, 1.35)


def step_row():
    steps = [("Cut", "Segments a few seconds long."),
             ("Prepare sizes", "Each segment in several qualities."),
             ("Manifest", "A list says where each one is."),
             ("Adapt", "Measures the network, picks the next.")]
    x = 640
    for k, (t, d) in enumerate(steps):
        xx = x + (k % 2) * 300
        yy = 496 + (k // 2) * 50
        badge(xx + 12, yy + 2, k + 1, STREAM, 12, 13)
        text(xx + 32, yy + 7, t, 14.5, 800, STREAM)
        text(xx + 32, yy + 26, d, 12.5, 400, INK)


def ascii_card(x, y, w, h):
    card(x, y, w, h, TXT)
    text(x + 26, y + 40, "Even letters are encoded", 19, 800, TXT)
    para(x + 26, y + 68, "A text file is a list of numbers. The ASCII table (1963) has 128: unaccented letters, digits and symbols.", w - 52, 14, 400, INK, 1.4)
    # A = 65
    cx, cy = x + 26, y + 124
    rect(cx, cy, 70, 70, tint(TXT, .88), TXT, 1.5, 10)
    text(cx + 35, cy + 50, "A", 40, 800, TXT, "middle", raw=True)
    for k, (v, lab) in enumerate((("65", "decimal"), ("0x41", "hexadecimal"), ("01000001", "bits"))):
        xx = cx + 100
        yy = cy + 14 + k * 24
        mono(xx, yy + 4, v, 15, INK, 800)
        text(xx + 104, yy + 4, lab, 12.5, 600, MUTED)
    para(x + 26, y + 236, "For accents, each country made its own 256-character table, such as Latin-1. The same number could be 'ç' in one place and another letter elsewhere.", w - 52, 14, 400, INK, 1.4)
    for k, (rng, lab) in enumerate((("48–57", "0 to 9"), ("65–90", "A to Z"), ("97–122", "a to z"))):
        xx = x + 26 + k * 180
        rect(xx, y + h - 66, 168, 44, tint(TXT, .9), None, 0, 8)
        mono(xx + 12, y + h - 38, rng, 14, shade(TXT, .2), 800)
        text(xx + 92, y + h - 38, lab, 14, 700, INK)


def utf8_card(x, y, w, h):
    card(x, y, w, h, TXT)
    text(x + 26, y + 40, "UTF-8: one table for every language", 19, 800, TXT)
    para(x + 26, y + 68, "Unicode gives a number to over 150,000 characters. UTF-8 packs them into 1 to 4 bytes: English stays the same as ASCII.", w - 52, 14, 400, INK, 1.4)
    rows = [("A", [("41", "")], "1 byte"), ("é", [("C3", ""), ("A9", "")], "2 bytes"),
            ("€", [("E2", ""), ("82", ""), ("AC", "")], "3 bytes"), ("☺", [("F0", ""), ("9F", ""), ("98", ""), ("80", "")], "4 bytes")]
    for k, (ch, bs, lab) in enumerate(rows):
        yy = y + 136 + k * 50
        if ch == "☺":
            a(f'<circle cx="{x+46}" cy="{yy-1}" r="13" fill="#fde047" stroke="#ca8a04" stroke-width="1.5"/>')
            a(f'<circle cx="{x+41}" cy="{yy-4}" r="1.8" fill="#713f12"/><circle cx="{x+51}" cy="{yy-4}" r="1.8" fill="#713f12"/>')
            a(f'<path d="M{x+39} {yy+3} q7 6 14 0" fill="none" stroke="#713f12" stroke-width="1.8" stroke-linecap="round"/>')
        else:
            text(x + 46, yy + 9, ch, 26, 800, INK, "middle", raw=True)
        ex = hexbytes(x + 80, yy - 4, [(b, "") for b, _ in bs], TXT, 14)
        text(ex + 10, yy + 1, lab, 13, 700, MUTED)
    text(x + 26, y + h - 20, "emoji: U+1F600, packed into 4 bytes", 12.5, 600, MUTED, style="italic")


def mojibake_card(x, y, w, h):
    card(x, y, w, h, LOSSY)
    text(x + 26, y + 40, "Mojibake: opening with the wrong table", 19, 800, LOSSY)
    para(x + 26, y + 68, "If UTF-8 text is read as Latin-1, each accented letter turns into two strange characters.", w - 52, 14, 400, INK, 1.4)
    bx, by = x + 26, y + 118
    rect(bx, by, w - 52, 64, tint(TXT, .9), TXT, 1.5, 10)
    text(bx + 18, by + 26, "saved as UTF-8", 12.5, 700, MUTED)
    text(bx + 18, by + 52, "ação", 22, 800, INK, raw=True)
    hexbytes(bx + 150, by + 32, [("61", "a"), ("C3", ""), ("A7", "ç"), ("C3", ""), ("A3", "ã"), ("6F", "o")], TXT, 13)
    arrow(x + w / 2, by + 72, x + w / 2, by + 96, MUTED, 2)
    rect(bx, by + 104, w - 52, 64, tint(LOSSY, .92), LOSSY, 1.5, 10)
    text(bx + 18, by + 130, "read as Latin-1", 12.5, 700, MUTED)
    text(bx + 18, by + 156, "aÃ§Ã£o", 22, 800, LOSSY, raw=True)
    para(x + 26, y + h - 40, "Fix: always save as UTF-8 and say so (for example, <meta charset=\"utf-8\">).", w - 52, 13.5, 700, INK, 1.35)


def build(path):
    begin()
    header(8, "Streaming and text", "Shipping in chunks over the network, and how letters become bytes", STREAM)
    stream_region()
    step_row()
    section(40, 636, "TEXT ENCODING · THE SAME BYTE CAN BE DIFFERENT LETTERS DEPENDING ON THE TABLE", TXT)
    ascii_card(40, 654, 600, 366)
    utf8_card(660, 654, 600, 366)
    mojibake_card(1280, 654, 600, 366)
    footer(8, "HLS: RFC 8216. UTF-8: RFC 3629. Ladder bitrates are typical examples for H.264.")
    end(path)
