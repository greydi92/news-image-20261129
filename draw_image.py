"""Draw the front page for Sunday 29 November 2026.

Everything is drawn here with Pillow: no photos, no downloads, no
network. The page is measured before it is painted -- every headline is
fitted to its panel and every body is wrapped to the column width --
so no text can clip or overlap. The output is deterministic: no
randomness, no clock, no environment input, so two runs write
byte-identical PNGs.

Layout (1024 x 1024):
  masthead band, two columns of story panels, footer band.
  Left column:  Spain, California, New Zealand.
  Right column: Israel, Myanmar, Davis Cup, World Chess.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024

PAPER = (246, 240, 221)      # warm newsprint cream
PANEL = (255, 253, 245)      # near-white panel fill
PANEL_EDGE = (216, 205, 178) # thin tan rule around panels
INK = (26, 32, 48)           # headline navy-black
NAVY = (22, 33, 63)          # masthead / footer band
NAVY_DEEP = (16, 24, 48)     # ballot lid
RED = (176, 38, 46)          # kickers, accents, waveform
GOLD = (214, 158, 58)        # masthead rule and date, footer line 2
BODY_INK = (38, 38, 38)      # body copy
FOOT_INK = (96, 88, 72)      # small grey-brown caption

SERIF_CANDIDATES = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
]
SERIF_BOLD_CANDIDATES = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
]
SANS_BOLD_CANDIDATES = [
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]

MARGIN = 24
GUTTER = 16
COL_W = (PAGE_W - 2 * MARGIN - GUTTER) // 2
PAD = 16
CONTENT_TOP = 126
CONTENT_BOTTOM = 950
FOOTER_TOP = 962
MASTHEAD_H = 112

_font_cache = {}


def load_font(candidates, size):
    """First usable face from the candidate list, cached per size."""
    key = (tuple(candidates), size)
    if key not in _font_cache:
        last_error = None
        for path in candidates:
            try:
                _font_cache[key] = ImageFont.truetype(path, size)
                break
            except (OSError, IOError) as err:  # noqa: BLE001 - try next face
                last_error = err
        else:
            raise RuntimeError(f"no usable font in {candidates}") from last_error
    return _font_cache[key]


def wrap(draw, text, font, width):
    """Greedy word wrap; returns the list of lines that fit width."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = f"{current} {word}".strip()
        if not current or draw.textlength(trial, font=font) <= width:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def fit_font(draw, lines, candidates, start_size, width):
    """Largest size at which every line fits width; steps down by 1."""
    size = start_size
    while size > 10:
        font = load_font(candidates, size)
        if all(draw.textlength(line, font=font) <= width for line in lines):
            return font, size
        size -= 1
    return load_font(candidates, 10), 10


# ---------------------------------------------------------------- stories

# Each story: kicker, headline lines with their colours, body copy,
# optional small footer line, optional drawn illustration.
LEFT_STORIES = [
    {
        "kicker": "SPAIN  \u2022  ELECTION DAY",
        "head": [("SPAIN VOTES", INK), ("TODAY", RED)],
        "body": (
            "Snap general election puts Pedro S\u00e1nchez's eight years in "
            "power on the line: 38.6 million voters, 350 seats, 176 for a "
            "majority."
        ),
        "foot": "Polls open 09:00\u201320:00 CET",
        "art": "ballot",
    },
    {
        "kicker": "CALIFORNIA",
        "head": [("5.0 QUAKE RATTLES", INK), ("LOS ANGELES", INK)],
        "body": (
            "A magnitude 5.0 quake off Manhattan Beach shakes Los Angeles; "
            "a 4.5 aftershock followed, no major damage."
        ),
        "art": "seismo",
    },
    {
        "kicker": "NEW ZEALAND",
        "head": [("ELECTION DEADLOCK", INK)],
        "body": (
            "No party has a majority \u2014 Qiulae Wong's Opportunity holds "
            "the balance of power. No deal means a new election."
        ),
    },
]

RIGHT_STORIES = [
    {
        "kicker": "ISRAEL",
        "head": [("NETANYAHU OFFERS", INK), ("RIVAL FIRST TURN", INK)],
        "body": (
            "Eisenkot serves first in a rotation; talks resume Sunday "
            "morning."
        ),
    },
    {
        "kicker": "MYANMAR",
        "head": [("AIRSTRIKES KILL", INK), ("ABOUT 60", INK)],
        "body": "29 dead at a school, 21 at a wedding \u2014 five of them children.",
    },
    {
        "kicker": "DAVIS CUP  \u2022  BOLOGNA",
        "head": [("ALCARAZ SENDS", INK), ("SPAIN TO FINAL", INK)],
        "body": (
            "Spain beat Britain 2\u20130: Jodar downed Norrie 6\u20132, 7\u20135, "
            "then Alcaraz beat Fery 6\u20132, 6\u20131. Final vs Italy today, "
            "3pm CET."
        ),
    },
    {
        "kicker": "WORLD CHESS  \u2022  GENEVA",
        "head": [("GUKESH HELD, 2\u20132", INK)],
        "body": "Scores level after four games; Game 5 is today, 15:00 CET.",
    },
]

FOOTER_LINES = [
    (
        "ALSO TODAY:  US East Coast storm floods homes \u2014 160,000 "
        "without power",
        (255, 255, 255),
    ),
    (
        "India beat China 3-1 to win the Women's Asian Champions Trophy",
        GOLD,
    ),
]

# Normalised seismograph trace: (x fraction, y fraction, 0.5 = centre).
WAVEFORM = [
    (0.00, 0.50), (0.06, 0.50), (0.10, 0.28), (0.14, 0.72),
    (0.18, 0.42), (0.22, 0.58), (0.26, 0.50), (0.30, 0.18),
    (0.34, 0.82), (0.38, 0.38), (0.42, 0.62), (0.46, 0.50),
    (0.54, 0.50), (0.58, 0.30), (0.62, 0.70), (0.66, 0.44),
    (0.70, 0.56), (0.76, 0.50), (0.86, 0.50), (1.00, 0.50),
]

BALLOT_W = 150
BALLOT_H = 72
SEISMO_W = 118
SEISMO_H = 56


# ------------------------------------------------------------- measuring

def measure_panel(draw, story, head_size, body_size):
    """Height the panel needs at the given type sizes."""
    inner = COL_W - 2 * PAD
    head_width = inner - (SEISMO_W + 12) if story.get("art") == "seismo" else inner
    head_font, _ = fit_font(
        draw, [text for text, _ in story["head"]],
        SERIF_BOLD_CANDIDATES, head_size, head_width,
    )
    body_font = load_font(SERIF_CANDIDATES, body_size)
    body_lines = wrap(draw, story["body"], body_font, inner)

    height = 14                       # top padding
    height += 24                      # kicker line
    height += 4
    height += len(story["head"]) * int(head_size * 1.04) + 6
    height += len(body_lines) * int(body_size * 1.32)
    if story.get("art") == "ballot" or story.get("foot"):
        height += 8 + max(BALLOT_H if story.get("art") == "ballot" else 0, 22)
    height += 14                      # bottom padding
    return height


def layout_columns(draw):
    """Type sizes and per-panel heights so both columns fill the page.

    Shrinks the type a point at a time until the taller column fits,
    then spreads any leftover space evenly as extra bottom padding.
    """
    head_size, body_size = 42, 23
    while True:
        left = [measure_panel(draw, s, head_size, body_size) for s in LEFT_STORIES]
        right = [measure_panel(draw, s, head_size, body_size) for s in RIGHT_STORIES]
        room = CONTENT_BOTTOM - CONTENT_TOP
        left_total = sum(left) + GUTTER * (len(left) - 1)
        right_total = sum(right) + GUTTER * (len(right) - 1)
        if max(left_total, right_total) <= room:
            break
        if body_size > 19:
            body_size -= 1
        elif head_size > 34:
            head_size -= 1
        else:
            break

    def spread(heights):
        total = sum(heights) + GUTTER * (len(heights) - 1)
        slack = (CONTENT_BOTTOM - CONTENT_TOP) - total
        extra, remainder = divmod(max(slack, 0), len(heights))
        return [h + extra + (1 if i < remainder else 0) for i, h in enumerate(heights)]

    return head_size, body_size, spread(left), spread(right)


# -------------------------------------------------------------- painting

def paint_ballot(draw, x, y):
    """Spanish-flag ballot box with a VOTE label on the yellow band."""
    draw.rectangle([x, y, x + BALLOT_W, y + 14], fill=NAVY_DEEP)
    draw.rectangle(
        [x + BALLOT_W // 2 - 30, y + 4, x + BALLOT_W // 2 + 30, y + 10],
        fill=(8, 12, 26),
    )
    draw.rectangle([x, y + 14, x + BALLOT_W, y + 32], fill=(198, 40, 48))
    draw.rectangle([x, y + 32, x + BALLOT_W, y + 52], fill=(242, 194, 48))
    draw.rectangle([x, y + 52, x + BALLOT_W, y + BALLOT_H], fill=(198, 40, 48))
    label = load_font(SANS_BOLD_CANDIDATES, 26)
    draw.text(
        (x + BALLOT_W // 2, y + 42), "VOTE",
        font=label, fill=NAVY_DEEP, anchor="mm",
    )


def paint_seismo(draw, x, y):
    """Small framed seismograph trace in red on white."""
    draw.rounded_rectangle(
        [x, y, x + SEISMO_W, y + SEISMO_H],
        radius=8, fill=(255, 255, 255), outline=PANEL_EDGE, width=2,
    )
    pad = 8
    points = [
        (x + pad + fx * (SEISMO_W - 2 * pad),
         y + pad + fy * (SEISMO_H - 2 * pad))
        for fx, fy in WAVEFORM
    ]
    draw.line(points, fill=RED, width=3, joint="curve")


def paint_panel(draw, x, y, width, height, story, head_size, body_size):
    """One bordered story panel; text is top-anchored, art bottom-anchored."""
    draw.rectangle(
        [x, y, x + width, y + height], fill=PANEL, outline=PANEL_EDGE, width=2,
    )
    inner = width - 2 * PAD
    cursor = y + 14

    kicker_font = load_font(SANS_BOLD_CANDIDATES, 19)
    draw.text((x + PAD, cursor), story["kicker"], font=kicker_font, fill=RED)
    cursor += 24 + 4

    head_width = inner - (SEISMO_W + 12) if story.get("art") == "seismo" else inner
    head_font, _ = fit_font(
        draw, [text for text, _ in story["head"]],
        SERIF_BOLD_CANDIDATES, head_size, head_width,
    )
    line_h = int(head_size * 1.04)
    for text, colour in story["head"]:
        draw.text((x + PAD, cursor), text, font=head_font, fill=colour)
        cursor += line_h
    cursor += 6

    if story.get("art") == "seismo":
        paint_seismo(draw, x + PAD + head_width + 12, y + 14 + 28)

    body_font = load_font(SERIF_CANDIDATES, body_size)
    body_lines = wrap(draw, story["body"], body_font, inner)
    body_leading = int(body_size * 1.32)
    for line in body_lines:
        draw.text((x + PAD, cursor), line, font=body_font, fill=BODY_INK)
        cursor += body_leading

    bottom = y + height - PAD
    if story.get("art") == "ballot":
        paint_ballot(draw, x + width - PAD - BALLOT_W, bottom - BALLOT_H)
    if story.get("foot"):
        foot_font = load_font(SERIF_CANDIDATES, 18)
        draw.text(
            (x + PAD, bottom - 20), story["foot"], font=foot_font, fill=FOOT_INK,
        )


def paint_masthead(draw):
    """Navy band: paper name, gold rule, gold date line."""
    draw.rectangle([0, 0, PAGE_W, MASTHEAD_H], fill=NAVY)
    title = "THE WORLD IN ONE PICTURE"
    title_font, _ = fit_font(
        draw, [title], SERIF_BOLD_CANDIDATES, 64, PAGE_W - 2 * MARGIN,
    )
    draw.text(
        (PAGE_W // 2, 12), title, font=title_font, fill=(255, 255, 255),
        anchor="ma",
    )
    draw.line([72, 80, PAGE_W - 72, 80], fill=GOLD, width=3)
    date_font = load_font(SANS_BOLD_CANDIDATES, 25)
    draw.text(
        (PAGE_W // 2, 86), "SUNDAY, 29 NOVEMBER 2026",
        font=date_font, fill=GOLD, anchor="ma",
    )


def paint_footer(draw):
    """Navy band: two centred lines, white then gold."""
    draw.rectangle([0, FOOTER_TOP, PAGE_W, PAGE_H], fill=NAVY)
    line_font, _ = fit_font(
        draw, [text for text, _ in FOOTER_LINES],
        SANS_BOLD_CANDIDATES, 25, PAGE_W - 2 * MARGIN,
    )
    y = FOOTER_TOP + 8
    for text, colour in FOOTER_LINES:
        draw.text(
            (PAGE_W // 2, y), text, font=line_font, fill=colour, anchor="ma",
        )
        y += 26


def build_page():
    """Render the whole 1024x1024 front page and return the image."""
    image = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(image)
    paint_masthead(draw)

    head_size, body_size, left_heights, right_heights = layout_columns(draw)
    left_x = MARGIN
    right_x = MARGIN + COL_W + GUTTER

    y = CONTENT_TOP
    for story, height in zip(LEFT_STORIES, left_heights):
        paint_panel(draw, left_x, y, COL_W, height, story, head_size, body_size)
        y += height + GUTTER

    y = CONTENT_TOP
    for story, height in zip(RIGHT_STORIES, right_heights):
        paint_panel(draw, right_x, y, COL_W, height, story, head_size, body_size)
        y += height + GUTTER

    paint_footer(draw)
    return image
