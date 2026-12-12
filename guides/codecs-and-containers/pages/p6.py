"""Part 6: the containers (structure, signatures and formats)."""
from core import *
from illustrations import *
from ..local import *

CONT = ORANGE

MAGIC = [
    ("PNG", IMAGE, [("89", "·"), ("50", "P"), ("4E", "N"), ("47", "G")], ""),
    ("JPEG", IMAGE, [("FF", "·"), ("D8", "·"), ("FF", "·")], ""),
    ("PDF", DOC, [("25", "%"), ("50", "P"), ("44", "D"), ("46", "F")], ""),
    ("ZIP", ARCHIVE, [("50", "P"), ("4B", "K"), ("03", "·"), ("04", "·")], "also .docx, .xlsx, .epub and .apk"),
    ("MKV", VIDEO, [("1A", "·"), ("45", "E"), ("DF", "·"), ("A3", "·")], "also .webm"),
    ("MP4", VIDEO, [("66", "f"), ("74", "t"), ("79", "y"), ("70", "p")], "from the 5th byte; also .m4a and .mov"),
]

# (name, extensions, origin, what it carries, description)
CONTAINERS = [
    ("MP4", [".mp4", ".m4a", ".mov"], "ISO/MPEG · 2001", "H.264, HEVC, AV1, AAC, ALAC",
     "The most universal. .m4a is the same container with audio only; Apple's .mov is its parent."),
    ("Matroska", [".mkv", ".webm"], "open · 2002", "almost any codec",
     "Carries several audio tracks, subtitles and chapters. WebM is a version for the web."),
    ("AVI", [".avi"], "Microsoft · 1992", "old codecs (DivX, MP3)",
     "A 1990s veteran. It works, but copes badly with modern codecs."),
    ("MPEG-TS", [".ts", ".m2ts"], "MPEG · 1995", "MPEG-2, H.264, HEVC, AAC, AC-3",
     "Small 188-byte packets: copes with glitches in TV broadcasts."),
    ("Ogg", [".ogg", ".opus", ".oga"], "Xiph.Org · 1993", "Vorbis, Opus, FLAC",
     "The Xiph family's free container, mostly used for audio."),
    ("WAV", [".wav"], "Microsoft and IBM · 1991", "almost always PCM",
     "Usually uncompressed audio, used in sound editing."),
]


def mp4_panel(x, y, w, h):
    card(x, y, w, h, CONT)
    text(x + 28, y + 40, "Inside an .mp4: boxes within boxes", 20, 800, CONT)
    bx, by = x + 28, y + 64
    # ftyp
    def box(xx, yy, ww, hh, lab, c, sub=None, fill=None):
        a(f'<rect x="{xx}" y="{yy}" width="{ww}" height="{hh}" rx="8" fill="{fill or tint(c, .9)}" stroke="{c}" stroke-width="1.6"/>')
        text(xx + 12, yy + 22, lab, 14, 800, shade(c, .2), raw=True)
        if sub:
            text(xx + 12 + tw(lab, 14, 800) + 14, yy + 22, sub, 12.5, 600, MUTED)
    box(bx, by, 150, 50, "ftyp", CONT)
    text(bx + 12, by + 41, "which format it is", 12, 600, MUTED)
    box(bx + 162, by, 400, 200, "moov", CONT, "the manifest")
    box(bx + 176, by + 34, 180, 70, "trak", VIDEO, "video", "#fff")
    text(bx + 188, by + 78, "H.264 · 1920×1080", 12, 600, INK, raw=True)
    text(bx + 188, by + 94, "where each frame is", 11.5, 600, MUTED)
    box(bx + 368, by + 34, 180, 70, "trak", AUDIO, "audio", "#fff")
    text(bx + 380, by + 78, "AAC · 48 kHz", 12, 600, INK, raw=True)
    text(bx + 380, by + 94, "where each block is", 11.5, 600, MUTED)
    box(bx + 176, by + 116, 372, 70, "udta", SLATE, "metadata", "#fff")
    text(bx + 188, by + 160, "title, date, cover, chapters", 12, 600, INK)
    box(bx + 574, by, w - 56 - 574, 200, "mdat", CONT, "the goods")
    # interleaved chunks
    mx = bx + 588
    seq = "VVAVVAVVAVVA"
    cw = (w - 56 - 574 - 28) / 6
    for k, ch in enumerate(seq):
        c = VIDEO if ch == "V" else AUDIO
        xx = mx + (k % 6) * cw
        yy = by + 42 + (k // 6) * 54
        a(f'<rect x="{xx:.1f}" y="{yy}" width="{cw-6:.1f}" height="44" rx="5" fill="{c}" opacity="{0.9 if ch == "V" else 0.75}"/>')
        text(xx + (cw - 6) / 2, yy + 28, ch, 14, 800, "#fff", "middle", raw=True)
    text(mx, by + 168, "video and audio interleaved", 12, 600, MUTED, style="italic")
    para(x + 28, y + 292, "The manifest says where each chunk is and when to show it, so sound and picture stay in sync. If it's at the start of the file, the video can play before it has fully arrived.", w - 56, 14, 400, INK, 1.4)


def magic_panel(x, y, w, h):
    card(x, y, w, h, SLATE)
    text(x + 28, y + 40, "The real label is in the first bytes", 20, 800, INK)
    para(x + 28, y + 66, "Each format starts with a fixed signature (the 'magic number'). That's how programs recognise it, even with the wrong extension.", w - 56, 14, 400, INK, 1.4)
    for k, (name, c, items, note) in enumerate(MAGIC):
        cx = x + 28 + (k // 3) * 390
        yy = y + 136 + (k % 3) * 72
        text(cx, yy + 6, name, 16, 800, shade(c, .1), raw=True)
        hexbytes(cx + 66, yy, items, c, 14)
        if note:
            text(cx + 66, yy + 40, note, 12.5, 600, MUTED)


def cont_card(x, y, w, h, item):
    name, exts, who, carries, desc = item
    card(x, y, w, h, CONT, band=6)
    ex = x + 20
    for e in exts:
        ex += ext_pill(ex, y + 36, e, CONT, 14) + 8
    text(x + 20, y + 84, name, 22, 800, INK, raw=True)
    text(x + 20, y + 108, who, 13, 600, MUTED)
    text(x + 20, y + 140, "carries", 12, 800, MUTED, extra='letter-spacing="1.2"')
    para(x + 20, y + 160, carries, w - 40, 13.5, 700, shade(CONT, .2), 1.35)
    para(x + 20, y + 206, desc, w - 40, 13.5, 400, INK, 1.4)


def build(path):
    begin()
    header(6, "The containers", "The file is the container: it stows the tracks, keeps them in sync and carries the manifest", CONT)
    mp4_panel(40, 160, 1000, 350)
    magic_panel(1060, 160, 820, 350)
    section(40, 548, "AUDIO AND VIDEO CONTAINERS · THE EXTENSION IS JUST THE LABEL STUCK ON THE OUTSIDE", CONT)
    w, gap = 292, 17.6
    for i, item in enumerate(CONTAINERS):
        cont_card(40 + i * (w + gap), 566, w, 270, item)
    # background
    card(40, 856, 600, 164, AUDIO)
    text(66, 890, "An .mp3 is almost all goods", 18, 800, AUDIO)
    sx, sy = 66, 908
    a(f'<rect x="{sx}" y="{sy}" width="92" height="34" rx="5" fill="{AMBER}"/>')
    text(sx + 46, sy + 22, "ID3", 13, 800, "#fff", "middle", raw=True)
    for k in range(9):
        a(f'<rect x="{sx+98+k*50}" y="{sy}" width="46" height="34" rx="5" fill="{AUDIO}" opacity="{0.55 + 0.05*k:.2f}"/>')
    para(66, 968, "Blocks of sound one after another, with an ID3 tag for title, artist and cover. Same for .flac and .aac.", 550, 13.5, 400, INK, 1.38)
    card(660, 856, 600, 164, IMAGE)
    text(686, 890, "Images have containers too", 18, 800, IMAGE)
    para(686, 918, "PNG is stored in chunks (header, data, end). JPEG carries EXIF metadata: camera, date and often the GPS location. HEIF and AVIF use boxes like MP4.", 550, 13.5, 400, INK, 1.38)
    card(1280, 856, 600, 164, TEAL)
    text(1306, 890, "Change container without unpacking", 18, 800, TEAL)
    para(1306, 918, "Going from .mkv to .mp4 can mean just moving the goods to another container (remux): fast and lossless. Changing codec means unpacking and repacking, with losses.", 550, 13.5, 400, INK, 1.38)
    footer(6, "Signatures in hexadecimal; a dot marks a byte that isn't a readable letter.")
    end(path)
