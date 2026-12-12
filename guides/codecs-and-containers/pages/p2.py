"""Part 2: vacuum or concentrate (lossless and lossy)."""
from core import *
from illustrations import *
from ..local import *

LOSSLESS_TRICKS = [
    ("Count repeats", "Instead of storing the same thing many times, store how many times it repeats. This is RLE."),
    ("Point backwards", "When a chunk has already appeared, store only where it is and how much to copy. This is LZ77, used in ZIP, gzip and PNG."),
    ("Short codes for common things", "Frequent symbols get short codes and rare ones get long codes, as in Morse. This is Huffman coding."),
]
LOSSY_TRICKS = [
    ("Hidden sounds", "A quiet sound right next to a loud one can't be heard. The audio codec doesn't even store it: this is masking."),
    ("Less colour than light", "Eyes notice brightness more than colour. Colour is stored at a lower resolution: this is chroma subsampling."),
    ("Round off fine detail", "The image is split into blocks and turned into patterns (DCT). The finest patterns are rounded off or thrown away."),
]


def rle_demo(x, y):
    seq = [AUDIO] * 6 + [AMBER] * 3
    for k, c in enumerate(seq):
        a(f'<rect x="{x+k*22}" y="{y}" width="20" height="20" rx="3" fill="{c}"/>')
    arrow(x + 206, y + 10, x + 246, y + 10, MUTED, 2)
    for k, (n, c) in enumerate(((6, AUDIO), (3, AMBER))):
        xx = x + 258 + k * 62
        text(xx, y + 16, str(n), 17, 800, INK, raw=True)
        a(f'<rect x="{xx+14}" y="{y}" width="20" height="20" rx="3" fill="{c}"/>')


def lz_demo(x, y):
    text(x, y + 15, "banana banana", 16, 700, INK, raw=True)
    arrow(x + 122, y + 10, x + 148, y + 10, MUTED, 2)
    text(x + 156, y + 15, "banana", 16, 700, INK, raw=True)
    ext_pill(x + 216, y + 9, T("back 7, copy 6"), LOSSLESS, 12.5)


def huff_demo(x, y):
    for k, (ch, code) in enumerate((("a", "0"), ("n", "10"), ("b", "110"), ("z", "11110"))):
        xx = x + k * 90
        text(xx, y + 15, ch, 18, 800, INK, raw=True)
        text(xx + 16, y + 15, "= " + code, 15, 700, LOSSLESS, raw=True)


def mask_demo(x, y):
    bars = [12, 16, 46, 14, 10, 34, 8]
    for k, h in enumerate(bars):
        c = LOSSY if k in (1, 3) else AUDIO
        op = 0.3 if k in (1, 3) else 1
        a(f'<rect x="{x+k*24}" y="{y+24-h}" width="18" height="{h}" rx="2" fill="{c}" opacity="{op}"/>')
    text(x + 180, y + 20, "light pink: inaudible", 13.5, 600, MUTED, style="italic")


def chroma_demo(x, y):
    for k in range(8):
        a(f'<rect x="{x+(k%4)*13}" y="{y-6+(k//4)*13}" width="12" height="12" fill="{["#334155","#64748b","#94a3b8","#cbd5e1"][k%4]}"/>')
    text(x + 62, y + 12, "+", 18, 800, MUTED, raw=True)
    for k in range(2):
        a(f'<rect x="{x+82+k*26}" y="{y-6}" width="25" height="25" fill="{[LOSSY, AMBER][k]}" opacity="0.8"/>')
    text(x + 150, y + 12, "fine brightness, blocky colour", 13.5, 600, MUTED, style="italic")


def dct_demo(x, y):
    for i in range(4):
        for j in range(4):
            v = max(0, 1 - (i + j) * 0.3)
            keep = i + j < 3
            fill = LOSSY if keep else "#e5e7eb"
            a(f'<rect x="{x+j*15}" y="{y-14+i*12}" width="14" height="11" fill="{fill}" opacity="{0.25 + 0.75 * v if keep else 1:.2f}"/>')
    text(x + 72, y + 12, "fine patterns rounded to zero", 13.5, 600, MUTED, style="italic")


def build(path):
    begin()
    header(2, "Vacuum-packed or concentrated", "There are two ways to pack: losing nothing, or throwing away what you'd barely notice", LOSSY)
    cols = [(40, LOSSLESS, "LOSSLESS · VACUUM BAG", "Remove the air, not the clothes: when unpacked, the bits come back exactly the same.",
             LOSSLESS_TRICKS, [rle_demo, lz_demo, huff_demo], "Used in ZIP, 7z, PNG, GIF and FLAC. Ideal for text, programs and graphics."),
            (970, LOSSY, "LOSSY · JUICE CONCENTRATE", "Remove the water: much more fits, but the reconstituted juice is no longer the original.",
             LOSSY_TRICKS, [mask_demo, chroma_demo, dct_demo], "Used in MP3, AAC, Opus, JPEG, WebP, AVIF, H.264 and AV1. Ideal for sound, photos and video.")]
    for (x0, c, title, sub, tricks, demos, use) in cols:
        region(x0, 160, 910, 590, tint(c, .94), tint(c, .55))
        if c == LOSSLESS:
            vacuum_bag(x0 + 840, 214, 70, 64, c)
        else:
            concentrate(x0 + 840, 216, 1.15, c)
        text(x0 + 28, 202, title, 17, 800, shade(c, .1), extra='letter-spacing="1.5"')
        para(x0 + 28, 232, sub, 760, 16.5, 600, INK, 1.35)
        for i, ((t, d), demo) in enumerate(zip(tricks, demos)):
            y = 286 + i * 140
            card(x0 + 20, y, 870, 128, c)
            text(x0 + 46, y + 34, t, 18, 800, shade(c, .1))
            para(x0 + 46, y + 62, d, 440, 14.5, 400, INK, 1.38)
            demo(x0 + 500, y + 48)
        text(x0 + 28, 730, use, 15, 700, shade(c, .15))
    # how much is saved
    rect(40, 772, 1180, 252, "#fff", LINE, 2, 18)
    text(68, 810, "A 3-minute song in each packaging", 19, 800, INK)
    bitrate_bars(68, 828, 1130, [
        ("WAV (PCM, uncompressed)", 0, 31.8, SLATE, "31.8 MB"),
        ("FLAC (lossless)", 16, 22, LOSSLESS, "about 16 to 22 MB"),
        ("MP3 at 320 kbit/s", 0, 7.2, LOSSY, "7.2 MB"),
        ("AAC at 128 kbit/s", 0, 2.9, LOSSY, "2.9 MB"),
        ("Opus at 96 kbit/s", 0, 2.2, LOSSY, "2.2 MB"),
    ], 40, rh=36, label_w=260)
    card(1240, 772, 640, 252, LOSSY)
    text(1270, 812, "You can't concentrate twice", 19, 800, LOSSY)
    para(1270, 842, "Each new lossy compression throws away a bit more. And converting an MP3 to FLAC doesn't bring back what was lost: it just vacuum-packs a juice that was already concentrated.", 590, 15.5, 400, INK, 1.42)
    para(1270, 942, "Rule of thumb: keep the original lossless and make lossy copies for sharing.", 590, 15.5, 700, INK, 1.42)
    footer(2, "Sizes calculated from the bitrate (bits per second × duration); FLAC varies with the music.")
    end(path)
