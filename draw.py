#!/usr/bin/env python3
"""Draw the Saturday 28 November 2026 news front page (1024x1024).

Written fresh in-session for news-image-20261128. Renders entry.png next
to this script using PIL and the fonts vendored in fonts/.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
M = 28                      # side margin
CW = W - 2 * M              # content width

PAPER = (247, 242, 230)
INK = (18, 18, 18)
RED = (163, 22, 33)
NAVY = (14, 26, 46)
PANEL = (239, 232, 211)
GREY = (90, 86, 76)
RULE = (60, 55, 45)

REGION_COLORS = {
    "EUROPE": (38, 84, 160),
    "MIDDLE EAST": (176, 92, 24),
    "ASIA": (118, 66, 158),
    "AMERICAS": (178, 34, 34),
    "AFRICA": (46, 125, 62),
    "OCEANIA": (14, 130, 130),
    "WORLD": (40, 44, 60),
}


def font(name, size):
    path = os.path.join(HERE, "fonts", name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


SERIF_BLACK = lambda s: font("NotoSerifDisplay-Black.ttf", s)
SERIF_BOLD = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF_IT = lambda s: font("NotoSerifDisplay-BoldItalic.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, text, fnt, x, y, max_w, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.18)
    lines = wrap(text, fnt, max_w)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def fit_text(text, fnt_fn, size, max_w):
    """Shrink size until text fits max_w; return the font."""
    while size > 8:
        f = fnt_fn(size)
        if f.getlength(text) <= max_w:
            return f
        size -= 1
    return fnt_fn(size)


def rule(d, x0, x1, y, fill=RULE, width=1):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- data
LEADS = [
    {
        "n": 1, "region": "EUROPE", "tag": "UKRAINE WAR", "art": "drones",
        "headline": "1,246 drones downed in one night as both sides trade blows",
        "deck": ("Russia claims 1,246 drones downed, 400+ at Moscow; "
                 "Ukraine hits 3 oil plants, offers a truce."),
        "source": "CONFIRMED \u00b7 REUTERS, RFE/RL",
    },
    {
        "n": 2, "region": "ASIA", "tag": "TAIWAN", "art": "taiwan",
        "headline": "Taiwan votes under the shadow of 33 Chinese warplanes",
        "deck": ("Local elections in 22 cities, plus a nuclear vote, "
                 "as Beijing sends 33 jets and 8 warships."),
        "source": "CONFIRMED \u00b7 REUTERS, AP",
    },
    {
        "n": 3, "region": "AFRICA", "tag": "KENYA", "art": "court",
        "headline": "Cult leader guilty over 123 fasting deaths",
        "deck": ("A Mombasa court convicts Paul Mackenzie over 123 "
                 "followers he told to fast to death in Shakahola."),
        "source": "CONFIRMED \u00b7 REUTERS, AP",
    },
]

MIDS = [
    {"n": 4, "region": "AMERICAS", "tag": "MARKETS", "icon": "bag",
     "headline": "Black Friday online sales hit $13.1bn, up 11%",
     "deck": "Adobe says US shoppers spent a record sum, beating forecasts.",
     "source": "CONFIRMED \u00b7 REUTERS, ADOBE"},
    {"n": 5, "region": "EUROPE", "tag": "GERMANY", "icon": "chart",
     "headline": "Germany passes record \u20ac556bn budget for 2027",
     "deck": "Bundestag votes 317\u2013260; \u20ac210.4bn of new borrowing.",
     "source": "CONFIRMED \u00b7 REUTERS"},
    {"n": 6, "region": "MIDDLE EAST", "tag": "SAUDI ARABIA", "icon": "shield",
     "headline": "Saudi defences down Houthi missile",
     "deck": "Third weapon type fired at Riyadh in 72 hours.",
     "source": "REPORTED \u00b7 REUTERS"},
    {"n": 7, "region": "ASIA", "tag": "AFGHANISTAN", "icon": "mountain",
     "headline": "Blast at explosives depot kills 7 pupils in Kunar",
     "deck": "Up to 99 hurt beside a school in Asadabad; negligence blamed.",
     "source": "CONFIRMED \u00b7 AP, REUTERS"},
    {"n": 8, "region": "EUROPE", "tag": "UKRAINE WAR", "icon": "drones",
     "headline": "Russian drones kill 2, wound 20 in Ukraine",
     "deck": "Kyiv, Dnipropetrovsk, Zaporizhzhia hit; a woman killed in Kyiv.",
     "source": "CONFIRMED \u00b7 REUTERS, RFE/RL"},
    {"n": 9, "region": "OCEANIA", "tag": "AUSTRALIA", "icon": "ballot",
     "headline": "Victoria turns blue in a landslide",
     "deck": "Conservatives sweep the state vote, ending 12 Labor years.",
     "source": "REPORTED \u00b7 REUTERS"},
    {"n": 10, "region": "MIDDLE EAST", "tag": "ISRAEL", "icon": "podium",
     "headline": "Netanyahu offers to step aside for a unity deal",
     "deck": "He would let Eisenkot lead first, as rivals near a coalition.",
     "source": "CONFIRMED \u00b7 REUTERS"},
    {"n": 11, "region": "WORLD", "tag": "SPACE", "icon": "mercury",
     "headline": "BepiColombo enters Mercury orbit",
     "deck": "ESA-JAXA probe ends 8-year cruise despite a glitch.",
     "source": "CONFIRMED \u00b7 ESA, JAXA"},
    {"n": 12, "region": "EUROPE", "tag": "SPORT", "icon": "football",
     "headline": "Brentford rout Man Utd 4\u20130 at Old Trafford",
     "deck": "Wilson scores twice; Pochettino still winless.",
     "source": "CONFIRMED \u00b7 AP, REUTERS"},
    {"n": 13, "region": "AMERICAS", "tag": "PERU", "icon": "waves",
     "headline": "El Ni\u00f1o floods swamp Peru and Ecuador",
     "deck": "8 die as a rescue helicopter goes down in the floods.",
     "source": "CONFIRMED \u00b7 AP, REUTERS"},
]

BRIEFS = [
    (14, "Gaza: MSF says 2 of its staff killed at a clinic"),
    (15, "Spain: final rallies before Sunday's snap vote"),
    (16, "US: Trump-backed World Liberty token falls ~50%"),
    (17, "Iran: vows to break the blockade of its ports"),
    (18, "US: Pentagon denies cyberattack on Air Force cloud"),
    (19, "Space: Progress MS-36 docks at ISS with robot"),
    (20, "Space: oldest quasar found, 13.1bn years old"),
    (21, "Ukraine: Zelensky hits out at Trump's Putin ties"),
    (22, "Mexico: UN's Albanese arrives after Costa Rica ban"),
    (23, "Poland: Belarus border buffer extended 90 days"),
    (24, "Seoul: police raid justice ministry in records leak"),
    (25, "Albania: student protests turn violent"),
    (26, "Bahrain: summons Lebanon envoy over remarks"),
    (27, "UK: to shield bombers, learning from Ukraine"),
    (28, "S. Sudan: voter sign-up ends; polls 11 Feb 2027"),
    (29, "Sudan: 383,000 displaced in Kordofan fighting"),
    (30, "Antarctica: ancient 'supermountains' found under ice"),
    (31, "Space: Earth-like 'Planet X2' may hide past Neptune"),
    (32, "Football: Leeds 3-0 Coventry; Ipswich 2-2 Villa"),
    (33, "Germany: Paderborn hit Schalke 8-1; Bayern held 0-0"),
    (34, "Space: NASA sends Ohalo III crop kit to the ISS"),
    (35, "India: ISRO seeks firms for astronaut training base"),
    (36, "Britain: Kate climbs mountains in cancer documentary"),
    (37, "Russia: AI model finishes Gogol's unfinished novel"),
    (38, "China: shoppers spurn pricey puffer jackets"),
    (39, "Australia: online safety bill becomes law"),
    (40, "Iran: denies role in Kuwait attack that killed 2"),
]

TIMELINE = [
    ("00:20", "Gold back above $3,650 after Friday's jump"),
    ("01:25", "Russia says 1,246 drones downed overnight"),
    ("11:29", "BepiColombo enters Mercury orbit"),
    ("15:00", "Brentford rout Man Utd 4\u20130 at Old Trafford"),
    ("19:02", "Russian drones kill a woman in Kyiv"),
    ("22:51", "NASA releases an album of star-birth sounds"),
]

NUMBERS = [
    ("1,246", "drones Russia says it downed"),
    ("162", "drones fired; 141 were downed"),
    ("$13.1bn", "Black Friday online sales +11%"),
    ("$3,652", "gold at Friday's close, +2.4%"),
    ("\u20ac556bn", "Germany's record 2027 budget"),
    ("123", "Shakahola cult deaths"),
]

DATE_CHECK_LEFT = ("Left out on purpose, first reported before Saturday: the EU's "
    "stalled \u20ac45bn Ukraine loan (27 Nov) \u00b7 155 drones over Ukraine "
    "(27 Nov) \u00b7 the US disabling the tanker Pacific Archer (27 Nov) \u00b7 "
    "Trump's 'fake' GDP claim (26 Nov) \u00b7 the Kuwait attack that killed "
    "two Italians (26 Nov) \u00b7 Argentina's printing ban (26 Nov) \u00b7 the "
    "Webb 'little red dot' (25 Nov) \u00b7 Forest 3\u20132 Chelsea (27 Nov) \u00b7 "
    "the corvette Merkury sinking at Benghazi (22 Nov) \u00b7 the Nizhyn "
    "strike, toll now 7 (27 Nov).")
DATE_CHECK_RIGHT = ("Not yet: Spain votes (Sunday) \u00b7 Taiwan's results "
    "(Sunday) \u00b7 South Sudan's provisional voter register (Sunday).")

FOOTER = ("Every story here happened or was first reported on Saturday "
    "28 November 2026.  Sources: AP, Reuters, AFP, RFE/RL, BBC, Adobe "
    "Analytics, Finnhub.  Original drawings.")
HOW_SURE = ("HOW SURE:  CONFIRMED = 2+ outlets \u00b7 OFFICIAL = on the "
    "record \u00b7 REPORTED = one outlet \u00b7 CLAIM = one side's account "
    "\u00b7 FORECAST = forecast")


# ------------------------------------------------------- illustrations
def art_drones(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=NAVY)
    # stars
    for sx, sy, r in [(18, 16, 2), (60, 30, 1), (110, 12, 2), (170, 26, 1),
                      (230, 14, 2), (280, 34, 1), (40, 55, 1), (200, 48, 1),
                      (255, 60, 2), (90, 70, 1), (150, 58, 1), (290, 78, 1)]:
        d.ellipse([x0 + sx - r, y0 + sy - r, x0 + sx + r, y0 + sy + r],
                  fill=(220, 220, 200))
    # city skyline
    base = y0 + h
    for bx, bw, bh in [(0, 34, 34), (38, 26, 52), (68, 30, 40), (102, 24, 58),
                       (130, 36, 30), (170, 28, 48), (202, 30, 36),
                       (236, 26, 54), (266, 34, 30)]:
        d.rectangle([x0 + bx, base - bh, x0 + bx + bw, base], fill=(8, 12, 24))
        for wy in range(base - bh + 6, base - 4, 10):
            for wx in range(bx + 5, bx + bw - 4, 9):
                d.rectangle([x0 + wx, wy, x0 + wx + 3, wy + 4], fill=(240, 200, 90))
    # drone trails
    for tx, ty, dx, dy in [(30, 20, 90, 44), (140, 14, 210, 40),
                           (220, 30, 270, 52), (90, 34, 150, 58)]:
        d.line([(x0 + tx, y0 + ty), (x0 + dx, y0 + dy)], fill=(240, 120, 90), width=2)
        d.ellipse([x0 + dx - 3, y0 + dy - 3, x0 + dx + 3, y0 + dy + 3],
                  fill=(240, 120, 90))
    # explosion burst
    cx, cy = x0 + w - 52, y0 + 42
    for ang in range(0, 360, 30):
        import math
        r1, r2 = 6, 16
        a = math.radians(ang)
        d.line([(cx + r1 * math.cos(a), cy + r1 * math.sin(a)),
                (cx + r2 * math.cos(a), cy + r2 * math.sin(a))],
               fill=(255, 190, 60), width=3)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 190, 60))
    tag(d, x0 + 8, y0 + h - 26, "1,246 DOWNED", (255, 190, 60))


def art_taiwan(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 230, 240))
    # sea
    d.rectangle([x0, y0 + 64, x0 + w, y0 + h], fill=(158, 196, 222))
    # island of Taiwan (rough), right of centre
    isl = [(150, 12), (166, 24), (170, 50), (160, 82), (148, 98),
           (134, 80), (130, 48), (138, 24)]
    d.polygon([(x0 + px, y0 + py) for px, py in isl], fill=(72, 140, 88))
    d.polygon([(x0 + px, y0 + py) for px, py in isl], outline=(30, 80, 50))
    # ballot box, bottom left
    d.rectangle([x0 + 16, y0 + 72, x0 + 66, y0 + 104], fill=(250, 246, 236),
                outline=INK, width=2)
    d.rectangle([x0 + 32, y0 + 62, x0 + 50, y0 + 72], fill=(250, 246, 236),
                outline=INK, width=2)
    d.line([(x0 + 24, y0 + 88), (x0 + 34, y0 + 98), (x0 + 58, y0 + 78)],
           fill=RED, width=4)
    # warplanes, top right
    for px, py, s in [(215, 18, 1.0), (245, 38, 0.8), (185, 32, 0.7)]:
        d.polygon([(x0 + px, y0 + py - 6 * s), (x0 + px + 16 * s, y0 + py),
                   (x0 + px, y0 + py + 6 * s), (x0 + px - 6 * s, y0 + py)],
                  fill=(70, 70, 80))
    tag(d, x0 + 8, y0 + 8, "33 JETS \u00b7 8 SHIPS", RED)


def art_court(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(232, 214, 176))
    # courthouse
    d.polygon([(x0 + 60, y0 + 22), (x0 + 250, y0 + 22), (x0 + 155, y0 + 48)],
              fill=(120, 60, 40))
    d.rectangle([x0 + 52, y0 + 48, x0 + 258, y0 + 54], fill=(90, 44, 30))
    for cx in (70, 115, 160, 205):
        d.rectangle([x0 + cx, y0 + 54, x0 + cx + 14, y0 + 94], fill=(250, 244, 228))
    d.rectangle([x0 + 52, y0 + 94, x0 + 258, y0 + 100], fill=(90, 44, 30))
    d.rectangle([x0 + 40, y0 + 100, x0 + 270, y0 + 106], fill=(70, 34, 24))
    # gavel
    d.rectangle([x0 + 210, y0 + 76, x0 + 258, y0 + 86], fill=(60, 40, 26))
    d.line([(x0 + 252, y0 + 81), (x0 + 278, y0 + 60)], fill=(60, 40, 26), width=5)
    # scales of justice, small, at the left
    d.line([(x0 + 26, y0 + 74), (x0 + 26, y0 + 100)], fill=INK, width=2)
    d.line([(x0 + 12, y0 + 78), (x0 + 40, y0 + 78)], fill=INK, width=2)
    d.ellipse([x0 + 6, y0 + 78, x0 + 18, y0 + 90], outline=INK, width=2)
    d.ellipse([x0 + 34, y0 + 78, x0 + 46, y0 + 90], outline=INK, width=2)
    tag(d, x0 + 8, y0 + 8, "123 DEATHS", (120, 60, 40))


def tag(d, x, y, text, color):
    f = SANS_B(11)
    tw = f.getlength(text)
    d.rectangle([x, y, x + tw + 12, y + 19], fill=color)
    d.text((x + 6, y + 3), text, font=f, fill=(255, 255, 255))


def icon_panel(d, kind, x0, y0, w, h):
    bg = {"bag": (24, 44, 80), "chart": (238, 232, 210), "shield": (214, 228, 238),
          "mountain": (226, 216, 196), "drones": NAVY, "ballot": (238, 232, 210),
          "podium": (232, 214, 176), "mercury": NAVY, "football": (30, 90, 50),
          "waves": (158, 196, 222)}[kind]
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=bg)
    cx, cy = x0 + w // 2, y0 + h // 2
    if kind == "bag":
        d.rectangle([cx - 13, cy - 8, cx + 13, cy + 14], fill=(250, 246, 236),
                    outline=RED, width=2)
        d.arc([cx - 8, cy - 18, cx + 8, cy - 2], 180, 360, fill=RED, width=3)
        d.text((cx - 4, cy - 3), "%", font=SANS_B(13), fill=RED)
    elif kind == "chart":
        for i, bh in enumerate((8, 14, 20, 26)):
            d.rectangle([x0 + 10 + i * 11, y0 + h - 8 - bh, x0 + 18 + i * 11, y0 + h - 8],
                        fill=(38, 84, 160))
        d.text((x0 + w - 24, y0 + 2), "\u20ac", font=SANS_B(13), fill=INK)
    elif kind == "shield":
        d.polygon([(cx, cy - 13), (cx + 12, cy - 8), (cx + 12, cy + 4),
                   (cx, cy + 14), (cx - 12, cy + 4), (cx - 12, cy - 8)],
                  fill=(38, 84, 160))
        d.line([(cx - 5, cy), (cx - 1, cy + 5), (cx + 6, cy - 5)], fill=(255, 255, 255), width=2)
    elif kind == "mountain":
        d.polygon([(x0 + 4, y0 + h - 4), (cx - 8, cy - 12), (cx + 4, y0 + h - 4)],
                  fill=(90, 90, 90))
        d.polygon([(cx - 2, y0 + h - 4), (cx + 14, cy - 16), (x0 + w - 4, y0 + h - 4)],
                  fill=(60, 60, 60))
        d.polygon([(cx - 8, cy - 12), (cx - 3, cy - 6), (cx - 12, cy - 6)],
                  fill=(255, 255, 255))
        d.ellipse([x0 + w - 14, y0 + 4, x0 + w - 4, y0 + 14], fill=(255, 190, 60))
    elif kind == "drones":
        for dx, dy in [(cx - 14, cy - 6), (cx + 10, cy + 2), (cx - 2, cy - 12)]:
            d.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=(240, 120, 90))
            d.line([(dx, dy), (dx + 8, dy + 6)], fill=(240, 120, 90), width=1)
        d.rectangle([x0 + 4, y0 + h - 8, x0 + w - 4, y0 + h - 4], fill=(8, 12, 24))
    elif kind == "ballot":
        d.rectangle([cx - 13, cy - 6, cx + 13, cy + 14], fill=(250, 246, 236),
                    outline=INK, width=2)
        d.rectangle([cx - 6, cy - 12, cx + 6, cy - 6], fill=(250, 246, 236),
                    outline=INK, width=2)
        d.line([(cx - 8, cy + 4), (cx - 2, cy + 10), (cx + 10, cy - 4)],
               fill=RED, width=3)
    elif kind == "podium":
        d.rectangle([cx - 14, cy - 2, cx + 14, cy + 14], fill=(90, 44, 30))
        d.rectangle([cx - 18, cy - 8, cx + 18, cy - 2], fill=(120, 60, 40))
        d.ellipse([cx - 5, cy - 20, cx + 5, cy - 10], fill=(220, 190, 150))
        d.rectangle([cx - 7, cy - 10, cx + 7, cy - 8], fill=(30, 30, 30))
    elif kind == "mercury":
        d.ellipse([cx - 20, cy - 8, cx + 20, cy + 8], outline=(200, 200, 190), width=1)
        d.ellipse([cx + 8, cy - 8, cx + 20, cy + 4], fill=(200, 160, 120))
        d.ellipse([cx - 14, cy - 2, cx - 8, cy + 4], fill=(240, 240, 230))
    elif kind == "football":
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(255, 255, 255))
        d.polygon([(cx, cy - 5), (cx + 5, cy - 1), (cx + 3, cy + 5),
                   (cx - 3, cy + 5), (cx - 5, cy - 1)], fill=INK)
        d.text((x0 + w - 34, y0 + h - 15), "0\u20134", font=SANS_B(11), fill=(255, 255, 255))
    elif kind == "waves":
        for wy in (cy - 8, cy, cy + 8):
            d.arc([x0 + 6, wy - 5, x0 + w - 6, wy + 9], 0, 180,
                  fill=(20, 70, 120), width=3)
        d.ellipse([x0 + w - 18, y0 + 3, x0 + w - 8, y0 + 13], fill=(255, 190, 60))


ART = {"drones": art_drones, "taiwan": art_taiwan, "court": art_court}


# ------------------------------------------------------------- world map
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-145, 60), (-165, 60)],
    # South America
    [(-80, 10), (-60, 10), (-50, 0), (-35, -8), (-40, -20), (-50, -30),
     (-58, -38), (-70, -52), (-73, -40), (-80, -20), (-80, -5)],
    # Europe
    [(-10, 36), (-9, 43), (0, 44), (3, 43), (8, 44), (12, 45), (18, 40),
     (23, 36), (28, 41), (30, 46), (24, 58), (18, 56), (8, 57), (5, 58),
     (-5, 50), (-10, 54)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -15), (35, -25), (28, -33), (20, -35),
     (12, -18), (9, -1), (-8, 4)],
    # Asia
    [(30, 46), (40, 47), (50, 46), (60, 45), (70, 50), (80, 55), (90, 60),
     (110, 65), (130, 70), (160, 66), (178, 65), (170, 60), (160, 55),
     (142, 50), (140, 40), (130, 35), (127, 35), (122, 30), (115, 22),
     (108, 18), (105, 10), (100, 8), (98, 15), (92, 21), (88, 22), (80, 13),
     (77, 8), (72, 20), (66, 25), (60, 25), (57, 27), (52, 28), (48, 30),
     (43, 30), (36, 36)],
    # Australia
    [(113, -22), (114, -30), (118, -35), (130, -32), (140, -38), (150, -37),
     (153, -27), (146, -19), (142, -11), (136, -12), (132, -11), (126, -14),
     (122, -17), (118, -20)],
]

PINS = [
    (30.5, 50.4, 1), (121.5, 25.0, 2), (39.7, -4.05, 3), (-74.0, 40.7, 4),
    (13.4, 52.5, 5), (46.7, 24.7, 6), (71.0, 34.8, 7), (145.0, -37.8, 9),
    (35.2, 31.8, 10), (-2.2, 53.5, 12), (-77.0, -12.0, 13), (31.6, 4.85, 28),
]


def project(lon, lat, x0, y0, w, h):
    x = x0 + (lon + 180.0) / 360.0 * w
    y = y0 + (75.0 - lat) / 130.0 * h
    return x, y


# ---------------------------------------------------------------- layout
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = 10

    # top strip
    d.text((M, y), "THE WORLD ON ONE PAGE", font=SANS_B(13), fill=RED)
    audit = "40 STORIES \u00b7 7 REGIONS \u00b7 16 FIELDS \u00b7 EVERY ONE FROM THIS SATURDAY"
    af = SANS_B(11)
    d.text((W - M - af.getlength(audit), y + 1), audit, font=af, fill=INK)
    y += 20
    rule(d, M, W - M, y, width=2)
    y += 6

    # masthead
    mf = fit_text("Saturday 28 November 2026", SERIF_BLACK, 60, CW)
    tw = mf.getlength("Saturday 28 November 2026")
    d.text((M + (CW - tw) / 2, y), "Saturday 28 November 2026", font=mf, fill=INK)
    y += int(mf.size * 1.08)
    sub = ("1,246 drones downed in one night \u00b7 Taiwan votes under "
           "Chinese jets \u00b7 Cult leader guilty of 123 deaths")
    sf = fit_text(sub, SERIF_IT, 17, CW)
    tw = sf.getlength(sub)
    d.text((M + (CW - tw) / 2, y), sub, font=sf, fill=RED)
    y += 24
    rule(d, M, W - M, y, width=2)
    y += 8

    # UTC timeline: label sits at the left end of the line row
    tl_y = y + 12
    d.text((M, tl_y - 6), "THE DAY", font=SANS_B(11), fill=RED)
    d.text((M, tl_y + 6), "IN UTC", font=SANS_B(11), fill=RED)
    tx0 = M + 118
    rule(d, tx0, W - M, tl_y, fill=(150, 142, 122))
    col_w = (W - M - tx0) / 6.0
    for i, (t, ev) in enumerate(TIMELINE):
        cx = tx0 + col_w * (i + 0.5)
        d.ellipse([cx - 3, tl_y - 3, cx + 3, tl_y + 3], fill=RED)
        tf = SANS_B(11)
        d.text((cx - tf.getlength(t) / 2, tl_y - 14), t, font=tf, fill=INK)
        ef = SANS(10)
        ey = tl_y + 8
        for ln in wrap(ev, ef, col_w - 10):
            d.text((cx - col_w / 2 + 5, ey), ln, font=ef, fill=INK)
            ey += 12
    y = tl_y + 32
    rule(d, M, W - M, y, fill=(150, 142, 122))
    y += 6

    # numbers strip
    d.rectangle([M, y, W - M, y + 40], fill=PANEL, outline=RULE)
    rule(d, M, W - M, y, fill=RED, width=2)
    ncell = CW / 6.0
    for i, (num, lab) in enumerate(NUMBERS):
        cx = M + ncell * (i + 0.5)
        nf = SERIF_BLACK(22)
        d.text((cx - nf.getlength(num) / 2, y + 3), num, font=nf, fill=INK)
        lf = SANS(9)
        ly = y + 25
        for ln in wrap(lab, lf, ncell - 12):
            d.text((cx - lf.getlength(ln) / 2, ly), ln, font=lf, fill=GREY)
            ly += 11
        if i:
            d.line([(M + ncell * i, y + 5), (M + ncell * i, y + 35)],
                   fill=(190, 180, 158))
    y += 40 + 6

    # leads
    lead_gap = 16
    lead_w = (CW - 2 * lead_gap) // 3
    lead_top = y
    lead_end = y
    for i, st in enumerate(LEADS):
        x0 = M + i * (lead_w + lead_gap)
        ART[st["art"]](d, x0, y, lead_w, 106)
        ly = y + 106 + 6
        # number badge + region tag
        d.rectangle([x0, ly, x0 + 17, ly + 15], fill=RED)
        nf = SANS_B(11)
        d.text((x0 + 5, ly + 1), str(st["n"]), font=nf, fill=(255, 255, 255))
        rf = SANS_B(11)
        col = REGION_COLORS[st["region"]]
        d.text((x0 + 22, ly + 1), st["region"] + " \u00b7 " + st["tag"],
               font=rf, fill=col)
        ly += 19
        hf = SERIF_BOLD(19)
        ly = draw_wrapped(d, st["headline"], hf, x0, ly, lead_w, leading=21)
        ly += 2
        df = SANS(11.5)
        ly = draw_wrapped(d, st["deck"], df, x0, ly, lead_w, leading=13.5)
        ly += 2
        d.text((x0, ly), st["source"], font=SANS_B(9), fill=GREY)
        lead_end = max(lead_end, ly + 11)
    y = lead_end + 6

    # mids, 2 rows of 5
    mid_gap = 12
    mid_w = (CW - 4 * mid_gap) // 5
    for row in range(2):
        for col in range(5):
            st = MIDS[row * 5 + col]
            x0 = M + col * (mid_w + mid_gap)
            icon_panel(d, st["icon"], x0, y, mid_w, 26)
            my = y + 26 + 4
            d.rectangle([x0, my, x0 + 14, my + 12], fill=RED)
            d.text((x0 + 4, my), str(st["n"]), font=SANS_B(9),
                   fill=(255, 255, 255))
            d.text((x0 + 18, my), st["region"],
                   font=SANS_B(9), fill=REGION_COLORS[st["region"]])
            my += 15
            hf = SERIF_BOLD(13)
            my = draw_wrapped(d, st["headline"], hf, x0, my, mid_w, leading=15)
            my += 1
            df = SANS(10)
            my = draw_wrapped(d, st["deck"], df, x0, my, mid_w, leading=12)
            my += 1
            d.text((x0, my), st["source"], font=SANS_B(8), fill=GREY)
        y += 114
    y += 2

    # world map
    d.text((M, y), "WHERE IT HAPPENED", font=SANS_B(12), fill=RED)
    y += 16
    map_h = 66
    d.rectangle([M, y, W - M, y + map_h], fill=PANEL, outline=RULE)
    for poly in CONTINENTS:
        pts = [project(lon, lat, M + 4, y + 3, CW - 8, map_h - 6) for lon, lat in poly]
        d.polygon(pts, fill=(203, 192, 164), outline=(110, 100, 80))
    for lon, lat, n in PINS:
        px, py = project(lon, lat, M + 4, y + 3, CW - 8, map_h - 6)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        nf = SANS_B(8)
        ns = str(n)
        d.text((px - nf.getlength(ns) / 2, py - 5), ns, font=nf,
               fill=(255, 255, 255))
    y += map_h + 4
    leg = ("Europe 13 \u00b7 Middle East 6 \u00b7 Asia 5 \u00b7 Americas 5 \u00b7 "
           "Africa 3 \u00b7 Oceania 2 \u00b7 World 6")
    lf = SANS(10)
    d.text((M + (CW - lf.getlength(leg)) / 2, y), leg, font=lf, fill=GREY)
    y += 15

    # briefs
    d.text((M, y), "ALSO ON SATURDAY", font=SANS_B(12), fill=RED)
    y += 16
    bcol_w = (CW - 2 * 14) // 3
    bf = SANS(10.5)
    bnf = SANS_B(10.5)
    for i, (n, text) in enumerate(BRIEFS):
        col = i // 9
        row = i % 9
        x0 = M + col * (bcol_w + 14)
        by = y + row * 10.5
        d.text((x0, by), str(n), font=bnf, fill=RED)
        d.text((x0 + 20, by), text, font=bf, fill=INK)
    y += 9 * 10.5 + 4

    # date check
    rule(d, M, W - M, y, fill=RED, width=2)
    y += 5
    d.text((M, y), "DATE CHECK", font=SANS_B(11), fill=RED)
    y += 14
    cf = SANS(10)
    y = draw_wrapped(d, DATE_CHECK_LEFT, cf, M, y, CW, fill=(60, 55, 45),
                     leading=12.5)
    y = draw_wrapped(d, DATE_CHECK_RIGHT, cf, M, y, CW, fill=(60, 55, 45),
                     leading=12.5)
    y += 4

    # footer
    rule(d, M, W - M, y)
    y += 5
    ff = SANS(10)
    y = draw_wrapped(d, FOOTER, ff, M, y, CW, fill=GREY, leading=12.5)
    hf2 = SANS(9)
    tw = hf2.getlength(HOW_SURE)
    d.text((M + (CW - tw) / 2, y + 1), HOW_SURE, font=hf2, fill=GREY)
    y += 12
    return img, y


if __name__ == "__main__":
    import hashlib
    img, end_y = build()
    out = os.path.join(HERE, "entry.png")
    img.save(out)
    print("saved", out, img.size, "end_y", end_y)
    data = open(out, "rb").read()
    print("bytes", len(data), "md5", hashlib.md5(data).hexdigest())
