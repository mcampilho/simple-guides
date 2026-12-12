"""Part 5: video (I, P and B frames, codec generations)."""
from core import *
from illustrations import *
from ..local import *

# (name, nickname, year, who, relative bitrate, free, uses)
CODECS = [
    ("MPEG-2", "H.262", "1995", "MPEG and ITU", 100, False, "DVD and classic digital TV."),
    ("H.264", "AVC", "2003", "MPEG and ITU", 50, False, "Blu-ray, web, cameras: plays on almost everything."),
    ("HEVC", "H.265", "2013", "MPEG and ITU", 25, False, "4K, UHD Blu-ray and iPhone videos."),
    ("VP9", "WebM", "2013", "Google", 28, True, "YouTube and browsers. Royalty-free."),
    ("AV1", "AOMedia", "2018", "open consortium", 19, True, "YouTube, Netflix and video calls. Free."),
    ("VVC", "H.266", "2020", "MPEG and ITU", 13, False, "The most efficient, but still rare."),
]


def scene(x, y, w, h, ball_t=0.3, mode="full"):
    """Small scene: sky, ground and a ball. mode: full, diff, bidir."""
    if mode == "full":
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#bae6fd"/>')
        a(f'<rect x="{x}" y="{y+h*0.68}" width="{w}" height="{h*0.32}" rx="0" fill="#86efac"/>')
        a(f'<circle cx="{x+w*0.82}" cy="{y+h*0.24}" r="{h*0.1}" fill="#fde68a"/>')
        a(f'<path d="M{x+w*0.1} {y+h*0.68} l{w*0.08} {-h*0.2} l{w*0.08} {h*0.2} Z" fill="#16a34a"/>')
    else:
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="1.2" stroke-dasharray="4 3"/>')
    bx, by = x + w * ball_t, y + h * 0.5
    a(f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="{h*0.13:.1f}" fill="{ORANGE}"/>')
    if mode != "full":
        arrow(bx - w * 0.28, by, bx - h * 0.16, by, VIDEO, 2)
        if mode == "bidir":
            arrow(bx + w * 0.28, by, bx + h * 0.16, by, VIDEO, 2)


def raw_panel(x, y, w, h):
    card(x, y, w, h, VIDEO)
    text(x + 28, y + 40, "The raw goods: lots of photos", 20, 800, VIDEO)
    para(x + 28, y + 68, "A video is pictures shown quickly, usually 24 to 60 per second.", 560, 14.5, 400, INK, 1.4)
    # film
    fx, fy = x + 28, y + 108
    a(f'<rect x="{fx}" y="{fy}" width="250" height="76" rx="6" fill="#1e293b"/>')
    for k in range(10):
        a(f'<rect x="{fx+6+k*24.5}" y="{fy+5}" width="12" height="6" rx="1.5" fill="#64748b"/>')
        a(f'<rect x="{fx+6+k*24.5}" y="{fy+65}" width="12" height="6" rx="1.5" fill="#64748b"/>')
    for k in range(4):
        scene(fx + 8 + k * 60, fy + 15, 54, 46, 0.25 + k * 0.15)
    cx = x + 310
    text(cx, y + 124, "6.2 MB per frame", 17, 800, INK)
    text(cx, y + 150, "× 30 frames per second", 17, 800, INK)
    line(cx, y + 164, x + w - 28, y + 164, LINE, 2)
    text(cx, y + 196, "= 1.5 Gbit/s", 26, 800, VIDEO)
    para(x + 28, y + 236, "About 11 GB per minute in Full HD. When streamed it arrives at 5 to 8 Mbit/s: 200 to 300 times less.", w - 56, 14.5, 600, INK, 1.4)


def frames_panel(x, y, w, h):
    card(x, y, w, h, VIDEO)
    text(x + 28, y + 40, "The trick: only ship what changes", 20, 800, VIDEO)
    seq = "IBBPBBPBBI"
    kinds = {"I": ("full", VIDEO, "I"), "P": ("diff", TEAL, "P"), "B": ("bidir", VIOLET, "B")}
    sizes = {"I": 1.0, "P": 0.42, "B": 0.2}
    fw, gap = 98, 12
    sx = x + 28
    for k, ch in enumerate(seq):
        mode, c, lab = kinds[ch]
        fx = sx + k * (fw + gap)
        scene(fx, y + 60, fw, 66, 0.18 + 0.064 * k, mode)
        text(fx + fw / 2, y + 144, lab, 15, 800, c, "middle", raw=True)
        bh = 52 * sizes[ch]
        a(f'<rect x="{fx+fw/2-14}" y="{y+204-bh:.1f}" width="28" height="{bh:.1f}" rx="3" fill="{c}"/>')
    text(sx, y + 226, "size of each frame after packing", 12.5, 600, MUTED, style="italic")
    lx = x + 28
    items = [(VIDEO, "I", "A complete picture, like a photo. The full container."),
             (TEAL, "P", "Only what changed since an earlier picture."),
             (VIOLET, "B", "Differences from both the previous and the next. The smallest.")]
    # inline legend
    xx = lx
    for c, l, d in items:
        badge(xx + 12, y + 262, l, c, 12, 14)
        para(xx + 32, y + 258, d, 300, 13.5, 400, INK, 1.35)
        xx += 360


def codec_card(x, y, w, h, item):
    name, alias, year, who, rel, free, use = item
    card(x, y, w, h, VIDEO, band=6)
    text(x + 22, y + 44, name, 28, 800, VIDEO, raw=True)
    text(x + 22, y + 70, alias + " · " + year + " · " + T(who), 13.5, 600, MUTED, raw=True)
    lab = T("royalty-free") if free else T("paid patents")
    c = LOSSLESS if free else AMBER
    pw = tw(lab, 12, 800) + 18
    a(f'<rect x="{x+22}" y="{y+86}" width="{pw:.1f}" height="22" rx="11" fill="{tint(c, .85)}" stroke="{c}" stroke-width="1.3"/>')
    text(x + 22 + pw / 2, y + 101.5, lab, 12, 800, shade(c, .3), "middle", raw=True)
    para(x + 22, y + 136, use, w - 44, 14, 400, INK, 1.4)
    # relative bitrate bar
    by = y + h - 56
    text(x + 22, by, "bitrate for the same quality", 12, 700, MUTED)
    bw = w - 44
    a(f'<rect x="{x+22}" y="{by+10}" width="{bw}" height="12" rx="6" fill="#e6eefb"/>')
    a(f'<rect x="{x+22}" y="{by+10}" width="{bw*rel/100*0.78:.1f}" height="12" rx="6" fill="{VIDEO}"/>')
    text(x + 22 + bw * rel / 100 * 0.78 + 8, by + 21, f"≈ {rel}%", 12.5, 800, shade(VIDEO, .2), raw=True)


def build(path):
    begin()
    header(5, "Video", "Images in sequence: only what changes from one to the next gets shipped", VIDEO)
    raw_panel(40, 160, 620, 290)
    frames_panel(680, 160, 1200, 290)
    section(40, 488, "GENERATIONS OF VIDEO CODECS · EACH NEEDS ABOUT HALF THE BITS OF THE ONE BEFORE", VIDEO)
    w, gap = 292, 17.6
    # timeline
    line(40, 512, 1880, 512, tint(VIDEO, .6), 3)
    for i, item in enumerate(CODECS):
        x = 40 + i * (w + gap)
        a(f'<circle cx="{x+w/2:.1f}" cy="512" r="7" fill="{VIDEO}"/>')
        codec_card(x, 528, w, 262, item)
    # background
    card(40, 810, 600, 210, TEAL)
    text(66, 846, "Motion arrows", 18, 800, TEAL)
    para(66, 874, "Instead of storing the ball again, store an arrow: 'the block here moved there'. Only the little that doesn't match is added.", 330, 14, 400, INK, 1.4)
    gx, gy = 420, 836
    for i in range(5):
        for j in range(6):
            a(f'<rect x="{gx+j*32}" y="{gy+i*32}" width="31" height="31" fill="{tint(TEAL, .9)}" stroke="#fff" stroke-width="1"/>')
    a(f'<rect x="{gx+32}" y="{gy+64}" width="31" height="31" fill="{ORANGE}" opacity="0.3"/>')
    a(f'<rect x="{gx+128}" y="{gy+64}" width="31" height="31" fill="{ORANGE}"/>')
    arrow(gx + 64, gy + 80, gx + 124, gy + 80, TEAL, 3)
    card(660, 810, 600, 210, VIDEO)
    text(686, 846, "More pixels, more cargo", 18, 800, VIDEO)
    for k, (lab, mp, s) in enumerate((("720p", "0,9 MP", 0.33), ("1080p", "2,1 MP", 0.5), ("4K", "8,3 MP", 1.0))):
        ww, hh = 250 * s, 140 * s
        a(f'<rect x="{1000}" y="{1000-hh:.1f}" width="{ww:.1f}" height="{hh:.1f}" fill="none" stroke="{shade(VIDEO, .1*k)}" stroke-width="2" rx="3"/>')
        text(1006, 1000 - hh + 16, lab, 12.5, 700, VIDEO, raw=True)
    para(686, 874, "720p has 0.9 million pixels, 1080p has 2.1 and 4K has 8.3: four times Full HD. With a newer codec, the bitrate needn't rise as much.", 290, 14, 400, INK, 1.4)
    card(1280, 810, 600, 210, OCHRE)
    text(1306, 846, "Packing costs more than unpacking", 18, 800, OCHRE)
    para(1306, 874, "Encoding well can take much longer than the video itself. Watching is quick, especially when the phone or graphics card has a hardware decoder for that codec.", 550, 14, 400, INK, 1.4)
    para(1306, 962, "That's why a new codec only spreads once devices ship with it built in.", 550, 14, 700, INK, 1.4)
    footer(5, "Approximate relative bitrates for comparing generations; in practice they vary with content and encoder.")
    end(path)
