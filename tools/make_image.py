#!/usr/bin/env python3
"""Draw the 3 December 2026 front page and save it as assets/entry.png.

Build-time tool only: it needs Pillow, which the grader never sees.
The entry itself is just the finished PNG plus a stdlib-only main.py
that copies it. Run from the repo root:  python3 tools/make_image.py
"""

import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (24, 22, 18)
RED = (178, 34, 34)
DARKRED = (122, 20, 20)
GOLD = (201, 162, 39)
BLUE = (38, 64, 110)
GREY = (88, 86, 80)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_IT = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines = []
    for chunk in text.split("\n"):
        lines.extend(textwrap.wrap(chunk, width=999))
    out = []
    for line in lines:
        words, cur = line.split(), ""
        for word in words:
            trial = f"{cur} {word}".strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    out.append(cur)
                cur = word
        if cur:
            out.append(cur)
    return out


def centred(draw, cx, y, text, fnt, fill=INK):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


def sky_gradient(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    steps = y1 - y0
    for i in range(steps):
        t = i / max(steps - 1, 1)
        col = tuple(round(top[c] + (bottom[c] - top[c]) * t) for c in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=col)


def draw_train_scene(draw, box):
    """Dusk in Beijing: skyline, the special train on a bridge, two flags."""
    x0, y0, x1, y1 = box
    sky_gradient(draw, box, (43, 52, 96), (214, 96, 52))
    # low sun
    draw.ellipse([x1 - 190, y0 + 26, x1 - 118, y0 + 98], fill=(250, 214, 140))
    # skyline silhouettes
    sil = (31, 30, 44)
    draw.rectangle([x0, y1 - 150, x0 + 90, y1 - 60], fill=sil)          # tower
    draw.rectangle([x0 + 14, y1 - 178, x0 + 76, y1 - 150], fill=sil)
    draw.rectangle([x0 + 100, y1 - 118, x0 + 210, y1 - 60], fill=sil)   # gate hall
    draw.polygon([(x0 + 92, y1 - 118), (x0 + 218, y1 - 118),
                  (x0 + 155, y1 - 152)], fill=sil)
    draw.rectangle([x0 + 148, y1 - 168, x0 + 162, y1 - 150], fill=sil)
    draw.rectangle([x0 + 236, y1 - 132, x0 + 300, y1 - 60], fill=sil)   # block
    draw.rectangle([x0 + 316, y1 - 104, x0 + 372, y1 - 60], fill=sil)
    # lit windows
    for wx in range(x0 + 112, x0 + 200, 18):
        draw.rectangle([wx, y1 - 108, wx + 7, y1 - 96], fill=(250, 214, 140))
    for wx in range(x0 + 244, x0 + 292, 18):
        draw.rectangle([wx, y1 - 122, wx + 7, y1 - 110], fill=(250, 214, 140))
    # bridge deck with piers below it
    draw.rectangle([x0, y1 - 60, x1, y1 - 34], fill=(22, 22, 30))
    for px in range(x0 + 60, x1 - 40, 150):
        draw.rectangle([px, y1 - 34, px + 16, y1], fill=(22, 22, 30))
    # the special train: dark green with a gold stripe
    ty = y1 - 108
    draw.rectangle([x0 + 400, ty, x1 - 30, ty + 44], fill=(26, 64, 44))
    draw.rectangle([x0 + 400, ty + 30, x1 - 30, ty + 38], fill=GOLD)
    for wx in range(x0 + 420, x1 - 60, 46):
        draw.rectangle([wx, ty + 8, wx + 26, ty + 26], fill=(250, 226, 160))
    draw.rectangle([x1 - 120, ty - 6, x1 - 30, ty], fill=(26, 64, 44))
    # flags on the bridge: China red, DPRK tricolour
    for fx, cols in ((x0 + 420, [(205, 32, 32)]),
                     (x0 + 470, [(36, 74, 160), (255, 255, 255), (205, 32, 32),
                                 (255, 255, 255), (36, 74, 160)])):
        draw.line([(fx, ty - 52), (fx, ty)], fill=(24, 22, 18), width=3)
        band = 16
        for i, c in enumerate(cols):
            draw.rectangle([fx, ty - 52 + i * band // 2, fx + 34, ty - 52 + (i + 1) * band // 2],
                           fill=c)
        draw.ellipse([fx + 12, ty - 47, fx + 20, ty - 39], fill=GOLD)
    draw.rectangle([x0, y1 - 34, x1, y1], fill=(20, 20, 26))


def draw_mourning(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(203, 205, 212))
    draw.rectangle([x0, y0, x1, y0 + 8], fill=BLUE)
    # flag at half mast
    draw.line([(x0 + 60, y0 + 14), (x0 + 60, y1 - 12)], fill=(30, 30, 34), width=4)
    draw.rectangle([x0 + 60, y0 + 44, x0 + 128, y0 + 68], fill=(0, 91, 187))
    draw.rectangle([x0 + 60, y0 + 56, x0 + 128, y0 + 68], fill=(255, 213, 0))
    # candle and flowers
    draw.rectangle([x0 + 190, y0 + 84, x0 + 206, y0 + 118], fill=(250, 248, 240))
    draw.ellipse([x0 + 190, y0 + 64, x0 + 206, y0 + 86], fill=(255, 176, 32))
    for cx, col in ((x0 + 150, (178, 34, 34)), (x0 + 232, (205, 92, 92)),
                    (x0 + 262, (178, 34, 34))):
        draw.ellipse([cx, y0 + 98, cx + 22, y0 + 118], fill=col)
    draw.rectangle([x0, y1 - 12, x1, y1], fill=(58, 58, 66))


def draw_storm(draw, box):
    x0, y0, x1, y1 = box
    sky_gradient(draw, box, (74, 84, 96), (150, 158, 168))
    for cx, cy, rx in ((x0 + 70, y0 + 42, 62), (x0 + 170, y0 + 28, 74), (x0 + 260, y0 + 48, 58)):
        draw.ellipse([cx - rx, cy - 26, cx + rx, cy + 26], fill=(52, 58, 68))
    for rx in range(x0 + 16, x1 - 10, 26):
        draw.line([(rx, y0 + 84), (rx - 10, y0 + 118)], fill=(220, 228, 238), width=3)
    # flooded road, a car roof above the water
    draw.rectangle([x0, y1 - 58, x1, y1], fill=(64, 96, 128))
    draw.rectangle([x0 + 90, y1 - 84, x0 + 220, y1 - 58], fill=(178, 34, 34))
    draw.rectangle([x0 + 110, y1 - 100, x0 + 200, y1 - 84], fill=(120, 24, 24))
    draw.line([(x0 + 20, y1 - 40), (x1 - 20, y1 - 40)], fill=(220, 228, 238), width=2)
    draw.line([(x0 + 40, y1 - 24), (x1 - 40, y1 - 24)], fill=(220, 228, 238), width=2)


def draw_space(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(10, 12, 24))
    for sx, sy in ((x0 + 40, y0 + 30), (x0 + 120, y0 + 60), (x0 + 250, y0 + 24),
                   (x0 + 90, y0 + 110), (x0 + 200, y0 + 96), (x0 + 280, y0 + 70)):
        draw.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # Earth arc at the bottom
    draw.ellipse([x0 - 60, y1 - 40, x1 - 40, y1 + 180], fill=(46, 110, 190))
    draw.ellipse([x0 + 30, y1 - 18, x0 + 130, y1 + 40], fill=(120, 170, 90))
    draw.ellipse([x0 + 170, y1 - 26, x0 + 250, y1 + 30], fill=(120, 170, 90))
    # spacecraft on its flyby arc
    draw.arc([x0 + 40, y0 + 10, x1 - 30, y1 - 10], 200, 330, fill=(250, 214, 140), width=3)
    cx, cy = x0 + 190, y0 + 62
    draw.rectangle([cx - 34, cy - 12, cx + 34, cy + 12], fill=(201, 162, 39))
    draw.rectangle([cx - 64, cy - 20, cx - 36, cy + 20], fill=(70, 90, 140))
    draw.rectangle([cx + 36, cy - 20, cx + 64, cy + 20], fill=(70, 90, 140))
    draw.polygon([(cx + 34, cy - 12), (cx + 58, cy), (cx + 34, cy + 12)], fill=(220, 220, 220))


def panel(img, draw, box, art, kicker, headline, caption, head_size=19, cap_size=14):
    x0, y0, x1, y1 = box
    draw.rectangle(box, outline=INK, width=2)
    art_h = 128
    # draw the picture on its own sheet so nothing can spill past the frame
    sheet = Image.new("RGB", (x1 - x0 - 4, art_h), PAPER)
    art(ImageDraw.Draw(sheet), [0, 0, x1 - x0 - 4, art_h])
    img.paste(sheet, (x0 + 2, y0 + 2))
    draw.line([(x0, y0 + 2 + art_h), (x1, y0 + 2 + art_h)], fill=INK, width=2)
    y = y0 + 2 + art_h + 10
    draw.text((x0 + 12, y), kicker, font=font(SANS_B, 13), fill=RED)
    y += 20
    for line in wrap(draw, headline, font(SANS_B, head_size), x1 - x0 - 24):
        draw.text((x0 + 12, y), line, font=font(SANS_B, head_size), fill=INK)
        y += head_size + 4
    y += 2
    for line in wrap(draw, caption, font(SANS, cap_size), x1 - x0 - 24):
        draw.text((x0 + 12, y), line, font=font(SANS, cap_size), fill=(52, 50, 44))
        y += cap_size + 5


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)

    # ---- masthead ----
    centred(d, W // 2, 34, "THE WORLD TODAY", font(SERIF, 62))
    d.line([(40, 112), (W - 40, 112)], fill=INK, width=2)
    centred(d, W // 2, 122, "THURSDAY  •  3 DECEMBER 2026", font(SANS_B, 30), fill=RED)
    d.line([(40, 164), (W - 40, 164)], fill=INK, width=2)
    centred(d, W // 2, 172, "One day's world news, in one page", font(SERIF_IT, 19), fill=GREY)

    # ---- hero headline ----
    y = 204
    for line in ["KIM HEADS HOME AFTER", "HISTORIC CHINA STATE VISIT"]:
        centred(d, W // 2, y, line, font(SERIF, 44))
        y += 50
    centred(d, W // 2, y + 2,
            "Xi and Kim vow tighter ties — first state visit by a North Korean",
            font(SERIF_IT, 20))
    centred(d, W // 2, y + 28, "leader since 1982; Kim leaves by special train from Tianjin",
            font(SERIF_IT, 20))

    # ---- hero picture ----
    draw_train_scene(d, [40, 372, W - 40, 622])
    d.rectangle([40, 372, W - 40, 622], outline=INK, width=2)
    d.text((52, 592), "BEIJING — Kim Jong Un departs after two days of talks and tea at Zhongnanhai.",
           font=font(SANS, 15), fill=(255, 255, 255))

    # ---- three supporting panels ----
    top, ph = 636, 244
    pw, gap = 300, 22
    x = 40
    panel(img, d, [x, top, x + pw, top + ph], draw_mourning, "UKRAINE",
          "Kharkiv mourns six killed at bus station",
          "Day of mourning on 3 December after the 2 December strike.")
    x += pw + gap
    panel(img, d, [x, top, x + pw, top + ph], draw_storm, "UNITED STATES",
          "California counts cost of deadly storm",
          "At least 2 dead; a second storm is due on Thursday.")
    x += pw + gap
    panel(img, d, [x, top, x + pw, top + ph], draw_space, "SPACE",
          "Europa Clipper swings past Earth today",
          "Flyby at 3:14 p.m. EST gives the Jupiter-bound craft a boost.")

    # ---- bottom strip: two more stories ----
    d.line([(40, 896), (W - 40, 896)], fill=INK, width=2)
    d.text((40, 908), "BOUGAINVILLE VOWS TO PRESS ON",
           font=font(SANS_B, 18), fill=INK)
    for i, line in enumerate(wrap(d, "PNG parliament votes 81–25 against independence; Toroama says the 97.7% vote stands.",
                                  font(SANS, 15), 452)):
        d.text((40, 934 + i * 20), line, font=font(SANS, 15), fill=(52, 50, 44))
    d.line([(512, 904), (512, 974)], fill=GREY, width=1)
    d.text((532, 908), "INDIA VOTE DUE TODAY",
           font=font(SANS_B, 18), fill=INK)
    for i, line in enumerate(wrap(d, "Rajya Sabha votes on expanding parliament to 850 seats and a 33% women's quota.",
                                  font(SANS, 15), 452)):
        d.text((532, 934 + i * 20), line, font=font(SANS, 15), fill=(52, 50, 44))

    centred(d, W // 2, 988, "THE WORLD TODAY  •  THURSDAY 3 DECEMBER 2026",
            font(SANS, 13), fill=GREY)

    out = Path(__file__).resolve().parent.parent / "assets" / "entry.png"
    img.save(out, optimize=True)
    print(f"saved {out}  {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
