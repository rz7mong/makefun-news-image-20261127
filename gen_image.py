#!/usr/bin/env python3
"""Build the make.fun news-image entry for Friday 27 November 2026.

One 1024x1024 newspaper-style page in a single consistent flat-vector
editorial style -- cream paper, navy, brick red, teal and ochre --
like the top-ranked entries: the 3 leads are AI-generated flat-vector
illustrations (assets/lead1-3.png, no text inside), one large bold
subject per small panel drawn in code, and a LIGHT world map drawn
from real Natural Earth 110m coastline data (land_data.py), with red
numbered pins.

Deterministic: no randomness, no wall-clock input, fixed fonts.
Usage: python3 main.py [output_path]
Writes /output/entry.png by default (or $MAKEFUN_OUTPUT_DIR/entry.png).
"""
import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

# The grader runs `python3 -P -s main.py`: -P keeps this script's own
# directory off sys.path, so a plain `from land_data import ...` fails.
# Add the script's directory explicitly so the sibling import works.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from land_data import LAND

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")

W, H = 1024, 1024

# ---- palette: one flat-vector editorial palette for the whole page ----
PAPER = (250, 244, 230)      # cream paper
PAPER_LT = (253, 248, 238)   # lighter cream (panel backgrounds)
NAVY = (16, 32, 64)
NAVY2 = (24, 48, 92)
RED = (158, 27, 32)          # brick red
RED_LT = (196, 52, 52)
TEAL = (46, 125, 107)
TEAL_DK = (27, 77, 66)
OCHRE = (201, 162, 39)       # gold
OCHRE_LT = (217, 192, 138)   # pale gold
INK = (24, 24, 24)
GREY = (90, 86, 78)
LINE = (120, 110, 92)
SAGE = (186, 196, 170)       # pale sage green-grey (map land)
SKY = (178, 205, 214)        # pale sky blue
SKY_DK = (120, 160, 180)
WHITE = (255, 255, 255)
GREEN = (46, 140, 70)        # checkmark green

# Fonts are bundled in the repo (fonts/) so the entry does not depend on
# which fonts the grader image happens to ship.
FONTS_DIR = os.path.join(HERE, "fonts")


def F(path, size):
    return ImageFont.truetype(path, size)


def SANS(size):
    return F(os.path.join(FONTS_DIR, "LiberationSans-Regular.ttf"), size)


def SANS_B(size):
    return F(os.path.join(FONTS_DIR, "LiberationSans-Bold.ttf"), size)


def SERIF(size):
    return F(os.path.join(FONTS_DIR, "NotoSerif-Regular.ttf"), size)


def SERIF_B(size):
    return F(os.path.join(FONTS_DIR, "NotoSerifDisplay-Bold.ttf"), size)


def SERIF_I(size):
    return F(os.path.join(FONTS_DIR, "NotoSerifDisplay-Italic.ttf"), size)


# ------------------------------------------------------------------ content
# Every fact below is the Friday 27 November 2026 (UTC) news as reported;
# wording, numbers, names and sources are reproduced exactly.

LEADS = [
    dict(n=1, place="BRUSSELS, BELGIUM", field="DIPLOMACY", cert="R",
         cert_word="REPORTED", tag="EU LOAN STALLS",
         head="EU fails to agree \u20ac45bn Ukraine loan after 14-hour talks",
         body="Leaders left Brussels with no deal on the \u20ac45bn loan for Kyiv "
              "or the \u20ac1.582tn budget for 2028\u20132034. Twenty-four states "
              "backed the loan; talks resume 17\u201318 Dec.",
         why="December now decides Kyiv\u2019s funding.",
         src="(Reuters, France 24)"),
    dict(n=2, place="WELLINGTON, N.Z.", field="DIPLOMACY", cert="R",
         cert_word="REPORTED", tag="HUNG PARLIAMENT",
         head="New Zealand vote ends hung as final count wipes out majority",
         body="The ruling coalition finished with 65 of 130 seats, one short of "
              "a majority. Newcomer Opportunity, with seven seats, now decides "
              "the next government.",
         why="A newcomer, 38, now holds the balance.",
         src="(Reuters, AP, WSJ)"),
    dict(n=3, place="NEW YORK, U.S.", field="MARKETS", cert="R",
         cert_word="REPORTED", tag="MARKETS ROAR BACK",
         head="Stocks roar back: S&P +1.6%, Nasdaq +2.3%",
         body="Wall Street rallied in a half-day session as chip shares bounced, "
              "capping its best week in over a year. Asia led: Shenzhen +7.2%, "
              "Kospi +4.3%, Nikkei +2.1%.",
         why="November\u2019s worst month ended on a high.",
         src="(Reuters, AP)"),
]

SMALL = [
    dict(n=4, place="GULF OF OMAN", field="CONFLICT", cert="R", motif="ship",
         head="US disables ship defying Iran blockade",
         body="Aircraft hit the Pacific Archer\u2019s stern; crew safe. "
              "The 15th ship disabled.",
         src="(AP, Reuters)"),
    dict(n=5, place="KYIV", field="CONFLICT", cert="R", motif="drone",
         head="155 drones rain on Ukraine overnight",
         body="110 downed; strikes hit 27 sites. One killed, 16 hurt "
              "in Zaporizhzhia.",
         src="(Kyiv Post, ERR)"),
    dict(n=6, place="ROME", field="SOCIETY", cert="O", motif="wheat",
         head="UN lists 16 hunger hotspots",
         body="FAO/WFP warn hunger worsens to May 2027; famine risk "
              "in Sudan, S. Sudan.",
         src="(FAO/WFP, Reuters)"),
    dict(n=7, place="KARACHI", field="DISASTER", cert="R", motif="rubble",
         head="Collapse toll rises to 7",
         body="More bodies pulled from a fallen building; 14 people "
              "still missing.",
         src="(Reuters, AP)"),
    dict(n=8, place="KINSHASA", field="HEALTH", cert="R", motif="cross",
         head="Ebola passes 12,000 cases",
         body="Congo\u2019s outbreak hit 12,021 cases, 5,904 deaths.",
         src="(Reuters)"),
    dict(n=9, place="NEW YORK", field="ECONOMY", cert="R", motif="bags",
         head="Black Friday crowds hunt deals",
         body="Shoppers faced 3.8% inflation; online sales forecast at "
              "a record $12.9bn.",
         src="(Reuters, Adobe)"),
    dict(n=10, place="NOTTINGHAM", field="SPORT", cert="R", motif="ball",
         head="Forest stun Chelsea 3\u20132",
         body="First home win over Chelsea since 1997; Chelsea\u2019s third "
              "straight defeat.",
         src="(LiveScore, AP)"),
    dict(n=11, place="FRANKFURT", field="ECONOMY", cert="O", motif="bars",
         head="ECB signals another rate rise",
         body="Minutes: another hike likely unless the inflation outlook "
              "improves.",
         src="(ECB, Reuters)"),
    dict(n=12, place="STOCKHOLM", field="SECURITY", cert="R", motif="shield",
         head="Five nations buy 430 CV90s",
         body="Five nations will jointly buy the armoured vehicles from "
              "BAE Systems.",
         src="(BAE, AJP)"),
    dict(n=13, place="ISLAMABAD", field="DIPLOMACY", cert="R", motif="flags",
         head="Mecca pact ratified by T\u00fcrkiye",
         body="Erdogan approved the pact with Pakistan and Saudi Arabia.",
         src="(Reuters)"),
    dict(n=14, place="BREMEN", field="SPORT", cert="R", motif="clock",
         head="F\u00fcllkrug\u2019s late leveller, 3\u20133",
         body="Late goal rescued Werder; a club-record 6th home game scoring.",
         src="(LiveScore)"),
    dict(n=15, place="MADRID", field="DIPLOMACY", cert="R", motif="ballot",
         head="Spain ends vote campaign",
         body="Campaigning ended for Sunday\u2019s vote, fought over housing "
              "and migration.",
         src="(AP)"),
]

ALSO = [
    (16, "N America", "Iowa beats Nebraska 31\u20137", "CBS", "R"),
    (17, "N America", "Ole Miss routs Mississippi St. 41\u201317", "ABC", "R"),
    (18, "N America", "Toledo edges Ohio 34\u201331", "ESPNU", "R"),
    (19, "N America", "UTSA tops Tulsa 28\u201322", "ESPN", "R"),
    (20, "N America", "Buffalo beats Akron 17\u20139", "CBSSN", "R"),
    (21, "Europe", "Norse Atlantic halts flights, faces bankruptcy", "AJP", "R"),
    (22, "N America", "Anthropic shares trade near $90, up 9%", "Yahoo", "R"),
    (23, "E Asia", "China sets 5-year defence education plan", "AJP", "R"),
    (24, "SE Asia", "Myanmar rejects ICJ genocide measures", "AJP", "R"),
    (25, "Europe", "Russian sabotage in Europe up 16% in a year", "IISS", "R"),
    (26, "Europe", "Zelenskyy warns of new strikes on energy grid", "AP", "R"),
    (27, "Africa", "Morocco plans $222m tourism push in 2027", "AJP", "R"),
    (28, "LatAm", "S\u00e3o Paulo beats Remo 3\u20131 in Brazil", "LiveScore", "R"),
    (29, "Mideast", "Iran claims tanker hit a mine in Hormuz", "Reuters", "C"),
    (30, "LatAm", "US keeps pressure on Cuba, expects collapse", "CNN", "C"),
    (31, "Africa", "S. Africa sees record maize harvest, 17.76m t", "JGN", "R"),
    (32, "Africa", "Ethiopia nears $1bn debt restructuring", "JGN", "R"),
    (33, "N America", "US-made cars 40% of Canada imports", "DesRosiers", "R"),
    (34, "N America", "Canada hits back with 25% duties on US goods", "AJP", "R"),
]

STATS = [
    ("65", "seats, NZ coalition of 130"),
    ("\u20ac45bn", "EU loan left undecided"),
    ("+1.6%", "S&P 500 on Friday"),
    ("+7.2%", "Shenzhen\u2019s Friday jump"),
    ("155", "drones launched at Ukraine"),
    ("16", "hunger hotspots, up from 13"),
]

# (label, count, colour) -- widths proportional to count, min 40px
REGIONS = [
    ("EUROPE 10", 10, (31, 78, 121)),
    ("N AMERICA 10", 10, (139, 26, 26)),
    ("AFRICA 5", 5, (183, 121, 31)),
    ("ASIA 3", 3, (46, 125, 107)),
    ("MIDEAST 3", 3, (106, 74, 139)),
    ("LATAM 2", 2, (194, 58, 110)),
    ("OCE 1", 1, (58, 110, 165)),
]

FIELDS = ("Diplomacy 6 \u00b7 Markets 2 \u00b7 Security 3 \u00b7 Economy 8 \u00b7 Society 1 \u00b7 "
          "Disaster 1 \u00b7 Health 1 \u00b7 Sport 8 \u00b7 Conflict 3 \u00b7 Justice 1")

TIMELINE = [
    ("01:00", "NZ COUNT"),
    ("07:00", "DRONE WAVE"),
    ("12:30", "HUNGER LIST"),
    ("18:00", "US CLOSE"),
    ("18:15", "SHIP DISABLED"),
]

# story number -> (lon, lat) for map pins
PINS = {1: (4.35, 50.85), 2: (174.78, -41.29), 3: (-74.0, 40.7),
        4: (57.0, 24.0), 5: (30.5, 50.45), 6: (12.5, 41.9),
        7: (67.0, 24.86), 8: (15.3, -4.3), 10: (-1.15, 52.95),
        13: (73.06, 33.7), 15: (-3.7, 40.4)}

FIELD_COLOURS = {
    "DIPLOMACY": (31, 78, 121), "MARKETS": (0, 110, 70),
    "CONFLICT": (139, 26, 26), "SOCIETY": (183, 121, 31),
    "DISASTER": (120, 60, 20), "HEALTH": (46, 125, 107),
    "ECONOMY": (90, 60, 140), "SPORT": (30, 90, 160),
    "SECURITY": (70, 70, 70), "JUSTICE": (150, 80, 20),
}

# ------------------------------------------------------------------ helpers

def text_w(draw, s, font):
    return draw.textlength(s, font=font)


def wrap(draw, s, font, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = s.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, s, font, max_w, max_lines):
    """Wrap s to at most max_lines lines of width max_w (hard-truncate)."""
    lines = wrap(draw, s, font, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        # trim the last line so it ends cleanly
        while lines and text_w(draw, lines[-1], font) > max_w:
            lines[-1] = lines[-1][:-1]
    return lines


def draw_center(draw, cx, y, s, font, fill):
    draw.text((cx, y), s, font=font, fill=fill, anchor="ma")


def draw_chip(draw, x, y, kind):
    """Small outlined certainty chip: a letter in a box (R/O/C)."""
    col = {"R": RED, "O": TEAL_DK, "C": (150, 80, 20)}.get(kind, RED)
    draw.rectangle([x, y, x + 10, y + 10], outline=col, width=1)
    draw.text((x + 5, y + 5), kind, font=SANS_B(7), fill=col, anchor="mm")


def draw_num_badge(draw, x, y, num, col, r=9):
    """Coloured circle badge with a white story number (winner style)."""
    draw.ellipse([x, y, x + 2 * r, y + 2 * r], fill=col,
                 outline=WHITE, width=1)
    draw.text((x + r, y + r), str(num), font=SANS_B(9), fill=WHITE,
              anchor="mm")


# ------------------------------------------------------------------ map
# LIGHT world map: cream background, real Natural Earth 110m coastline
# (land_data.py), pale sage land, red numbered pins. The whole world
# must read as a world map at a glance.

def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=PAPER_LT)
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1)

    def proj(lon, lat):
        return (x + (lon + 180.0) / 360.0 * w,
                y + (90.0 - lat) / 150.0 * h)

    for poly in LAND:
        pts = [proj(lo, la) for lo, la in poly]
        d.polygon(pts, fill=SAGE)
    # faint graticule: a few longitude lines so the globe reads as a map
    for lon in (-120, -60, 0, 60, 120):
        gx = x + (lon + 180.0) / 360.0 * w
        d.line([(gx, y), (gx, y + h)], fill=(220, 214, 196), width=1)
    # red numbered pins: nudge the ones that would overlap in Europe /
    # South Asia (real papers offset crowded pins too), then clamp so the
    # pin stays fully inside the map frame
    NUDGE = {1: (6, -6), 10: (-6, 4), 15: (-4, 6), 6: (5, -3),
             4: (-5, 6), 7: (6, -2), 13: (4, -8)}
    for n, (lo, la) in sorted(PINS.items()):
        px, py = proj(lo, la)
        dx, dy = NUDGE.get(n, (0, 0))
        px += dx
        py += dy
        px = max(x + 7, min(x + w - 7, px))
        py = max(y + 7, min(y + h - 7, py))
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED,
                  outline=WHITE, width=1)
        d.text((px, py), str(n), font=SANS_B(7), fill=WHITE, anchor="mm")


# ------------------------------------------------------------------ leads
# Three dense flat-vector scenes, one palette for all: cream, navy,
# brick red, teal, ochre. No text inside the pictures.

def _sky(d, w, h, top, bottom):
    """Vertical gradient sky (top -> bottom) across the whole panel."""
    for yy in range(h):
        t = yy / max(1, h - 1)
        r = int(top[0] + (bottom[0] - top[0]) * t)
        g = int(top[1] + (bottom[1] - top[1]) * t)
        b = int(top[2] + (bottom[2] - top[2]) * t)
        d.line([(0, yy), (w, yy)], fill=(r, g, b))


def _person(d, cx, base_y, suit, skin=(232, 190, 150), hair=(40, 32, 28)):
    """Simple seated figure: head + torso, flat-vector."""
    d.ellipse([cx - 8, base_y - 34, cx + 8, base_y - 18], fill=skin)
    d.pieslice([cx - 8, base_y - 34, cx + 8, base_y - 18], 180, 360, fill=hair)
    d.polygon([(cx - 14, base_y), (cx - 10, base_y - 18),
               (cx + 10, base_y - 18), (cx + 14, base_y)], fill=suit)
    d.polygon([(cx - 3, base_y - 18), (cx + 3, base_y - 18),
               (cx, base_y - 12)], fill=WHITE)


def _lead_asset(img, name):
    """Paste a pre-sized 317x136 AI flat-vector lead illustration."""
    ai = Image.open(os.path.join(HERE, "assets", name)).convert("RGB")
    img.paste(ai, (0, 0))


def lead_eu(img):
    """Lead 1: EU summit -- AI flat-vector illustration (assets/lead1.png)."""
    _lead_asset(img, "lead1.png")


def lead_nz(img):
    """Lead 2: Wellington -- AI flat-vector illustration (assets/lead2.png)."""
    _lead_asset(img, "lead2.png")


def lead_markets(img):
    """Lead 3: New York trading floor -- AI flat-vector illustration (assets/lead3.png)."""
    _lead_asset(img, "lead3.png")

# ------------------------------------------------------------------ smalls
# One large bold flat-vector subject per panel, on a LIGHT cream
# background (winner style), with a coloured number badge top-left.
# No red banner: the full 156x40 is the picture; the headline below
# carries the words. One palette for every panel.

def small_art(motif, field, num, w=156, h=40):
    """Code-drawn 156x40 panel: light background + 1 large bold subject."""
    img = Image.new("RGB", (w, h), PAPER_LT)
    d = ImageDraw.Draw(img, "RGBA")
    NV = NAVY
    RD = RED
    TL = TEAL
    OC = OCHRE
    DK = (60, 60, 66)
    if motif == "ship":
        # LARGE ship + red X (disabled)
        d.polygon([(8, 26), (108, 26), (98, 37), (18, 37)], fill=NV)
        d.rectangle([52, 10, 56, 26], fill=NV)
        d.polygon([(56, 10), (74, 15), (56, 20)], fill=OC)
        d.rectangle([24, 18, 40, 26], fill=NV)
        d.rectangle([66, 18, 84, 26], fill=NV)
        d.line([(4, 38), (112, 38)], fill=SKY_DK, width=2)
        d.line([(118, 8), (148, 36)], fill=RD, width=4)
        d.line([(148, 8), (118, 36)], fill=RD, width=4)
    elif motif == "drone":
        # 3 LARGE drones + red bursts
        for (x, y) in [(28, 20), (78, 16), (126, 21)]:
            d.ellipse([x - 5, y - 3, x + 5, y + 3], fill=DK)
            d.line([(x - 13, y - 3), (x + 13, y - 3)], fill=NV, width=2)
            d.line([(x - 13, y + 3), (x + 13, y + 3)], fill=NV, width=2)
            d.line([(x, y + 3), (x, y + 10)], fill=NV, width=2)
        for (x, y) in [(52, 30), (104, 31)]:
            for (dx, dy) in [(0, -8), (6, -6), (8, 0), (6, 6),
                             (0, 8), (-6, 6), (-8, 0), (-6, -6)]:
                d.line([(x, y), (x + dx, y + dy)], fill=RD, width=2)
            d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=OC)
    elif motif == "wheat":
        # 3 LARGE wheat stalks + warning triangle
        for x in (26, 58, 90):
            d.line([(x, 38), (x, 18)], fill=OC, width=3)
            d.ellipse([x - 6, 10, x + 6, 22], fill=OC)
            d.ellipse([x - 3, 13, x + 3, 19], fill=(240, 210, 130))
        d.polygon([(118, 8), (142, 36), (96, 36)], fill=RD)
        d.text((119, 24), "!", font=SANS_B(13), fill=WHITE, anchor="mm")
    elif motif == "rubble":
        # LARGE cracked building + rubble + down arrow
        d.polygon([(14, 38), (14, 14), (58, 10), (58, 38)], fill=DK)
        d.line([(26, 12), (34, 20), (28, 26), (38, 34)], fill=WHITE, width=2)
        d.polygon([(6, 38), (36, 22), (66, 38)], fill=NV)
        d.polygon([(52, 38), (82, 26), (112, 38)], fill=OC)
        d.line([(128, 10), (128, 28)], fill=RD, width=3)
        d.polygon([(128, 38), (119, 28), (137, 28)], fill=RD)
    elif motif == "cross":
        # LARGE medical cross + virus + heartbeat
        d.rectangle([20, 8, 34, 36], fill=TL)
        d.rectangle([10, 16, 44, 28], fill=TL)
        cx, cy = 112, 22
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=OC)
        for (dx, dy) in [(0, -13), (9, -9), (13, 0), (9, 9),
                         (0, 13), (-9, 9), (-13, 0), (-9, -9)]:
            d.line([(cx, cy), (cx + dx, cy + dy)], fill=OC, width=2)
        d.line([(54, 30), (64, 30), (68, 20), (74, 36), (80, 24), (86, 30),
                (96, 30)], fill=RD, width=2)
    elif motif == "bags":
        # LARGE shopping bag + big %
        d.polygon([(18, 16), (78, 16), (74, 38), (22, 38)], fill=RD)
        d.arc([38, 8, 58, 22], 180, 360, fill=NV, width=3)
        d.polygon([(42, 24), (58, 24), (62, 29), (46, 29)], fill=WHITE)
        d.ellipse([90, 30, 96, 36], fill=OC)
        d.ellipse([100, 31, 106, 37], fill=OC)
        d.text((130, 22), "%", font=SANS_B(24), fill=NV, anchor="mm")
    elif motif == "ball":
        # LARGE soccer ball + goal net
        cx, cy = 38, 22
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], outline=NV, width=3)
        d.polygon([(cx, cy - 6), (cx + 6, cy - 1), (cx + 4, cy + 6),
                   (cx - 4, cy + 6), (cx - 6, cy - 1)], fill=NV)
        d.line([(6, 38), (72, 38)], fill=(110, 168, 96), width=2)
        d.rectangle([98, 8, 150, 38], outline=NV, width=2)
        for gx in range(104, 148, 9):
            d.line([(gx, 8), (gx, 38)], fill=(150, 160, 175), width=1)
        for gy in range(14, 38, 7):
            d.line([(98, gy), (150, gy)], fill=(150, 160, 175), width=1)
        d.arc([52, 10, 100, 34], 300, 60, fill=OC, width=2)
    elif motif == "bars":
        # LARGE bar chart + up arrow
        for k, hh in enumerate([10, 15, 12, 19, 23]):
            x = 8 + k * 26
            col = OC if k == 4 else (TL if k % 2 else NV)
            d.rectangle([x, 38 - hh, x + 18, 38], fill=col)
        d.line([(10, 26), (142, 8)], fill=RD, width=3)
        d.polygon([(142, 8), (128, 8), (136, 17)], fill=RD)
        d.line([(6, 38), (150, 38)], fill=NV, width=1)
    elif motif == "shield":
        # LARGE tank + checkmark
        d.rectangle([14, 24, 102, 34], fill=NV)
        d.rectangle([38, 16, 64, 24], fill=NV)
        d.line([(64, 19), (98, 17)], fill=NV, width=3)
        for wx in (24, 42, 60, 78, 94):
            d.ellipse([wx - 4, 31, wx + 4, 39], fill=OC)
        d.line([(116, 28), (126, 37), (148, 12)], fill=GREEN, width=3)
    elif motif == "flags":
        # LARGE flags + checkmark (pact ratified)
        for k in range(3):
            x = 16 + k * 24
            d.line([(x, 8), (x, 38)], fill=NV, width=3)
            d.polygon([(x, 8), (x + 18, 13), (x, 18)],
                      fill=OC if k % 2 else RD)
        d.line([(102, 28), (114, 37), (140, 12)], fill=GREEN, width=3)
    elif motif == "clock":
        # LATE goal: LARGE ball + LARGE clock
        cx, cy = 36, 22
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], outline=NV, width=3)
        d.polygon([(cx, cy - 6), (cx + 6, cy - 1), (cx + 4, cy + 6),
                   (cx - 4, cy + 6), (cx - 6, cy - 1)], fill=NV)
        d.line([(6, 38), (70, 38)], fill=(110, 168, 96), width=2)
        d.ellipse([94, 6, 132, 38], outline=NV, width=3)
        d.line([(113, 22), (113, 12)], fill=NV, width=2)
        d.line([(113, 22), (121, 27)], fill=NV, width=2)
        d.ellipse([111, 20, 115, 24], fill=RD)
        d.arc([52, 10, 98, 32], 300, 60, fill=OC, width=2)
    elif motif == "ballot":
        # VOTE: LARGE ballot box + checkmark
        d.rectangle([18, 20, 82, 38], fill=NV)
        d.rectangle([18, 20, 82, 26], fill=(90, 100, 130))
        d.rectangle([42, 22, 58, 25], fill=PAPER_LT)
        d.polygon([(46, 22), (54, 22), (56, 10), (48, 10)], fill=OC)
        d.line([(82, 20), (82, 10)], fill=NV, width=2)
        d.polygon([(82, 10), (94, 13), (82, 16)], fill=OC)
        d.line([(102, 28), (114, 37), (140, 12)], fill=GREEN, width=3)
    # number badge, top-left (winner style: coloured circle, white number)
    badge_col = FIELD_COLOURS.get(field, NAVY)
    d2 = ImageDraw.Draw(img)
    d2.ellipse([4, 4, 4 + 18, 4 + 18], fill=badge_col,
               outline=WHITE, width=1)
    d2.text((13, 13), str(num), font=SANS_B(9), fill=WHITE, anchor="mm")
    return img


# ------------------------------------------------------------------ page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX, CW = 12, 1000  # margin, content width

    # --- top banner (20px)
    d.rectangle([0, 0, W, 20], fill=NAVY)
    d.text((MX, 10), "THE WORLD IN ONE DAY", font=SANS_B(10),
           fill=WHITE, anchor="lm")
    right = ("34 STORIES \u00b7 7 REGIONS \u00b7 10 FIELDS \u00b7 EVERY ONE DATED "
             "FRIDAY 27 NOVEMBER 2026")
    d.text((W - MX, 10), right, font=SANS_B(9), fill=WHITE, anchor="rm")

    # --- masthead
    y = 24
    draw_center(d, W // 2, y, "Friday 27 November 2026", SERIF_B(48), NAVY)
    y += 66
    draw_center(d, W // 2, y,
                "EU loan stalls in Brussels  \u00b7  NZ vote ends hung  \u00b7  "
                "Markets roar back",
                SERIF_I(14), RED)

    # --- stats
    y = 112
    d.text((MX, y), "THE DAY IN NUMBERS", font=SANS_B(9), fill=NAVY)
    y += 12
    colw = CW // 6
    for i, (num, label) in enumerate(STATS):
        cx = MX + colw * i + colw // 2
        draw_center(d, cx, y, num, SERIF_B(25), RED if i % 2 == 0 else NAVY)
        lab = fit_lines(d, label, SANS(8), colw - 8, 1)
        draw_center(d, cx, y + 30, lab[0] if lab else "", SANS(8), GREY)
    d.line([(MX, y + 44), (W - MX, y + 44)], fill=LINE, width=1)

    # --- region bar (18px, labels centred vertically)
    y = 172
    total = sum(c for _, c, _ in REGIONS)
    widths = [max(40, round(CW * c / total)) for _, c, _ in REGIONS]
    over = sum(widths) - CW  # take the excess off the two largest segments
    widths[0] -= (over + 1) // 2
    widths[1] -= over // 2
    x = MX
    for (label, count, col), seg in zip(REGIONS, widths):
        d.rectangle([x, y, x + seg, y + 18], fill=col)
        fnt = SANS_B(8)
        if text_w(d, label, fnt) <= seg - 4:
            d.text((x + seg / 2, y + 9), label, font=fnt,
                   fill=WHITE, anchor="mm")
        x += seg
    y += 22
    d.text((MX, y), "FIELDS  ", font=SANS_B(9), fill=NAVY)
    fw = text_w(d, "FIELDS  ", SANS_B(9))
    d.text((MX + fw, y), FIELDS, font=SANS(9), fill=INK)

    # --- timeline strip
    y += 18
    d.rectangle([MX, y, W - MX, y + 18], fill=NAVY)
    d.text((MX + 6, y + 9), "THE DAY IN UTC", font=SANS_B(8),
           fill=(255, 220, 120), anchor="lm")
    tx = MX + 108
    for t, what in TIMELINE:
        d.text((tx, y + 9), t, font=SANS_B(8), fill=(255, 220, 120),
               anchor="lm")
        tw = text_w(d, t, SANS_B(8))
        d.text((tx + tw + 4, y + 9), what, font=SANS(8),
               fill=WHITE, anchor="lm")
        tx += tw + 4 + text_w(d, what, SANS(8)) + 26

    # --- 3 leads (flat-vector scenes, 317x136)
    y = 228
    lead_w, gap = 317, 24
    painters = [lead_eu, lead_nz, lead_markets]
    for i, L in enumerate(LEADS):
        lx = MX + i * (lead_w + gap)
        scene = Image.new("RGB", (lead_w, 136), PAPER_LT)
        painters[i](scene)
        img.paste(scene, (lx, y))
        # tag on image, top-left
        tag = L["tag"]
        tf = SANS_B(9)
        tw = text_w(d, tag, tf) + 12
        d.rectangle([lx, y, lx + tw, y + 16], fill=RED)
        d.text((lx + 6, y + 8), tag, font=tf, fill=WHITE, anchor="lm")
        ly = y + 142
        meta = "%d %s \u00b7 %s" % (L["n"], L["place"], L["field"])
        d.text((lx, ly), meta, font=SANS_B(8), fill=NAVY)
        cw = text_w(d, meta, SANS_B(8))
        draw_chip(d, lx + cw + 5, ly - 1, L["cert"])
        d.text((lx + cw + 19, ly), L["cert_word"], font=SANS_B(8), fill=RED)
        ly += 14
        for ln in fit_lines(d, L["head"], SERIF_B(17), lead_w, 2):
            d.text((lx, ly), ln, font=SERIF_B(17), fill=INK)
            ly += 21
        for ln in fit_lines(d, L["body"], SERIF(10), lead_w, 3):
            d.text((lx, ly), ln, font=SERIF(10), fill=INK)
            ly += 13
        ly += 2
        d.text((lx, ly), "Why it matters:", font=SANS_B(8), fill=RED)
        ww = text_w(d, "Why it matters: ", SANS_B(8))
        why = fit_lines(d, L["why"], SERIF(11), lead_w - ww, 1)
        d.text((lx + ww, ly - 1), why[0] if why else "", font=SERIF(11),
               fill=INK)
        ly += 15
        d.text((lx, ly), L["src"], font=SANS(8), fill=GREY)

    # --- 12 small panels, 6 x 2 (light, one bold subject each)
    y = 492
    sw, sgap = 156, 12
    srh = 108
    for r in range(2):
        for c in range(6):
            s = SMALL[r * 6 + c]
            sx = MX + c * (sw + sgap)
            sy = y + r * (srh + 8)
            img.paste(small_art(s["motif"], s["field"], s["n"]), (sx, sy))
            my = sy + 44
            meta = "%d %s" % (s["n"], s["place"])
            mf = SANS_B(8)
            # shorten place if it would hit the chip
            while (text_w(d, meta, mf) > sw - 16 and len(meta) > 6):
                meta = meta[:-1]
            d.text((sx, my), meta, font=mf, fill=NAVY)
            draw_chip(d, sx + sw - 11, my - 1, s["cert"])
            my += 12
            for ln in fit_lines(d, s["head"], SERIF_B(11), sw, 2):
                d.text((sx, my), ln, font=SERIF_B(11), fill=INK)
                my += 13
            for ln in fit_lines(d, s["body"], SERIF(8), sw, 2):
                d.text((sx, my), ln, font=SERIF(8), fill=GREY)
                my += 10
            d.text((sx, my), s["src"], font=SANS(7), fill=GREY)

    # --- map + ALSO (LIGHT world map, real coastline)
    y = 724
    map_w = 317
    d.text((MX, y), "WHERE IT HAPPENED", font=SANS_B(10), fill=NAVY)
    d.text((MX, y + 13), "pins match story numbers", font=SANS(8), fill=GREY)
    draw_map(d, MX, y + 26, map_w, 148)
    d.text((MX, y + 180),
           "1 Brussels \u00b7 2 Wellington \u00b7 3 New York \u00b7 5 Kyiv "
           "\u00b7 7 Karachi",
           font=SANS(8), fill=GREY)
    ax = MX + map_w + 16
    aw = W - MX - ax
    d.text((ax, y), "ALSO ON FRIDAY 27 NOVEMBER \u2014 19 MORE STORIES",
           font=SANS_B(10), fill=NAVY)
    ay = y + 20
    col_w = (aw - 12) // 2
    for i, (n, reg, txt, src, cert) in enumerate(ALSO):
        col = 0 if i < 10 else 1
        row = i if i < 10 else i - 10
        ix = ax + col * (col_w + 12)
        iy = ay + row * 17
        line = "%d %s: %s (%s) [%s]" % (n, reg, txt, src, cert)
        lines = fit_lines(d, line, SERIF(9), col_w, 1)
        d.text((ix, iy), lines[0] if lines else "", font=SERIF(9), fill=INK)

    # --- DATE CHECK
    y = 922
    d.rectangle([MX, y, W - MX, y + 62], outline=RED, width=2)
    d.text((MX + 8, y + 7), "DATE CHECK", font=SANS_B(10), fill=RED)
    dc1 = ("Every story on this page happened or was first reported on "
           "Friday 27 November 2026 (UTC).")
    d.text((MX + 92, y + 7), dc1, font=SERIF(9), fill=INK)
    dc2 = ("Not today: Huawei verdict (Tue 24 Nov) \u00b7 Dark Eagle fielding "
           "announced (25 Nov) \u00b7 Kiir lifts emergency (Thu 26 Nov) \u00b7 "
           "Gaza strikes kill 10 (Thu 26 Nov) \u00b7 Jazan refinery hit "
           "(Thu 26 Nov).")
    for k, ln in enumerate(fit_lines(d, dc2, SERIF(9), CW - 24, 2)):
        d.text((MX + 8, y + 24 + k * 12), ln, font=SERIF(9), fill=INK)
    dc3 = ("Not yet: Spain votes (Sun 30 Nov) \u00b7 Taiwan local elections "
           "(Sat 29 Nov) \u00b7 EU retry on Ukraine loan (17\u201318 Dec) \u00b7 "
           "NZ parliament meets (by 14 Jan).")
    d.text((MX + 8, y + 46), dc3, font=SERIF(9), fill=INK)

    # --- footer
    y = 989
    d.text((MX, y),
           "Sources: Reuters, AP, WSJ, Kyiv Post, FAO/WFP, ECB, LiveScore, "
           "AJP, Adobe, CBS, ABC, ESPN, Yahoo Finance, DesRosiers, JGN.",
           font=SANS(8), fill=GREY)
    d.text((MX, y + 10),
           "CERTAINTY: R = REPORTED \u00b7 O = OFFICIAL \u00b7 C = CLAIM \u00b7 "
           "Lead illustrations: AI-generated flat-vector art. "
           "Small panels and map drawn in code.",
           font=SANS(8), fill=GREY)
    # navy bar, 12px, text centred vertically
    d.rectangle([0, H - 12, W, H], fill=NAVY)
    d.text((W // 2, H - 6),
           "THE WORLD IN ONE DAY  \u00b7  FRIDAY 27 NOVEMBER 2026  \u00b7  ONE PAGE",
           font=SANS_B(7), fill=WHITE, anchor="mm")

    outdir = os.path.dirname(OUT)
    if outdir:
        os.makedirs(outdir, exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    data = open(OUT, "rb").read()
    print("wrote", OUT, len(data), "bytes",
          "sha256", hashlib.sha256(data).hexdigest())
    print("size", Image.open(OUT).size)


if __name__ == "__main__":
    build()
