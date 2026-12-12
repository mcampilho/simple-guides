"""Cover."""
from core import *
from core.layout import GUIDE
from illustrations import *
from ..local import *

PARTS = [(1, "Pack and ship", "Codec and container: the difference in one picture", SLATE),
         (2, "Vacuum-packed or concentrated", "Lossless and lossy compression", LOSSY),
         (3, "Audio", "PCM, FLAC, MP3, AAC, AC-3, Vorbis and Opus", AUDIO),
         (4, "Images", "PNG, GIF, JPEG, WebP, HEIF, AVIF, JPEG XL and SVG", IMAGE),
         (5, "Video", "I, P and B frames; from MPEG-2 to AV1", VIDEO),
         (6, "The containers", "MP4, MKV, WebM, M4A, Ogg and file signatures", RED),
         (7, "Archives and documents", "ZIP, 7z, tar.gz, PDF and SVG", ARCHIVE),
         (8, "Streaming and text", "Video in slices, ASCII and UTF-8", STREAM),
         (9, "Which one to choose?", "Licences, compatibility and choices", TEAL)]
KEY = [("Goods", "the original content", SLATE), ("Packing machine", "the encoder", BLUE),
       ("Unpack", "the decoder", TEAL), ("Vacuum bag", "lossless compression", LOSSLESS),
       ("Juice concentrate", "lossy compression", LOSSY), ("Shipping container", "the container (file)", RED),
       ("Cargo manifest", "the metadata", BROWN), ("Fleet of lorries", "streaming", STREAM)]


def build(path):
    begin()
    a(f'<circle cx="1780" cy="110" r="250" fill="{BLUE}" fill-opacity="0.05"/>')
    a(f'<circle cx="1590" cy="-40" r="190" fill="{ORANGE}" fill-opacity="0.05"/>')
    title = T(GUIDE["name"]).split(" · ")[0]
    text(64, 96, "AN ILLUSTRATED GUIDE TO DIGITAL FORMATS", 16, 800, BLUE, extra='letter-spacing="3"')
    text(60, 190, title, 88, 800, INK, raw=True)
    text(64, 240, "How computers pack sound, images and video and ship them in files", 27, 500, MUTED)
    # scene: factory, ship and lorry
    machine(170, 520, 150, 120, BLUE, "encode")
    parcel(60, 504, 30, 26)
    vacuum_bag(282, 500, 40, 34, LOSSLESS)
    wl = 492
    ship(430, wl, 880, stacks=[
        [(PURPLE, ".mp3"), (GREEN, ".png")],
        [(BLUE, ".mp4"), (RED, ".mkv"), (AMBER, ".zip")],
        [(GREEN, ".avif"), (BROWN, ".pdf")],
        [(OCHRE, ".7z"), (PURPLE, ".m4a"), (BLUE, ".webm")],
        [(TEAL, ".svg"), (GREEN, ".jpg")],
    ])
    road(1360, 1900, 528)
    truck(1390, 528, 1.0, BLUE, RED, ".mkv", 220)
    # index
    text(64, 588, "IN THIS GUIDE", 15, 800, MUTED, extra='letter-spacing="2"')
    n, g = 9, 12
    cw = (1840 - (n - 1) * g) / n
    for i, (k, t, d, c) in enumerate(PARTS):
        x, y = 40 + i * (cw + g), 604
        card(x, y, cw, 236, c, band=8)
        badge(x + 38, y + 50, k, c, 22, 22)
        yy = para(x + 20, y + 102, t, cw - 34, 17, 800, INK, 1.25)
        para(x + 20, yy + 6, d, cw - 34, 13.5, 500, MUTED)
    rect(40, 856, 1840, 150, "#fff", LINE, 2, 18)
    text(68, 892, "The analogy in eight pieces", 20, 800, INK)
    for i, (k, v, c) in enumerate(KEY):
        x = 68 + (i % 4) * 455
        y = 936 + (i // 4) * 48
        wk = tw(k, 15, 800) + 26
        rect(x, y - 21, wk, 30, c, None, 0, 15)
        text(x + wk / 2, y - 1, k, 15, 800, "#fff", "middle")
        text(x + wk + 10, y - 1, "= " + T(v), 15.5, 500, INK, raw=True)
    end(path)
