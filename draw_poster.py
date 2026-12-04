#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news poster for make.fun news-image-20261204.

A gallery poster: navy masthead naming the day, then six tall story cards
in a 3x2 grid, each headed by a round medallion with a pictogram drawn in
code, a coloured kicker, a bold headline and a short factual body. All six
stories were verified against news reports before drawing.
Run: python3 draw_poster.py  ->  writes entry.png (1024x1024).
"""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (243, 238, 226)
INK = (16, 30, 54)
NAVY = (16, 30, 54)
RED = (178, 34, 24)
GOLD = (176, 132, 52)
TEAL = (18, 110, 105)
BLUE = (36, 84, 160)
ORANGE = (214, 110, 20)
CORAL = (198, 74, 44)
CARD = (255, 252, 245)
MUTED = (96, 100, 114)
BODY = (52, 58, 74)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


F_EYEBROW = font("DejaVuSans-Bold.ttf", 22)
F_DATE = font("DejaVuSans-Bold.ttf", 52)
F_SUB = font("DejaVuSans.ttf", 21)
F_KICK = font("DejaVuSans-Bold.ttf", 17)
F_HEAD = font("DejaVuSans-Bold.ttf", 25)
F_BODY = font("DejaVuSans.ttf", 17)
F_FOOT = font("DejaVuSans.ttf", 16)
F_NUM = font("DejaVuSans-Bold.ttf", 15)

STORIES = [
    {
        "kicker": "UKRAINE",
        "color": RED,
        "icon": "blast",
        "headline": "Third day of strikes hits Kyiv mall",
        "body": "A Russian strike hit the Oasis mall in Kyiv's Obolon district, killing four and wounding twelve, on the third straight day of daytime attacks.",
    },
    {
        "kicker": "UNITED STATES",
        "color": BLUE,
        "icon": "chip",
        "headline": "Huang admits chips were smuggled",
        "body": "Nvidia chief Jensen Huang told a Senate hearing he believes computers carrying Nvidia AI chips are being smuggled to China.",
    },
    {
        "kicker": "MARKETS",
        "color": ORANGE,
        "icon": "bitcoin",
        "headline": "Bitcoin plunges 13% to two-year low",
        "body": "Bitcoin fell about 13% to near $51,000 after the NSA warned AI discoveries threaten today's encryption.",
    },
    {
        "kicker": "INDIA",
        "color": GOLD,
        "icon": "parliament",
        "headline": "Women's quota clears Parliament",
        "body": "The Rajya Sabha passed three bills 177\u201365, paving the way for 33% of seats in the Lok Sabha and state assemblies to be reserved for women.",
    },
    {
        "kicker": "CHINA",
        "color": TEAL,
        "icon": "bank",
        "headline": "PBOC injects \u00a5800bn; HKEX eyes longer hours",
        "body": "China's central bank runs \u00a5800bn of 3-month outright reverse repos today; Hong Kong's exchange consults on trading from 6 a.m. to 1 a.m.",
    },
    {
        "kicker": "CLIMATE",
        "color": CORAL,
        "icon": "elnino",
        "headline": "Strongest El Ni\u00f1o on record runs into 2027",
        "body": "The WMO says the record El Ni\u00f1o is near-certain to last through March 2027, with Pacific seas running a record 3.6\u00b0C above normal.",
    },
]


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning lines that fit `width` pixels."""
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            trial = f"{cur} {w}".strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def centre_text(d, xy, text, fnt, fill):
    d.text(xy, text, font=fnt, fill=fill, anchor="ma")


def draw_icon(d, kind, cx, cy, color, s=30):
    """Pictogram inside a medallion of radius ~s, centred at (cx, cy)."""
    if kind == "blast":
        # building silhouette, explosion burst above it
        d.rectangle([cx - s * 0.55, cy - s * 0.1, cx + s * 0.55, cy + s * 0.75], fill=color)
        d.rectangle([cx - s * 0.35, cy + s * 0.15, cx - s * 0.12, cy + s * 0.5], fill=PAPER)
        d.rectangle([cx + s * 0.12, cy + s * 0.15, cx + s * 0.35, cy + s * 0.5], fill=PAPER)
        bx, by = cx, cy - s * 0.5
        for k in range(10):
            a = math.pi * k / 5
            x0 = bx + math.cos(a) * s * 0.3
            y0 = by + math.sin(a) * s * 0.3
            x1 = bx + math.cos(a) * s * 0.72
            y1 = by + math.sin(a) * s * 0.72
            d.line([x0, y0, x1, y1], fill=(226, 88, 34), width=5)
        d.ellipse([bx - s * 0.26, by - s * 0.26, bx + s * 0.26, by + s * 0.26], fill=(245, 196, 66))
        d.ellipse([bx - s * 0.12, by - s * 0.12, bx + s * 0.12, by + s * 0.12], fill=(226, 88, 34))
    elif kind == "chip":
        d.rounded_rectangle([cx - s * 0.55, cy - s * 0.55, cx + s * 0.55, cy + s * 0.55], radius=8, fill=color)
        d.rectangle([cx - s * 0.22, cy - s * 0.22, cx + s * 0.22, cy + s * 0.22], fill=PAPER)
        for i in (-1, 0, 1):
            d.line([cx + i * s * 0.32, cy - s * 0.85, cx + i * s * 0.32, cy - s * 0.55], fill=color, width=4)
            d.line([cx + i * s * 0.32, cy + s * 0.55, cx + i * s * 0.32, cy + s * 0.85], fill=color, width=4)
            d.line([cx - s * 0.85, cy + i * s * 0.32, cx - s * 0.55, cy + i * s * 0.32], fill=color, width=4)
            d.line([cx + s * 0.55, cy + i * s * 0.32, cx + s * 0.85, cy + i * s * 0.32], fill=color, width=4)
    elif kind == "bitcoin":
        # bold B with two strokes, then a red down arrow at the lower right
        d.text((cx - 2, cy - 4), "B", font=font("DejaVuSans-Bold.ttf", 44), fill=color, anchor="mm")
        d.line([cx - 12, cy - 26, cx - 12, cy + 26], fill=color, width=4)
        d.line([cx + 12, cy - 26, cx + 12, cy + 26], fill=color, width=4)
        ax, ay = cx + s * 0.62, cy + s * 0.5
        d.line([ax, ay - 16, ax, ay + 10], fill=RED, width=6)
        d.polygon([(ax - 9, ay + 2), (ax + 9, ay + 2), (ax, ay + 16)], fill=RED)
    elif kind == "parliament":
        # domed parliament building with columns and a small flag
        d.line([cx, cy - s * 0.95, cx, cy - s * 0.68], fill=color, width=3)
        d.polygon([(cx, cy - s * 0.95), (cx + s * 0.28, cy - s * 0.86), (cx, cy - s * 0.77)], fill=RED)
        d.polygon([(cx - s * 0.5, cy - s * 0.1), (cx, cy - s * 0.7), (cx + s * 0.5, cy - s * 0.1)], fill=color)
        d.rectangle([cx - s * 0.62, cy - s * 0.1, cx + s * 0.62, cy + s * 0.05], fill=color)
        for i in (-2, -1, 0, 1, 2):
            d.rectangle([cx + i * s * 0.22 - 4, cy + s * 0.05, cx + i * s * 0.22 + 4, cy + s * 0.6], fill=color)
        d.rectangle([cx - s * 0.62, cy + s * 0.6, cx + s * 0.62, cy + s * 0.72], fill=color)
    elif kind == "bank":
        # coin stack with a yen sign
        d.ellipse([cx - s * 0.5, cy + s * 0.35, cx + s * 0.5, cy + s * 0.6], fill=GOLD)
        d.rectangle([cx - s * 0.5, cy + s * 0.12, cx + s * 0.5, cy + s * 0.45], fill=GOLD)
        d.ellipse([cx - s * 0.5, cy + s * 0.0, cx + s * 0.5, cy + s * 0.25], fill=(240, 200, 90))
        d.ellipse([cx - s * 0.38, cy - s * 0.28, cx + s * 0.38, cy - s * 0.03], fill=GOLD)
        d.rectangle([cx - s * 0.38, cy - s * 0.4, cx + s * 0.38, cy - s * 0.18], fill=GOLD)
        d.ellipse([cx - s * 0.38, cy - s * 0.52, cx + s * 0.38, cy - s * 0.27], fill=(240, 200, 90))
        d.text((cx, cy - s * 0.72), "\u00a5", font=font("DejaVuSans-Bold.ttf", 34), fill=color, anchor="mm")
    elif kind == "elnino":
        # sun over three waves
        sx, sy = cx, cy - s * 0.3
        for k in range(8):
            a = math.pi * k / 4
            x0 = sx + math.cos(a) * s * 0.32
            y0 = sy + math.sin(a) * s * 0.32
            x1 = sx + math.cos(a) * s * 0.55
            y1 = sy + math.sin(a) * s * 0.55
            d.line([x0, y0, x1, y1], fill=(245, 196, 66), width=4)
        d.ellipse([sx - s * 0.26, sy - s * 0.26, sx + s * 0.26, sy + s * 0.26], fill=(245, 196, 66))
        for j, wy in enumerate((0.35, 0.55, 0.75)):
            y = cy + s * wy
            amp = 7 if j != 1 else 5
            pts = []
            for t in range(0, 61):
                x = cx - s * 0.6 + t * (s * 1.2) / 60
                pts.append((x, y + amp * math.sin(t / 60 * math.pi * 2)))
            d.line(pts, fill=color, width=5)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 132], fill=NAVY)
    centre_text(d, (W // 2, 24), "THE WORLD IN ONE PICTURE", F_EYEBROW, (214, 196, 150))
    centre_text(d, (W // 2, 54), "FRIDAY 4 DECEMBER 2026", F_DATE, (255, 253, 247))
    d.line([28, 126, W - 28, 126], fill=GOLD, width=4)
    centre_text(
        d,
        (W // 2, 148),
        "Six stories that made the day \u2014 from Kyiv to Beijing",
        F_SUB,
        MUTED,
    )

    # ---- story grid: 3 columns x 2 rows of tall cards ----
    mx, gx, gy = 24, 14, 14
    top = 188
    pw = (W - 2 * mx - 2 * gx) // 3
    ph = (H - top - 48 - gy) // 2
    for i, st in enumerate(STORIES):
        x = mx + (i % 3) * (pw + gx)
        y = top + (i // 3) * (ph + gy)
        d.rounded_rectangle([x, y, x + pw, y + ph], radius=12, fill=CARD, outline=INK, width=2)
        d.rectangle([x + 12, y, x + pw - 12, y + 6], fill=st["color"])
        # medallion pictogram
        mcx, mcy = x + pw // 2, y + 62
        d.ellipse([mcx - 44, mcy - 44, mcx + 44, mcy + 44], outline=st["color"], width=3)
        d.ellipse([mcx - 40, mcy - 40, mcx + 40, mcy + 40], fill=(255, 255, 255))
        draw_icon(d, st["icon"], mcx, mcy, st["color"])
        # kicker
        centre_text(d, (x + pw // 2, y + 122), st["kicker"], F_KICK, st["color"])
        # headline: wrapped to the card, centred, at most three lines
        head_lines = wrap(d, st["headline"], F_HEAD, pw - 36)[:3]
        hy = y + 150
        for ln in head_lines:
            centre_text(d, (x + pw // 2, hy), ln, F_HEAD, INK)
            hy += 31
        # body (wrapped, centred); fewer lines when the headline took three
        body_lines = wrap(d, st["body"], F_BODY, pw - 40)
        by = hy + 10
        for ln in body_lines[: 6 if len(head_lines) <= 2 else 5]:
            centre_text(d, (x + pw // 2, by), ln, F_BODY, BODY)
            by += 23
        # story number
        d.text((x + pw - 18, y + ph - 26), str(i + 1), font=F_NUM, fill=MUTED, anchor="ra")

    # ---- footer ----
    d.line([28, H - 40, W - 28, H - 40], fill=INK, width=2)
    d.text(
        (28, H - 32),
        "Reported on 4 December 2026  \u00b7  Sources: Reuters, AP, AFP, WMO, Al Jazeera",
        font=F_FOOT,
        fill=MUTED,
    )
    d.text((W - 28, H - 32), "One day. One picture.", font=F_FOOT, fill=RED, anchor="ra")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
