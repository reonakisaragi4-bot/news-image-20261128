#!/usr/bin/env python3
"""Render the 28 November 2026 world-news poster, 1024x1024, deterministic.

The thirty stories below are the final set for this edition, taken from
~/workspace/makefun/rkstore89/news-image-28-notes.md (32 candidates plus the
~15:50 WIB top-up) after the build-time re-checks:

- Three features: Taiwan's local elections and nuclear referendum, the
  Victoria state election landslide, and Auburn's Iron Bowl upset of Alabama.
- Twenty-seven grid stories covering conflict, elections, economy, law,
  climate, tech and sport across Asia, Europe, the Americas and Africa.
- Dropped at build: the Canary Islands boat (the rescue was Fri 27 Nov,
  already a 27 Nov story) and the German 2027 budget (the Bundestag vote
  was Fri 27 Nov, 317-260, per Reuters) — both date traps caught by the
  re-check. The EPA Iowa follow-up, the Albanese travel item and the
  grab-bag of extra football results were cut for space.
- Re-verified tolls: Kunar school blast 10 killed, 110 hurt, mostly
  children (later AP wire, up from the first 7/99 report; the single-source
  claim of 25 is not used). Myanmar wedding strike about 20 killed in Moe
  Bye (AFP/AP). Black Friday $13.1bn is used because Adobe's final figure
  was first reported on Sat 28 Nov, which the rules count. FIDE Game 4
  (Gukesh-Sindarov draw, 2-2) was verified on Sat 28 Nov and takes the
  slot freed by the German budget trap.
- No US-markets panel: markets did not trade on Saturday. No 27 Nov
  story is repeated here.
"""

import os

from PIL import Image, ImageDraw, ImageFont

CANVAS = 1024
SIDE = 28
BETWEEN = 12

INK_NAVY = (11, 23, 40)
INK_NAVY_2 = (22, 42, 70)
BRASS = (198, 158, 36)
PAPER = (248, 245, 238)
CARD = (255, 255, 255)
TEXT = (18, 24, 34)
FAINT = (90, 98, 112)
RULE = (198, 158, 36)
FOOT_GREY = (158, 168, 182)

FONT_ROOTS = (
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/truetype/liberation",
    "/usr/share/fonts/truetype/noto",
)


def find_font(style, size):
    """Return a truetype font for the requested style, or the PIL default."""
    candidates = {
        "mast": ("DejaVuSerif-Bold.ttf", "LiberationSerif-Bold.ttf",
                 "NotoSerif-Bold.ttf"),
        "bold": ("DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf",
                 "NotoSans-Bold.ttf"),
        "plain": ("DejaVuSans.ttf", "LiberationSans-Regular.ttf",
                  "NotoSans-Regular.ttf"),
    }[style]
    for root in FONT_ROOTS:
        for name in candidates:
            path = os.path.join(root, name)
            if os.path.isfile(path):
                return ImageFont.truetype(path, size)
    return ImageFont.load_default(size)


MAST_FONT = find_font("mast", 54)
DATE_FONT = find_font("bold", 21)
FEAT_HEAD_FONT = find_font("bold", 19)
FEAT_BODY_FONT = find_font("plain", 13)
CHIP_FONT = find_font("bold", 10)
CELL_HEAD_FONT = find_font("bold", 13)
CELL_BODY_FONT = find_font("plain", 11)
FOOT_FONT = find_font("plain", 12)
NUM_FONT = find_font("bold", 11)

TAG_COLOURS = {
    "CONFLICT": (176, 32, 32),
    "ELECTION": (28, 96, 168),
    "ECONOMY": (28, 128, 70),
    "SPORT": (198, 108, 26),
    "DIPLOMACY": (88, 80, 160),
    "LAW": (88, 96, 110),
    "CLIMATE": (18, 140, 116),
    "TECH": (122, 58, 150),
    "AMERICAS": (106, 50, 128),
    "EUROPE": (70, 130, 190),
    "ASIA": (0, 110, 140),
    "AFRICA": (146, 82, 18),
}


def fit(draw, text, font, max_w):
    """Greedily split text into lines no wider than max_w pixels."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_w:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def chip(draw, x, y, label):
    """Paint a small coloured tag pill and return its width."""
    colour = TAG_COLOURS.get(label, FAINT)
    width = draw.textlength(label, font=CHIP_FONT) + 12
    draw.rounded_rectangle([x, y, x + width, y + 15], radius=4, fill=colour)
    draw.text((x + 6, y + 2), label, font=CHIP_FONT, fill=(255, 255, 255))
    return width


def paint_feature(draw, box, rank, tag, head, body):
    """One of the three large cards at the top of the poster."""
    x, y, w, h = box
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=CARD)
    draw.rectangle([x, y, x + w, y + 5], fill=TAG_COLOURS.get(tag, FAINT))
    chip(draw, x + 12, y + 14, tag)
    rank_text = "TOP %d" % rank
    rank_w = draw.textlength(rank_text, font=NUM_FONT)
    draw.text((x + w - 12 - rank_w, y + 15), rank_text, font=NUM_FONT,
              fill=FAINT)
    pen = y + 36
    for line in fit(draw, head, FEAT_HEAD_FONT, w - 24)[:2]:
        draw.text((x + 12, pen), line, font=FEAT_HEAD_FONT, fill=TEXT)
        pen += 22
    for line in fit(draw, body, FEAT_BODY_FONT, w - 24)[:3]:
        draw.text((x + 12, pen), line, font=FEAT_BODY_FONT, fill=FAINT)
        pen += 16


def paint_story(draw, box, num, tag, head, body):
    """One of the 27 small cells in the grid below the features."""
    x, y, w, h = box
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=CARD)
    draw.rectangle([x, y, x + 4, y + h], fill=TAG_COLOURS.get(tag, FAINT))
    chip(draw, x + 12, y + 7, tag)
    num_text = "%02d" % num
    num_w = draw.textlength(num_text, font=NUM_FONT)
    draw.text((x + w - 12 - num_w, y + 8), num_text, font=NUM_FONT,
              fill=FAINT)
    pen = y + 26
    for line in fit(draw, head, CELL_HEAD_FONT, w - 22)[:2]:
        draw.text((x + 11, pen), line, font=CELL_HEAD_FONT, fill=TEXT)
        pen += 16
    for line in fit(draw, body, CELL_BODY_FONT, w - 22)[:2]:
        draw.text((x + 11, pen), line, font=CELL_BODY_FONT, fill=FAINT)
        pen += 13


FEATURES = [
    ("ELECTION", "Taiwan votes: KMT keeps Taipei",
     "KMT wins 11 of 22 mayor and county races; Chiang Wan-an re-elected "
     "in Taipei with 53.7%. Nuclear referendum passes."),
    ("ELECTION", "Victoria: Coalition landslide",
     "Liberals end 12 years of Labor rule; Jess Wilson, 36, becomes the "
     "51st premier — the first woman elected to the job."),
    ("SPORT", "Auburn stuns No. 6 Alabama",
     "Auburn wins 30–23 in Tuscaloosa, first there since 2010, ending a "
     "six-game skid and likely ending Alabama's playoff hopes."),
]

GRID = [
    ("CONFLICT", "Blast by Afghan school kills 10",
     "Explosion at a mining depot beside a school in Kunar; 110 hurt, "
     "mostly children."),
    ("CONFLICT", "Russia claims 1,246 drones downed",
     "Moscow claims a record 1,246 Ukrainian drones downed overnight, "
     "400+ headed for the capital."),
    ("CONFLICT", "Houthi missile aimed at Riyadh",
     "Saudi defences intercept a cruise missile aimed at Riyadh, the "
     "third type fired in 72 hours."),
    ("CONFLICT", "Myanmar jets bomb a wedding",
     "Airstrikes on a wedding in Moe Bye kill about 20, including "
     "children; a market is also hit."),
    ("SPORT", "Chess: Game 4 ends in a draw",
     "Gukesh's 5.Be2 surprise and 9.Qb1 trap fail to break Sindarov; "
     "the title match stands 2–2."),
    ("DIPLOMACY", "Netanyahu offers unity deal",
     "PM says he would step aside for a unity government led first by "
     "ex-military chief Eisenkot."),
    ("ECONOMY", "Black Friday: $13.1bn online",
     "Adobe reports record US online sales, up 11.1% on last year, "
     "beating its $12.9bn forecast."),
    ("ECONOMY", "Trump-backed token falls 50%",
     "World Liberty Financial's token halves overnight, wiping out "
     "weeks of gains."),
    ("ECONOMY", "US trade deficit widens",
     "Goods deficit reaches $149.5bn in October, outpacing forecasts "
     "as imports climb."),
    ("ECONOMY", "Iran's rial hits record low",
     "The rial nears 3 million to the dollar as inflation and "
     "sanctions bite."),
    ("AMERICAS", "Macy's 100th parade, at last",
     "The postponed centenary Thanksgiving parade finally marches in "
     "New York with 100 balloons."),
    ("LAW", "Top court to rule on gun bans",
     "The US Supreme Court will decide whether assault-weapons bans "
     "breach the Second Amendment."),
    ("AMERICAS", "Argentina loses Falklands bid",
     "Buenos Aires fails to halt oil drilling off the UK-held Falkland "
     "Islands."),
    ("EUROPE", "Albania student protests flare",
     "Student protests against the government turn violent in Tirana "
     "on Independence Day."),
    ("EUROPE", "Tbilisi marks two years of protest",
     "Thousands march in Georgia's capital to mark two years of "
     "non-stop protests."),
    ("AMERICAS", "Peru helicopter crash kills 8",
     "An air force helicopter crashes in the VRAEM valley on a rescue "
     "mission; the pilot survives."),
    ("CLIMATE", "El Niño floods hit Peru, Ecuador",
     "Downpours linked to El Niño flood towns across Peru and Ecuador."),
    ("AFRICA", "South Sudan voter sign-up ends",
     "Registration closes for the first general elections since "
     "independence; polling is 11 Feb 2027."),
    ("ASIA", "Seoul police raid ministry",
     "Police raid the justice ministry and prosecution offices over a "
     "suspected records leak."),
    ("TECH", "College Board hacked",
     "A cyberattack on the SAT administrator exposes user data."),
    ("SPORT", "Russell takes Qatar GP pole",
     "George Russell heads Antonelli in qualifying for the Qatar Grand "
     "Prix."),
    ("SPORT", "Ohio State routs Michigan 45–0",
     "The rivalry's biggest margin and first Michigan shutout since "
     "1962; Jeremiah Smith sets a record."),
    ("SPORT", "Rivalry Saturday: upsets everywhere",
     "USC tops UCLA 45–10; Georgia blanks Georgia Tech 63–0; Notre "
     "Dame and Miami also win big."),
    ("SPORT", "Washington stuns Oregon in 2OT",
     "No. 24 Washington beats No. 12 Oregon 33–27; Demond Williams "
     "Jr. stars with four touchdowns."),
    ("SPORT", "Brentford 4–0 at Man Utd",
     "Brentford's first win at Old Trafford since 1937 spoils "
     "Pochettino's home debut."),
    ("SPORT", "Real Madrid's run ends at Alavés",
     "Alavés win 2–1 to end Real's 10-match winning run; Bellingham "
     "is sent off for diving."),
    ("SPORT", "Palmeiras lift Libertadores",
     "A 1–0 win over Estudiantes in Montevideo brings a fourth Copa "
     "Libertadores title."),
]


def compose():
    """Lay out the masthead, three features and 27 grid cells."""
    img = Image.new("RGB", (CANVAS, CANVAS), INK_NAVY)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, CANVAS, 8], fill=BRASS)

    title = "THE WORLD IN ONE DAY"
    title_w = d.textlength(title, font=MAST_FONT)
    d.text(((CANVAS - title_w) / 2, 24), title, font=MAST_FONT, fill=PAPER)
    day = "SATURDAY 28 NOVEMBER 2026"
    day_w = d.textlength(day, font=DATE_FONT)
    d.text(((CANVAS - day_w) / 2, 84), day, font=DATE_FONT, fill=BRASS)
    d.line([(SIDE, 116), (CANVAS - SIDE, 116)], fill=RULE, width=2)

    card_w = (CANVAS - 2 * SIDE - 2 * BETWEEN) // 3
    card_h = 148
    card_y = 128
    for i, (tag, head, body) in enumerate(FEATURES):
        box = (SIDE + i * (card_w + BETWEEN), card_y, card_w, card_h)
        paint_feature(d, box, i + 1, tag, head, body)

    grid_y = card_y + card_h + BETWEEN
    cell_h = 70
    row_gap = 8
    for k, (tag, head, body) in enumerate(GRID):
        row, col = divmod(k, 3)
        box = (SIDE + col * (card_w + BETWEEN),
               grid_y + row * (cell_h + row_gap),
               card_w, cell_h)
        paint_story(d, box, k + 4, tag, head, body)

    foot = ("30 stories  |  Every event above happened or was first "
            "reported on 28 November 2026")
    foot_w = d.textlength(foot, font=FOOT_FONT)
    d.text(((CANVAS - foot_w) / 2, 992), foot, font=FOOT_FONT,
           fill=FOOT_GREY)
    return img


def run():
    """Write entry.png into the output directory only."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    compose().save(path, format="PNG", optimize=True)
    print("wrote", path)


if __name__ == "__main__":
    run()
