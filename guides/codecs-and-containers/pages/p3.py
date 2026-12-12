"""Part 3: audio (PCM, psychoacoustics and the main codecs)."""
import math
from core import *
from illustrations import *
from ..local import *

CODECS = [
    ("FLAC", "Xiph.Org · 2001", True, 700, 1100, "about 700 to 1100 kbit/s",
     "Music archives and hi-fi stores. Apple has a sibling, ALAC, inside .m4a.", [".flac"]),
    ("MP3", "MPEG / Fraunhofer · 1993", False, 128, 320, "128 to 320 kbit/s",
     "The classic: plays on any device. Its patents ran out in 2017.", [".mp3"]),
    ("AAC", "MPEG · 1997", False, 96, 256, "96 to 256 kbit/s",
     "MP3's successor, sounds better with fewer bits. Apple Music, YouTube, digital radio and TV.", [".m4a", ".aac", ".mp4"]),
    ("AC-3", "Dolby Digital · 1992", False, 384, 640, "384 to 640 kbit/s (5.1)",
     "Cinema sound with 6 channels. DVD, Blu-ray and television.", [".ac3", ".mkv", ".vob"]),
    ("Vorbis", "Xiph.Org · 2002", False, 96, 320, "96 to 320 kbit/s",
     "A free alternative to MP3. Common in games and once used by Spotify.", [".ogg"]),
    ("Opus", "IETF · 2012", False, 6, 510, "6 to 510 kbit/s",
     "Good for both voice and music. Calls (WebRTC, WhatsApp, Discord) and YouTube.", [".opus", ".webm", ".ogg"]),
]


def pcm_panel(x, y):
    card(x, y, 900, 300, AUDIO)
    text(x + 28, y + 40, "The raw goods: PCM", 20, 800, AUDIO)
    para(x + 28, y + 68, "The microphone gives a continuous wave. The computer measures it many times a second and stores each measurement as a number.", 400, 14.5, 400, INK, 1.4)
    # wave and samples
    gx, gy, gw, amp = x + 40, y + 222, 380, 46
    for k in range(-3, 4):
        line(gx, gy + k * amp / 3, gx + gw, gy + k * amp / 3, "#e9e3f7", 1)
    pts = " ".join(f"{gx+i:.1f},{gy - amp*math.sin(i/gw*2.6*math.pi):.1f}" for i in range(0, gw + 1, 4))
    a(f'<polyline points="{pts}" fill="none" stroke="{tint(AUDIO, .45)}" stroke-width="3"/>')
    for i in range(0, gw + 1, 19):
        v = amp * math.sin(i / gw * 2.6 * math.pi)
        q = round(v / (amp / 3)) * (amp / 3)
        line(gx + i, gy, gx + i, gy - q, AUDIO, 2)
        a(f'<circle cx="{gx+i}" cy="{gy-q:.1f}" r="4" fill="{AUDIO}"/>')
    text(gx, gy + amp + 26, "each dot is a sample rounded to a level", 13, 600, MUTED, style="italic")
    # the sum
    cx = x + 480
    yy = y + 70
    rows = [("44 100", "samples per second"), ("× 16 bits", "per sample (65,536 levels)"), ("× 2 channels", "left and right")]
    off = max(tw(T(big), 24, 800) for big, _ in rows) * 1.08 + 22
    for n, (big, small) in enumerate(rows):
        text(cx, yy + n * 50, big, 24, 800, INK, raw=(n == 0))
        text(cx + off, yy + n * 50, small, 14.5, 600, MUTED)
    line(cx, yy + 122, cx + 390, yy + 122, LINE, 2)
    text(cx, yy + 162, "= 1411 kbit/s", 28, 800, AUDIO)
    text(cx, yy + 192, "about 10.6 MB per minute, CD quality", 15, 600, INK)


def mask_panel(x, y):
    w = 960
    card(x, y, w, 300, LOSSY)
    text(x + 28, y + 40, "The trick: keep only what you can hear", 20, 800, LOSSY)
    para(x + 28, y + 68, "A model of human hearing (psychoacoustics) decides what can be thrown away before packing.", 430, 14.5, 400, INK, 1.4)
    # spectrum
    gx, gy, gw, gh = x + 40, y + 262, 420, 140
    line(gx, gy, gx + gw, gy, MUTED, 1.5)
    for f, lab in ((0, "20 Hz"), (0.5, "1 kHz"), (1, "20 kHz")):
        text(gx + f * gw, gy + 20, lab, 12, 600, MUTED, "middle", raw=True)
    # hearing threshold (U) and masking curve
    def thr(t):
        return 18 + 95 * (2 * t - 0.9) ** 2 * (1 if t < 0.45 else 0.6) + (60 * (t - 0.85) / 0.15 if t > 0.85 else 0)
    def mask(t):
        d = t - 0.42
        return 105 * math.exp(-(d / (0.075 if d < 0 else 0.13)) ** 2)
    pts = " ".join(f"{gx+t*gw:.1f},{gy-min(gh, max(thr(t), mask(t))):.1f}" for t in [i / 100 for i in range(101)])
    a(f'<polygon points="{gx},{gy} {pts} {gx+gw},{gy}" fill="{tint(LOSSY, .9)}"/>')
    a(f'<polyline points="{pts}" fill="none" stroke="{LOSSY}" stroke-width="2" stroke-dasharray="6 4"/>')
    bars = [(0.08, 52), (0.18, 30), (0.3, 45), (0.36, 66), (0.42, 128), (0.49, 72), (0.55, 44), (0.64, 50), (0.74, 30), (0.82, 38), (0.93, 46)]
    for t, h in bars:
        lim = max(thr(t), mask(t))
        heard = h > lim
        a(f'<rect x="{gx+t*gw-7:.1f}" y="{gy-h:.1f}" width="14" height="{h}" rx="2" fill="{AUDIO if heard else LOSSY}" opacity="{1 if heard else 0.35}"/>')
    # legend
    lx = x + 500
    items = [(AUDIO, 1, "Audible: kept"), (LOSSY, 0.35, "Below the line: thrown away")]
    for n, (c, op, lab) in enumerate(items):
        a(f'<rect x="{lx}" y="{y+118+n*34}" width="18" height="18" rx="3" fill="{c}" opacity="{op}"/>')
        text(lx + 30, y + 133 + n * 34, lab, 15, 700, INK)
    bullets(lx, y + 206, ["The ear is deaf to very low, very high or quiet sounds.",
                          "A loud sound hides quiet sounds at nearby frequencies."], 420, 14, INK, LOSSY)


def codec_card(x, y, w, h, item):
    name, who, lossless, v0, v1, rate, use, exts = item
    card(x, y, w, h, AUDIO, band=6)
    text(x + 22, y + 46, name, 30, 800, AUDIO, raw=True)
    text(x + 22, y + 72, who, 13.5, 600, MUTED)
    kind_pill(x + 22, y + 104, lossless, 12.5)
    # bitrate bar on a scale of 0 to 1411 kbit/s (CD PCM)
    bx, by, bw = x + 22, y + 136, w - 44
    a(f'<rect x="{bx}" y="{by}" width="{bw}" height="10" rx="5" fill="#eee9f8"/>')
    x0, x1 = bx + bw * v0 / 1411, bx + bw * v1 / 1411
    a(f'<rect x="{x0:.1f}" y="{by}" width="{max(x1-x0, 6):.1f}" height="10" rx="5" fill="{LOSSLESS if lossless else AUDIO}"/>')
    text(x + 22, by + 32, rate, 14, 800, INK)
    para(x + 22, by + 62, use, w - 44, 14, 400, INK, 1.4)
    ex = x + 22
    for e in exts:
        ex += ext_pill(ex, y + h - 30, e, shade(AUDIO, .1), 13) + 8


def build(path):
    begin()
    header(3, "Audio", "From microphone to file: samples, bitrate and the codecs that pack them", AUDIO)
    pcm_panel(40, 160)
    mask_panel(920, 160)
    section(40, 498, "THE MOST COMMON AUDIO CODECS · THE BAR SHOWS BITRATE ON THE CD PCM SCALE", AUDIO)
    w, gap = 292, 17.6
    for i, item in enumerate(CODECS):
        codec_card(40 + i * (w + gap), 516, w, 340, item)
    # concept footer
    card(40, 876, 600, 140, STREAM)
    text(66, 910, "Channels: stereo and 5.1", 18, 800, STREAM)
    para(66, 938, "Stereo is 2 channels. 5.1 has 5 surrounding speakers and 1 subwoofer, and each channel takes up room in the container.", 330, 14, 400, INK, 1.4)
    # mini 5.1 room
    rx, ry = 440, 890
    a(f'<rect x="{rx}" y="{ry}" width="176" height="112" rx="12" fill="{tint(STREAM, .92)}" stroke="{tint(STREAM, .5)}" stroke-width="1.5"/>')
    a(f'<circle cx="{rx+88}" cy="{ry+70}" r="10" fill="{INK}"/>')
    for sx, sy in ((30, 20), (88, 14), (146, 20), (22, 96), (154, 96)):
        a(f'<rect x="{rx+sx-8}" y="{ry+sy-8}" width="16" height="16" rx="3" fill="{STREAM}"/>')
    a(f'<rect x="{rx+120}" y="{ry+60}" width="22" height="22" rx="4" fill="{shade(STREAM, .3)}"/>')
    card(660, 876, 600, 140, AUDIO)
    text(686, 910, "More kbit/s isn't always better", 18, 800, AUDIO)
    para(686, 938, "A modern codec at 128 kbit/s can sound better than an old one at 192. And converting from 128 to 320 just makes the file bigger.", 550, 14, 400, INK, 1.4)
    card(1280, 876, 600, 140, LOSSLESS)
    text(1306, 910, "A codec isn't an extension", 18, 800, LOSSLESS)
    para(1306, 938, "An .m4a can carry AAC or ALAC. An .ogg can carry Vorbis, Opus or FLAC. What counts is what's inside the container.", 550, 14, 400, INK, 1.4)
    footer(3, "Years of first standards or stable releases; typical bitrates for stereo, except AC-3 (5.1).")
    end(path)
