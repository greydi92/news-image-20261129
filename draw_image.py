#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page (1024x1024 PNG).

Front-page layout, flat vector-style panels, all text rendered with PIL so
every headline is crisp and correctly spelled. No photos, no downloaded
images, no network. Run: python3 draw_image.py  ->  entry.png
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
NAVY = (22, 35, 63)
NAVY2 = (30, 48, 84)
RED = (179, 39, 30)
GOLD = (201, 162, 39)
INK = (26, 26, 26)
GREY = (90, 88, 80)
PANEL = (255, 253, 246)
PANEL2 = (239, 233, 218)
LINE = (180, 172, 150)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading=None):
    """Draw wrapped text, return y after last line."""
    leading = leading or int(fnt.size * 1.25)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED, size=21):
    draw.text((x, y), text, font=font(SANS_B, size), fill=color)
    return y + size + 8


def ballot_box(draw, x, y, w, h):
    """Ballot box in Spanish red/yellow over navy (no slip above the box)."""
    # shadow + box
    draw.rounded_rectangle([x + 5, y + 8, x + w, y + h], radius=8, fill=(210, 200, 175))
    draw.rounded_rectangle([x, y, x + w - 5, y + h - 8], radius=8, fill=NAVY)
    # Spanish flag stripes across the box
    draw.rectangle([x, y + 26, x + w - 5, y + 44], fill=(170, 21, 27))
    draw.rectangle([x, y + 44, x + w - 5, y + 62], fill=(241, 191, 0))
    draw.rectangle([x, y + 62, x + w - 5, y + 80], fill=(170, 21, 27))
    # slot
    draw.rounded_rectangle([x + w * 0.30, y + 6, x + w * 0.70, y + 16], radius=5, fill=(12, 20, 38))
    # "VOTE" in navy on the yellow stripe
    d_text = "VOTE"
    tw = draw.textlength(d_text, font=font(SANS_B, 20))
    draw.text((x + (w - 5) / 2 - tw / 2, y + 42), d_text, font=font(SANS_B, 20), fill=NAVY)


def seismograph(draw, x, y, w, h):
    """Zigzag quake trace on a card."""
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=(255, 253, 246),
                           outline=LINE, width=2)
    pts = [(x + 10, y + h // 2)]
    import random
    rnd = random.Random(29)
    px = x + 10
    while px < x + w - 10:
        step = rnd.randint(8, 22)
        px = min(px + step, x + w - 10)
        amp = rnd.choice([3, 5, 6, 14, 18, 8, 20, 6, 4])
        pts.append((px, y + h // 2 + rnd.choice([-1, 1]) * amp))
    draw.line(pts, fill=RED, width=3, joint="curve")


def tennis_ball(draw, cx, cy, r):
    """Tennis ball with classic curved seams bowing outward ("(" left, ")" right)."""
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(200, 212, 60),
                 outline=(140, 150, 30), width=3)
    # left seam: left side of an ellipse centred just right of centre -> "("
    draw.arc([cx - r * 1.0, cy - r * 0.85, cx + r * 0.8, cy + r * 0.85],
             120, 240, fill=(255, 255, 255), width=6)
    # right seam: right side of an ellipse centred just left of centre -> ")"
    draw.arc([cx - r * 0.8, cy - r * 0.85, cx + r * 1.0, cy + r * 0.85],
             300, 60, fill=(255, 255, 255), width=6)


def hemicycle(draw, cx, cy):
    """Mini parliament hemicycle: three arcs of seat dots in party colours."""
    import math
    colors = [(170, 21, 27), (30, 48, 132), (201, 162, 39), (90, 88, 80)]
    for ri, r in enumerate((34, 24, 13)):
        n = max(3, int(3.14159 * r / 13))
        for i in range(n + 1):
            a = math.pi * i / n
            x = cx + r * math.cos(a)
            y = cy - r * math.sin(a)
            c = colors[(i + ri) % len(colors)]
            draw.ellipse([x - 4, y - 4, x + 4, y + 4], fill=c)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((W // 2, 16), "THE WORLD IN ONE PICTURE", font=font(SERIF_B, 52),
           fill=(255, 255, 255), anchor="ma")
    d.line([(60, 84), (W - 60, 84)], fill=GOLD, width=2)
    d.text((W // 2, 92), "SUNDAY, 29 NOVEMBER 2026", font=font(SANS_B, 26),
           fill=GOLD, anchor="ma")

    # ---------- lead: Spain votes ----------
    lx, ly, lw = 24, 138, 604
    d.rectangle([lx, ly, lx + lw, 500], fill=PANEL, outline=LINE, width=2)
    y = ly + 16
    y = kicker(d, lx + 20, y, "SPAIN  •  ELECTION DAY")
    d.text((lx + 20, y), "SPAIN VOTES", font=font(SERIF_B, 56), fill=NAVY)
    y += 66
    d.text((lx + 20, y), "TODAY", font=font(SERIF_B, 56), fill=RED)
    y += 68
    y = text_block(d, lx + 20, y,
                   "Snap general election puts Pedro Sánchez's eight years "
                   "in power on the line: 38.7 million voters, 350 seats, "
                   "176 for a majority.",
                   font(SANS, 22), INK, lw - 40, leading=28)
    y += 12
    d.text((lx + 20, y), "Polls open 09:00–20:00 CET.",
           font=font(SANS, 18), fill=GREY)
    d.text((lx + 20, y + 24), "People's Party leads the polls.",
           font=font(SANS, 18), fill=GREY)
    hemicycle(d, lx + 126, 496)
    ballot_box(d, lx + 380, 404, 200, 82)

    # ---------- right column: Israel + Myanmar ----------
    rx, rw = 652, 348
    # Israel
    d.rectangle([rx, 138, rx + rw, 312], fill=PANEL, outline=LINE, width=2)
    y = 138 + 14
    y = kicker(d, rx + 18, y, "ISRAEL", size=19)
    y = text_block(d, rx + 18, y, "NETANYAHU OFFERS RIVAL FIRST TURN",
                   font(SERIF_B, 22), NAVY, rw - 36, leading=28)
    y += 4
    text_block(d, rx + 18, y,
               "Unity talks: Eisenkot would serve first in a rotation. "
               "The two sides meet Sunday morning.",
               font(SANS, 17), INK, rw - 36, leading=21)
    # Myanmar
    d.rectangle([rx, 326, rx + rw, 500], fill=PANEL2, outline=LINE, width=2)
    y = 326 + 14
    y = kicker(d, rx + 18, y, "MYANMAR", size=19)
    y = text_block(d, rx + 18, y, "AIRSTRIKES KILL ABOUT 60",
                   font(SERIF_B, 24), NAVY, rw - 36, leading=30)
    y += 4
    text_block(d, rx + 18, y,
               "Three days of strikes, witnesses say: 29 dead at a "
               "school, 21 at a wedding — five of them children.",
               font(SANS, 17), INK, rw - 36, leading=21)

    # ---------- middle row: California + Davis Cup ----------
    my = 520
    # California
    d.rectangle([24, my, 500, 770], fill=PANEL, outline=LINE, width=2)
    y = my + 14
    y = kicker(d, 44, y, "CALIFORNIA")
    y = text_block(d, 44, y, "5.0 QUAKE RATTLES LOS ANGELES",
                   font(SERIF_B, 30), NAVY, 432, leading=36)
    y += 4
    y = text_block(d, 44, y,
                   "A magnitude 5.0 quake off Manhattan Beach shakes "
                   "Los Angeles; a 4.5 aftershock followed, no major damage.",
                   font(SANS, 19), INK, 432, leading=24)
    seismograph(d, 44, 714, 300, 44)
    # Davis Cup
    d.rectangle([524, my, 1000, 770], fill=PANEL2, outline=LINE, width=2)
    y = my + 14
    y = kicker(d, 544, y, "DAVIS CUP  •  BOLOGNA")
    y = text_block(d, 544, y, "ALCARAZ POWERS SPAIN INTO THE FINAL",
                   font(SERIF_B, 30), NAVY, 432, leading=36)
    y += 4
    y = text_block(d, 544, y,
                   "Spain beat Britain 2–0: Jodar downed Norrie 6–2, 7–5, "
                   "then Alcaraz beat Fery 6–2, 6–1 — both in straight sets.",
                   font(SANS, 20), INK, 432, leading=26)
    text_block(d, 544, y, "Final vs Italy today, 2pm UK. "
               "Spain are favourites — Sinner is out for Italy.",
               font(SANS, 20), INK, 432, leading=26)
    tennis_ball(d, 922, 724, 34)

    # ---------- bottom row: New Zealand + Chess ----------
    by = 790
    d.rectangle([24, by, 500, 950], fill=PANEL2, outline=LINE, width=2)
    y = by + 12
    y = kicker(d, 44, y, "NEW ZEALAND", size=19)
    y = text_block(d, 44, y, "ELECTION DEADLOCK",
                   font(SERIF_B, 26), NAVY, 432, leading=31)
    y += 2
    text_block(d, 44, y,
               "No party wins a majority — Qiulae Wong's Opportunity "
               "holds the balance of power. If no deal, a new "
               "election looms.",
               font(SANS, 19), INK, 432, leading=24)
    d.rectangle([524, by, 1000, 950], fill=PANEL, outline=LINE, width=2)
    y = by + 12
    y = kicker(d, 544, y, "WORLD CHESS  •  GENEVA", size=19)
    y = text_block(d, 544, y, "GUKESH HELD, 2–2",
                   font(SERIF_B, 26), NAVY, 432, leading=31)
    y += 2
    text_block(d, 544, y,
               "Sindarov holds the champion in Game 4; scores level "
               "after four games. Game 5 is today, 15:00 CET.",
               font(SANS, 19), INK, 432, leading=24)

    # ---------- footer ----------
    d.rectangle([0, 962, W, H], fill=NAVY)
    d.text((W // 2, 970), "ALSO TODAY:  US East Coast storm floods homes — 160,000 without power",
           font=font(SANS, 18), fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 994), "India beat China 3–1 to win the Women's Asian Champions Trophy",
           font=font(SANS, 18), fill=GOLD, anchor="ma")

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
