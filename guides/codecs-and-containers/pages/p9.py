"""Part 9: which one to choose (cheat sheet, licences, tools and sources)."""
from core import *
from illustrations import *
from ..local import *

C9 = VIOLET

# (use, [(extension or codec, colour)], note)
CHEAT = [
    ("Photos on a website", [("AVIF", IMAGE), ("WebP", IMAGE), ("JPEG", IMAGE)], "keep JPEG as a fallback"),
    ("Logos and icons", [("SVG", DOC), ("PNG", IMAGE)], "vector whenever possible"),
    ("Screenshots and diagrams", [("PNG", IMAGE), ("WebP", IMAGE)], "lossless"),
    ("Keeping music with no loss", [("FLAC", AUDIO), ("ALAC", AUDIO)], "ALAC in the Apple world"),
    ("Music on your phone", [("AAC", AUDIO), ("Opus", AUDIO), ("MP3", AUDIO)], "128 to 256 kbit/s"),
    ("Podcasts and calls", [("Opus", AUDIO), ("AAC", AUDIO)], "voice copes with low bitrates"),
    ("Video anyone can open", [(".mp4", ORANGE), ("H.264", VIDEO), ("AAC", AUDIO)], "the safest combination"),
    ("Films with several subtitle tracks", [(".mkv", ORANGE), ("HEVC", VIDEO), ("AV1", VIDEO)], "one container, many tracks"),
    ("Video on a website", [("AV1", VIDEO), ("VP9", VIDEO), ("H.264", VIDEO)], "with H.264 as a fallback"),
    ("Documents to send", [("PDF", DOC)], "PDF/A for archiving"),
    ("Bundling a folder", [(".zip", ARCHIVE), (".7z", ARCHIVE)], "ZIP opens everywhere"),
    ("Text and code", [("UTF-8", TXT)], "always"),
]

FREE = ["AV1", "VP9", "Opus", "Vorbis", "FLAC", "MP3", "PNG", "WebP", "AVIF", "JPEG XL", "Matroska", "Ogg"]
PAID = ["H.264", "HEVC", "VVC", "AAC", "HEIC"]

SOURCES = [
    ("RFC 1951", "DEFLATE, the compression in ZIP and PNG (1996)"),
    ("RFC 3629", "UTF-8 (2003)"),
    ("RFC 6716", "Opus (2012)"),
    ("RFC 8216", "HTTP Live Streaming, HLS (2017)"),
    ("RFC 9559", "Matroska (2024)"),
    ("ISO/IEC 14496-12", "ISO Base Media File Format, the basis of MP4"),
    ("W3C", "Portable Network Graphics (PNG) Specification"),
    ("AOMedia", "AV1 Bitstream and Decoding Process Specification (2019)"),
    ("ISO 32000-2", "PDF 2.0"),
    ("Fraunhofer IIS", "end of the MP3 licensing programme (April 2017)"),
    ("Ohm et al., 2012", "efficiency comparison of HEVC and H.264, IEEE TCSVT"),
    ("Chromium Blog", "JPEG XL support in Chrome (October 2026)"),
]


def cheat_panel(x, y, w, h):
    card(x, y, w, h, C9)
    text(x + 28, y + 40, "Cheat sheet: which packaging for each journey", 20, 800, C9)
    rh = (h - 76) / len(CHEAT)
    for k, (use, picks, note) in enumerate(CHEAT):
        yy = y + 62 + k * rh
        if k % 2 == 0:
            a(f'<rect x="{x+16}" y="{yy:.1f}" width="{w-32}" height="{rh:.1f}" rx="6" fill="#f6f4fd"/>')
        text(x + 30, yy + rh / 2 + 5, use, 15, 700, INK)
        px = x + 380
        for lab, c in picks:
            px += ext_pill(px, yy + rh / 2, lab, c, 13.5) + 8
        text(x + 720, yy + rh / 2 + 5, note, 13.5, 600, MUTED)


def licence_panel(x, y, w, h):
    card(x, y, w, h, LOSSLESS)
    text(x + 28, y + 40, "Licences: who charges for the packaging", 20, 800, INK)
    para(x + 28, y + 68, "Some codecs are patented, and device or software makers pay for every copy. Others are royalty-free.", w - 56, 14, 400, INK, 1.4)

    def pills(px0, py, items, c):
        px, row = px0, 0
        for it in items:
            wpx = tw(it, 13.5, 800) + 16
            if px + wpx > x + w - 28:
                px, row = px0, row + 1
            ext_pill(px, py + row * 34, it, c, 13.5)
            px += wpx + 8
        return py + row * 34
    text(x + 28, y + 142, "ROYALTY-FREE", 13, 800, shade(LOSSLESS, .1), extra='letter-spacing="1.5"')
    end_y = pills(x + 28, y + 170, FREE, LOSSLESS)
    yy = end_y + 54
    text(x + 28, yy, "PAID PATENTS", 13, 800, shade(AMBER, .2), extra='letter-spacing="1.5"')
    pills(x + 28, yy + 28, PAID, AMBER)
    bullets(x + 28, yy + 76, [
        "MP3 became free in 2017, when its patents expired.",
        "Viewers don't pay directly, but licences decide what browsers support.",
        "That's why the web bets on AV1, VP9 and Opus, and cameras and TVs on H.264 and HEVC.",
    ], w - 56, 13.5, INK, LOSSLESS)
    rect(x + 28, y + h - 116, w - 56, 92, tint(C9, .92), None, 0, 12)
    text(x + 48, y + h - 84, "If in doubt, the most compatible", 16, 800, C9)
    para(x + 48, y + h - 58, "JPEG for photos, MP3 or AAC for sound and MP4 with H.264 for video: they open on practically anything.", w - 96, 14, 400, INK, 1.38)


def tools_panel(x, y, w, h):
    card(x, y, w, h, ORANGE)
    text(x + 28, y + 40, "To peek inside the container", 19, 800, ORANGE)
    tools = [("MediaInfo", "shows codecs, bitrates and tracks of any file"),
             ("ffprobe", "the same on the command line (comes with FFmpeg)"),
             ("VLC", "plays almost anything; Tools › Codec Information"),
             ("file", "reads the magic number and tells you what the file is")]
    for k, (n, d) in enumerate(tools):
        yy = y + 80 + k * 50
        ext_pill(x + 28, yy, n, ORANGE, 13.5)
        para(x + 150, yy + 5, d, w - 178, 13.5, 400, INK, 1.3)


def sources_panel(x, y, w, h):
    card(x, y, w, h, SLATE)
    text(x + 28, y + 40, "Sources", 19, 800, INK)
    half = (len(SOURCES) + 1) // 2
    for k, (s, d) in enumerate(SOURCES):
        cx = x + 28 + (k // half) * (w - 56) / 2
        yy = y + 74 + (k % half) * 34
        text(cx, yy, s, 13.5, 800, INK, raw=True)
        text(cx + 150, yy, d, 13, 400, MUTED)


def build(path):
    begin()
    header(9, "Which one to choose", "A cheat sheet by use, the licences and where to check", C9)
    cheat_panel(40, 160, 1180, 560)
    licence_panel(1240, 160, 640, 560)
    sources_panel(40, 740, 1180, 280)
    tools_panel(1240, 740, 640, 280)
    footer(9, "General recommendations for 2026; the best format always depends on who will open the file.")
    end(path)
