"""Render entry.png for make.fun news-image-20261126 (b8, numbers, layout V6).

Thursday 26 November 2026. 1024x1024, one broadsheet: masthead, DATE CHECK
strip, staggered heroes (big Macy's left, Hormuz + tariffs stacked right),
10 cards in 2x5, schematic world map left + ALSO column right, footer.
Every card and ALSO item carries a literal [C], [R] or [CL] tag.
No text is ever drawn on top of scene art: labels live in solid bands.
Run: python3 gen.py  ->  writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")
W, H = 1024, 1024
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def block(d, x, y, lines, font, fill, lh, maxw=None):
    for ln in lines:
        if maxw is not None:
            assert d.textlength(ln, font=font) <= maxw + 0.5, ("OVERFLOW", ln)
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def band(d, box, fill, outline=None):
    d.rounded_rectangle(box, radius=3, fill=fill, outline=outline, width=1)


def vgrad(d, box, top, bot):
    x0, y0, x1, y1 = box
    n = max(1, y1 - y0)
    for i in range(n):
        t = i / n
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def scene_parade(d, box):
    x0, y0, x1, y1 = box
    vgrad(d, box, (58, 110, 165), (176, 208, 235))
    d.ellipse([x0 + 18, y0 + 8, x0 + 62, y0 + 34], fill=(250, 200, 60))
    for cx, cy, r, col in [(150, 52, 34, (198, 44, 44)),
                           (300, 40, 42, (38, 92, 168)),
                           (430, 58, 30, (232, 126, 32))]:
        # Balloon coords are RELATIVE to the art box (x0, y0): absolute
        # coords here used to paint the balloons over the masthead.
        ax, ay = x0 + cx, y0 + cy
        d.ellipse([ax - r, ay - r // 2, ax + r, ay + r // 2], fill=col)
        d.ellipse([ax - r // 2, ay + r // 2 - 6, ax + r // 2,
                   ay + r // 2 + 10], fill=(90, 60, 40))
    for bx in range(x0, x1, 46):
        bh = 34 + ((bx * 7) % 26)
        d.rectangle([bx + 4, y1 - bh, bx + 42, y1], fill=(32, 48, 70))
        for wy in range(y1 - bh + 6, y1 - 6, 12):
            for wx in (bx + 12, bx + 26):
                d.rectangle([wx, wy, wx + 6, wy + 7], fill=(250, 210, 90))
    d.rectangle([x0, y1 - 8, x1, y1], fill=(70, 74, 80))


def scene_tanker(d, box):
    # Every element is computed from the box itself: the old version used
    # fixed offsets from y1 that stuck out above the box (flames into the
    # masthead, black hull bar across the DATE CHECK strip) and painted
    # over the strip text drawn earlier. All y here stay in [y0, y1].
    x0, y0, x1, y1 = box
    vgrad(d, box, (214, 116, 54), (120, 52, 28))
    d.rectangle([x0, y1 - 8, x1, y1], fill=(16, 52, 84))
    d.rectangle([x0 + 24, y1 - 22, x0 + 280, y1 - 8], fill=(24, 24, 28))
    d.rectangle([x0 + 34, y1 - 34, x0 + 84, y1 - 22], fill=(200, 200, 200))
    for cx in range(x0 + 100, x0 + 260, 32):
        d.rectangle([cx, y1 - 32, cx + 24, y1 - 22], fill=(178, 58, 40))
    for fx, fh in [(130, 14), (190, 18), (250, 12)]:
        d.polygon([(x0 + fx - 13, y1 - 32), (x0 + fx, y1 - 32 - fh),
                   (x0 + fx + 13, y1 - 32)], fill=(244, 140, 30))
        d.polygon([(x0 + fx - 6, y1 - 32), (x0 + fx, y1 - 32 - fh + 6),
                   (x0 + fx + 6, y1 - 32)], fill=(250, 214, 80))
    d.ellipse([x0 + 330, y0 + 8, x0 + 352, y0 + 30], fill=(30, 30, 30))
    for dx, dy in [(0, 0), (10, -7), (-10, -7), (7, 8), (-7, 8)]:
        d.line([x0 + 341 + dx, y0 + 19 + dy, x0 + 341 + dx * 2,
                y0 + 19 + dy * 2], fill=(30, 30, 30), width=2)


def scene_chart(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(238, 244, 238))
    for gy in range(y0 + 12, y1 - 8, 16):
        d.line([(x0 + 8, gy), (x1 - 8, gy)], fill=(210, 220, 210), width=1)
    vals = [26, 22, 24, 18, 20, 30, 42, 52]
    # Scale bar heights to the box: the tallest raw value (52) used to
    # stick out above the art box into the gap above this hero.
    sc = (y1 - y0 - 16) / 52.0
    vals = [int(v * sc) for v in vals]
    bw = (x1 - x0 - 32) // len(vals)
    for i, v in enumerate(vals):
        bx = x0 + 16 + i * bw
        col = (34, 139, 70) if i >= 5 else (170, 60, 50)
        d.rectangle([bx, y1 - 10 - v, bx + bw - 6, y1 - 10], fill=col)
    pts = [(x0 + 16 + i * bw + bw // 2, y1 - 16 - v) for i, v in enumerate(vals)]
    d.line(pts, fill=(16, 90, 60), width=3)
    d.polygon([(x1 - 34, y0 + 8), (x1 - 12, y0 + 8), (x1 - 23, y0 + 26)],
              fill=(16, 90, 60))


def mini_scene(d, box, kind):
    x0, y0, x1, y1 = box
    pal = {"gaza": ((70, 60, 55), (120, 100, 85)),
           "kyiv": ((52, 68, 96), (96, 120, 160)),
           "bogor": ((46, 84, 62), (90, 140, 110)),
           "court": ((84, 72, 96), (140, 126, 160)),
           "korea": ((96, 60, 60), (150, 105, 100)),
           "space": ((18, 28, 58), (40, 60, 110)),
           "uk": ((30, 70, 120), (70, 120, 180)),
           "russia": ((110, 40, 40), (170, 90, 80)),
           "bangkok": ((120, 80, 30), (190, 140, 70)),
           "germany": ((50, 80, 90), (95, 135, 145))}
    a, b = pal[kind]
    vgrad(d, box, a, b)
    if kind == "gaza":
        for bx in (6, 44, 82, 120, 150):
            d.rectangle([x0 + bx, y1 - 22 - (bx % 14), x0 + bx + 30, y1 - 4],
                        fill=(40, 34, 30))
        d.ellipse([x0 + 128, y0 + 3, x0 + 152, y0 + 18], fill=(200, 200, 200))
        d.ellipse([x0 + 140, y0 + 8, x0 + 168, y0 + 26], fill=(180, 180, 180))
    elif kind == "kyiv":
        d.rectangle([x0 + 20, y1 - 26, x0 + 150, y1 - 4], fill=(30, 42, 66))
        d.polygon([(x0 + 168, y0 + 6), (x0 + 176, y0 + 16), (x0 + 186, y0 + 6),
                   (x0 + 178, y0 + 16), (x0 + 188, y0 + 22), (x0 + 176, y0 + 24),
                   (x0 + 172, y0 + 32), (x0 + 166, y0 + 24), (x0 + 154, y0 + 26),
                   (x0 + 164, y0 + 18)], fill=(250, 200, 60))
    elif kind == "bogor":
        d.ellipse([x0 + 30, y1 - 30, x0 + 160, y1 + 14], fill=(24, 40, 30))
        d.ellipse([x0 + 58, y1 - 20, x0 + 132, y1 + 6], fill=(150, 190, 220))
    elif kind == "court":
        for cx in range(x0 + 22, x1 - 16, 30):
            d.rectangle([cx, y0 + 12, cx + 10, y1 - 6], fill=(235, 230, 215))
        d.polygon([(x0 + 8, y0 + 12), (x0 + 96, y0 - 2), (x0 + 184, y0 + 12)],
                  fill=(235, 230, 215))
    elif kind == "korea":
        d.rectangle([x0 + 14, y1 - 24, x0 + 120, y1 - 4], fill=(60, 40, 40))
        d.rectangle([x0 + 130, y1 - 30, x0 + 142, y1 - 4], fill=(60, 40, 40))
        d.ellipse([x0 + 152, y0 + 4, x0 + 176, y0 + 28], fill=(250, 210, 90))
        d.ellipse([x0 + 160, y0 + 12, x0 + 168, y0 + 20], fill=(120, 60, 60))
    elif kind == "space":
        for sx, sy in [(20, 8), (60, 16), (110, 6), (150, 18), (180, 10)]:
            d.ellipse([x0 + sx, y0 + sy, x0 + sx + 3, y0 + sy + 3],
                      fill=(255, 255, 255))
        d.polygon([(x0 + 92, y0 + 4), (x0 + 100, y0 + 22), (x0 + 96, y0 + 30),
                   (x0 + 88, y0 + 30), (x0 + 84, y0 + 22)], fill=(220, 220, 220))
        d.polygon([(x0 + 88, y0 + 30), (x0 + 96, y0 + 30), (x0 + 92, y0 + 40)],
                  fill=(250, 150, 60))
    elif kind == "uk":
        d.rectangle([x0, y0, x1, y0 + 10], fill=(200, 40, 50))
        d.rectangle([x0, y1 - 10, x1, y1], fill=(200, 40, 50))
        d.line([(x0 + 10, y1 - 8), (x1 - 10, y0 + 10)], fill=(200, 40, 50),
               width=3)
    elif kind == "russia":
        for bx in (30, 80, 130):
            d.rectangle([x0 + bx, y1 - 26, x0 + bx + 22, y1 - 4],
                        fill=(150, 60, 55))
            d.polygon([(x0 + bx, y1 - 26), (x0 + bx + 11, y1 - 34),
                       (x0 + bx + 22, y1 - 26)], fill=(200, 170, 60))
    elif kind == "bangkok":
        for bx in (20, 70, 120):
            d.ellipse([x0 + bx, y1 - 26, x0 + bx + 40, y1 - 4],
                      fill=(210, 205, 195))
        d.polygon([(x0 + 160, y1 - 26), (x0 + 168, y1 - 40), (x0 + 176, y1 - 26)],
                  fill=(244, 140, 30))
    elif kind == "germany":
        d.rectangle([x0 + 70, y0 + 4, x0 + 122, y1 - 4], fill=(200, 200, 190))
        d.ellipse([x0 + 82, y0 + 8, x0 + 110, y0 + 26], fill=(40, 90, 140))
        d.line([(x0 + 104, y0 + 20), (x0 + 122, y0 + 32)], fill=(40, 90, 140),
               width=3)

# ---------------------------------------------------------------- data
NAVY = (14, 30, 51)
GOLD = (201, 162, 39)
PAPER = (246, 241, 230)
INK = (20, 20, 20)
MUT = (90, 90, 88)
RED = (178, 44, 36)
GREEN = (26, 110, 60)

HEROES = [
    dict(tag="H1", kick="NEW YORK  ·  THANKSGIVING", scene="parade",
         head="Macy's 100th parade postponed by storm",
         deck="First weather postponement in parade history; high winds "
              "ground the giant balloons.",
         stat="GUSTS 60 MPH  ·  WIND WARNING FROM 10:00  [C]",
         why="WHY IT MATTERS: The centenary parade is America's "
             "Thanksgiving centrepiece, and its first weather delay "
             "shows the scale of the storm."),
    dict(tag="H2", kick="STRAIT OF HORMUZ  ·  IRAN", scene="tanker",
         head="IRGC claims 2 tankers hit by mines",
         deck="Tehran says a supertanker carrying 2m barrels was hit.",
         stat="2M BARRELS  ·  CLAIM UNVERIFIED  [CL]",
         why="WHY IT MATTERS: If true, the claim widens the Iran war "
             "to the world's key oil chokepoint."),
    dict(tag="H3", kick="GLOBAL MARKETS", scene="chart",
         head="Markets rebound as tariffs look milder",
         deck="Europe and Asia rise as new levies will not stack.",
         stat="STOXX +1.6%  ·  14 PARTNERS  ·  20% CHINA  [C]",
         why="WHY IT MATTERS: The rebound signals investors judge the "
             "tariff salvo less damaging than feared."),
]

CARDS = [
    dict(n="01", kick="GAZA  ·  MIDDLE EAST", scene="gaza",
         head="Israeli strike kills senior Hamas education official",
         deck="Khaled Abu Nada and his wife die in Deir al-Balah; "
              "9 killed overnight.",
         stat="9 KILLED · 3RD NIGHT  [C]"),
    dict(n="02", kick="KYIV  ·  UKRAINE", scene="kyiv",
         head="Russian ballistic missile hits Kyiv mall; 7 hurt",
         deck="Iskander and Zircon missiles plus 113 drones hit a "
              "mall overnight.",
         stat="7 WOUNDED · 113 DRONES  [C]"),
    dict(n="03", kick="BOGOR  ·  INDONESIA", scene="bogor",
         head="Bogor mine floods; 13 dead, 13 missing",
         deck="Miners trapped 100 m underground after heavy rain.",
         stat="13 DEAD  ·  13 MISSING  [C]"),
    dict(n="04", kick="NETANYAHU  ·  ISRAEL", scene="court",
         head="Judges urge dropping Netanyahu bribery charge",
         deck="Court recommends dropping Case 4000, the only bribery "
              "count.",
         stat="CASE 4000 · BRIBERY  [R]"),
    dict(n="05", kick="NORTH KOREA  ·  ASIA", scene="korea",
         head="Kim tours nuclear plant, urges tactical nukes",
         deck="State media says Kim pressed for wider tactical nuclear "
              "use.",
         stat="NUCLEAR PLANT TOUR  [R]"),
    dict(n="06", kick="SPACE  ·  UNITED STATES", scene="space",
         head="FCC clears SpaceX 1m orbital satellites",
         deck="Starmind would put AI chips in orbit; first US approval "
              "of its kind.",
         stat="1M SATELLITES · APPROVED [R]"),
    dict(n="07", kick="UNITED KINGDOM  ·  EUROPE", scene="uk",
         head="UK net migration falls to 77,000, lowest since 1997",
         deck="ONS figures to June 2026 show the sharpest fall on "
              "record.",
         stat="77,000 · LOWEST SINCE '97  [C]"),
    dict(n="08", kick="RUSSIA  ·  EUROPE", scene="russia",
         head="Russia backs record post-Soviet budget",
         deck="Biggest defence budget since the Soviet era.",
         stat="RECORD DEFENCE BUDGET  [C]"),
    dict(n="09", kick="BANGKOK  ·  THAILAND", scene="bangkok",
         head="Blast at Bangkok oil depot injures 7",
         deck="Explosion triggers an evacuation alert; fire out in "
              "about 30 minutes.",
         stat="7 HURT · OUT IN ~30 MIN  [C]"),
    dict(n="10", kick="GERMANY  ·  EUROPE", scene="germany",
         head="Germany arrests 2 over synagogue plot",
         deck="Raids in Cologne and Heidelberg over a planned "
              "late-March attack.",
         stat="2 ARRESTED · COLOGNE  [C]"),
]

ALSO_A = [
    "Eisenkot seals first Israel coalition deal [C]",
    "Merz warns Russia aims beyond Ukraine [R]",
    "UK on alert over drone threat to air bases [R]",
    "Norse Atlantic halts all flights [C]",
    "Poundland fails; 11,000 jobs at risk [C]",
    "Malaysia sues Google for $146m [C]",
    "Kenya court halts Ebola facility [C]",
    "Zelensky refuses Belarus flight offer [R]",
    'Kushner calls Putin a "significant figure" [R]',
    "Estonia decides to shut its border [C]",
    "Copernicus: longest run above 2\u00b0C [C]",
    "Nvidia halts AI shipments to 4 nations [R]",
    "US Bitcoin funds hit record $4.94bn [C]",
    "UKMTO: blast by tanker west of Dubai [C]",
    "Saudi downs 2 missiles bound for Riyadh [R]",
    "Oil: Brent $93.8, up 0.9% on Thursday [C]",
    "Gold $3,572/oz, down 8% in a month [C]",
    "Nvidia shares fall 3.91% to $149.30 [C]",
    "Philadelphia parade also cancelled [C]",
]
ALSO_B = [
    "Macy's parade moves to Sat 28 Nov [C]",
    "NYC mayor to miss Saturday parade [R]",
    "Balloons deflated; no second inflation [C]",
    "Ukraine drones hit 5 jets at Savasleyka [R]",
    "Pump station burns in Bashkortostan [R]",
    "Kryvyi Rih: 18 wounded in Russian strikes [C]",
    "Kharkiv couple, 37 and 38, killed at home [C]",
    "UN rights chief warns on Gaza risk [C]",
    "OPEC+ to meet 29 Nov on 2027 output [C]",
    "Dollar flat at 103.71 as gold slides [C]",
    "Wall Street shut; S&P futures up 0.5% [C]",
    "STOXX +1.6% as tariff fears ease [C]",
    "Balloons grounded above 23 mph winds [C]",
    "NBC to air 2025 parade on Thursday [C]",
    "Third Hamas official killed since Tue [C]",
    "Brent closed Wed up 3.5% at $94.61 [C]",
    "FCC nod is first for space data centres [R]",
    "Nvidia $2.3tn below October peak [C]",
]

DATE_CHECK = [
    "DATE CHECK \u2014 NOT 26 NOVEMBER:  COP31 failed 22 Nov  \u00b7  "
    "Shenzhou-24 launched 25 Nov  \u00b7  Cairo tanker blast 25 Nov",
    "Cartagena hostages freed 25 Nov  \u00b7  Australia\u2013Solomon pact "
    "25 Nov  \u00b7  UK energy +26% 25 Nov  \u00b7  Huawei "
    "verdict 24 Nov",
]

# (label, lon, lat, nudge dx, dy in px for the number circle)
# H3 (tariffs) has NO pin: tariffs are global, not a Beijing story.
# 6 is WASHINGTON (FCC issued the approval there), nudged so its circle
# does not collide with the H1 New York circle on the schematic map.
PINS = [
    ("H1", -74.0, 40.7, 0, 0), ("H2", 56.5, 26.5, 0, 0),
    ("1", 34.5, 31.5, -14, -10),
    ("2", 30.5, 50.4, 0, 0), ("3", 106.8, -6.6, 0, 0),
    ("4", 35.2, 31.8, 14, 10), ("5", 125.8, 39.0, 0, 0),
    ("6", -77.0, 38.9, -22, 18), ("7", -0.1, 51.5, 0, 0),
    ("8", 37.6, 55.7, 0, 0), ("9", 100.5, 13.7, 0, 0),
    ("10", 7.0, 50.9, 0, 0),
]
LEGEND = ("H1 NEW YORK  ·  H2 HORMUZ  ·  1 GAZA  ·  "
          "2 KYIV  ·  3 BOGOR  ·  4 JERUSALEM  ·  5 PYONGYANG  ·  "
          "6 WASHINGTON  ·  7 LONDON  ·  8 MOSCOW  ·  9 BANGKOK  ·  "
          "10 COLOGNE")

CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 71), (-95, 69), (-80, 73), (-60, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 20), (-97, 16),
     (-105, 20), (-115, 30), (-125, 40), (-130, 55), (-155, 58)],
    [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-50, -30),
     (-58, -38), (-65, -45), (-70, -52), (-73, -40), (-75, -20), (-80, -5)],
    [(-10, 36), (-9, 43), (0, 48), (-5, 50), (5, 53), (8, 57), (18, 56),
     (21, 55), (28, 60), (30, 70), (40, 68), (45, 60), (40, 50), (30, 45),
     (23, 40), (19, 42), (12, 44), (3, 42)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 10), (48, 0), (40, -10), (35, -20), (32, -28),
     (20, -35), (12, -18), (9, -1), (9, 4), (-8, 5)],
    [(40, 68), (60, 70), (80, 73), (110, 76), (140, 72), (170, 66),
     (178, 65), (162, 58), (158, 52), (142, 45), (135, 35), (127, 33),
     (120, 25), (108, 18), (105, 8), (100, 6), (97, 15), (92, 20),
     (88, 22), (80, 15), (75, 8), (72, 20), (66, 25), (58, 26), (52, 28),
     (48, 30), (44, 29), (40, 35)],
    [(113, -22), (122, -14), (132, -12), (142, -11), (150, -22),
     (153, -27), (150, -37), (140, -38), (130, -32), (124, -33),
     (115, -35)],
]

# ---------------------------------------------------------------- layout
def draw_hero(d, box, h, big):
    x0, y0, x1, y1 = box
    band(d, (x0, y0, x1, y1), (255, 255, 255), (200, 192, 170))
    art_h = 150 if big else 58
    art = (x0 + 1, y0 + 1, x1 - 1, y0 + art_h)
    if h["scene"] == "parade":
        scene_parade(d, art)
    elif h["scene"] == "tanker":
        scene_tanker(d, art)
    else:
        scene_chart(d, art)
    by = y0 + art_h + 8
    bx = x0 + 10
    bw = x1 - x0 - 20
    tagf = F(BOLD, 12 if big else 10)
    d.text((bx, by), h["tag"] + "  " + h["kick"], font=tagf, fill=RED)
    by += 17 if big else 15
    hf = F(BOLD, 21 if big else 15)
    hl = wrap(d, h["head"], hf, bw)
    assert len(hl) <= (2 if big else 1), ("HERO HEAD", h["tag"], hl)
    by = block(d, bx, by, hl, hf, INK, 24 if big else 17, bw)
    df = F(SANS, 12 if big else 11)
    dl = wrap(d, h["deck"], df, bw)
    assert len(dl) <= (2 if big else 1), ("HERO DECK", h["tag"], dl)
    by = block(d, bx, by + 2, dl, df, (60, 60, 60), 15 if big else 13, bw)
    sf = F(BOLD, 12 if big else 10)
    assert d.textlength(h["stat"], font=sf) <= bw, ("HERO STAT", h["tag"])
    d.text((bx, by + 3), h["stat"], font=sf, fill=NAVY)
    by += 19 if big else 16
    wf = F(SANS, 12 if big else 10)
    wl = wrap(d, h["why"], wf, bw)
    assert len(wl) <= (2 if big else 2), ("HERO WHY", h["tag"], wl)
    block(d, bx, by + 1, wl, wf, (70, 70, 70), 15 if big else 12, bw)


def draw_card(d, box, c):
    x0, y0, x1, y1 = box
    band(d, (x0, y0, x1, y1), (255, 255, 255), (200, 192, 170))
    art = (x0 + 1, y0 + 1, x1 - 1, y0 + 34)
    mini_scene(d, art, c["scene"])
    d.ellipse([x0 + 6, y0 + 6, x0 + 28, y0 + 28], fill=NAVY,
              outline=(255, 255, 255), width=1)
    nf = F(BOLD, 11)
    tw = d.textlength(c["n"], font=nf)
    d.text((x0 + 17 - tw / 2, y0 + 10), c["n"], font=nf, fill=(255, 255, 255))
    by = y0 + 40
    bx = x0 + 8
    bw = x1 - x0 - 16
    kf = F(BOLD, 9)
    assert d.textlength(c["kick"], font=kf) <= bw, ("CARD KICK", c["n"])
    d.text((bx, by), c["kick"], font=kf, fill=RED)
    by += 13
    hf = F(BOLD, 12)
    hl = wrap(d, c["head"], hf, bw)
    assert len(hl) <= 2, ("CARD HEAD", c["n"], hl)
    by = block(d, bx, by, hl, hf, INK, 14, bw)
    df = F(SANS, 10)
    dl = wrap(d, c["deck"], df, bw)
    assert len(dl) <= 2, ("CARD DECK", c["n"], dl)
    by = block(d, bx, by + 2, dl, df, (60, 60, 60), 12, bw)
    sf = F(BOLD, 10)
    assert d.textlength(c["stat"], font=sf) <= bw, ("CARD STAT", c["n"])
    d.text((bx, by + 3), c["stat"], font=sf, fill=NAVY)


def draw_map(d, box):
    x0, y0, x1, y1 = box
    band(d, (x0, y0, x1, y1), (255, 255, 255), (200, 192, 170))
    hf = F(BOLD, 12)
    d.text((x0 + 10, y0 + 8), "WHERE IT HAPPENED  ·  WORLD MAP (SCHEMATIC)",
           font=hf, fill=NAVY)
    mx0, my0, mx1, my1 = x0 + 8, y0 + 30, x1 - 8, y0 + 198
    d.rectangle([mx0, my0, mx1, my1], fill=(214, 230, 240))
    def proj(lon, lat):
        return (mx0 + (lon + 170) / 360.0 * (mx1 - mx0),
                my0 + (75 - lat) / 130.0 * (my1 - my0))
    for poly in CONTINENTS:
        d.polygon([proj(lo, la) for lo, la in poly], fill=(120, 150, 105),
                  outline=(90, 120, 85))
    for lab, lon, lat, ndx, ndy in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED,
                  outline=(255, 255, 255), width=1)
        cx, cy = px + ndx, py + ndy
        if ndx or ndy:
            d.line([(px, py), (cx, cy)], fill=RED, width=1)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=NAVY,
                  outline=(255, 255, 255), width=1)
        lf = F(BOLD, 9 if len(lab) < 3 else 7)
        tw = d.textlength(lab, font=lf)
        d.text((cx - tw / 2, cy - 6), lab, font=lf, fill=(255, 255, 255))
    lf = F(SANS, 10)
    ll = wrap(d, LEGEND, lf, x1 - x0 - 20)
    assert len(ll) <= 4, ("LEGEND", ll)
    block(d, x0 + 10, y0 + 204, ll, lf, (60, 60, 60), 13,
          x1 - x0 - 20)


def draw_also(d, box):
    x0, y0, x1, y1 = box
    band(d, (x0, y0, x1, y1), (255, 255, 255), (200, 192, 170))
    hf = F(BOLD, 12)
    d.text((x0 + 10, y0 + 8), "ALSO ON 26 NOVEMBER  \u2014  37 MORE STORIES",
           font=hf, fill=NAVY)
    af = F(SANS, 10)
    colw = (x1 - x0 - 28) // 2
    y = y0 + 30
    for col, items in ((x0 + 10, ALSO_A), (x0 + 16 + colw, ALSO_B)):
        yy = y
        for it in items:
            assert d.textlength("\u2022 " + it, font=af) <= colw, ("ALSO", it)
            d.text((col, yy), "\u2022 " + it, font=af, fill=INK)
            yy += 12
        assert yy <= y1 - 4, ("ALSO HEIGHT", yy, y1)


def verify_no_art_intrusion(img):
    """Pixel-level guard for the two intrusion defects:
    - title bbox (masthead): no balloon red/blue/orange pixel may appear;
    - DATE CHECK strip (y 76-112): no near-black (tanker hull) and no
      flame-orange pixel may appear. Legit strip/masthead colours
      (navy, white, gold text, brown strip text, cream bg) never match
      these ranges, so any hit means scene art escaped its box."""
    px = img.load()
    # 1. title bbox: "THE WORLD IN ONE DAY" at (14, 12), serif 34
    #    (measured width 492 px); scan a generous box around it.
    for y in range(8, 54):
        for x in range(10, 520):
            r, g, b = px[x, y]
            assert not (r > 160 and g < 90 and b < 90), \
                ("BALLOON-RED IN TITLE", x, y, (r, g, b))
            assert not (r < 80 and 60 < g < 130 and b > 130), \
                ("BALLOON-BLUE IN TITLE", x, y, (r, g, b))
            assert not (r > 200 and 90 < g < 170 and b < 80), \
                ("BALLOON-ORANGE IN TITLE", x, y, (r, g, b))
    # 2. DATE CHECK strip rows 76-112.
    for y in range(76, 112):
        for x in range(0, W):
            r, g, b = px[x, y]
            assert not (r < 60 and g < 60 and b < 60), \
                ("DARK ART IN DATECHECK STRIP", x, y, (r, g, b))
            assert not (r > 200 and 90 < g < 230 and b < 110), \
                ("FLAME IN DATECHECK STRIP", x, y, (r, g, b))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # masthead
    d.rectangle([0, 0, W, 72], fill=NAVY)
    d.rectangle([0, 72, W, 76], fill=GOLD)
    tf = F(SERIF, 34)
    d.text((14, 12), "THE WORLD IN ONE DAY", font=tf, fill=(255, 255, 255))
    df = F(BOLD, 15)
    dt = "THURSDAY 26 NOVEMBER 2026"
    d.text((W - 14 - d.textlength(dt, font=df), 16), dt, font=df,
           fill=(240, 210, 90))
    sf = F(SANS, 11)
    sub = "50 stories  \u00b7  15+ regions  \u00b7  [C] confirmed  [R] reported  [CL] claim"
    d.text((W - 14 - d.textlength(sub, font=sf), 40), sub, font=sf,
           fill=(200, 205, 215))
    # date check strip, two lines
    d.rectangle([0, 76, W, 112], fill=(250, 240, 200))
    cf = F(BOLD, 12)
    for i, ln in enumerate(DATE_CHECK):
        # Right edge must stay <= 996 (28 px margin from the 1024 edge).
        assert d.textlength(ln, font=cf) <= W - 42, ("DATECHECK", ln)
        d.text((14, 79 + i * 16), ln, font=cf, fill=(120, 70, 10))
    # heroes, staggered: big left, two stacked right
    draw_hero(d, (12, 116, 600, 420), HEROES[0], big=True)
    draw_hero(d, (612, 116, 1012, 263), HEROES[1], big=False)
    draw_hero(d, (612, 273, 1012, 420), HEROES[2], big=False)
    # cards 2 rows x 5
    for i, c in enumerate(CARDS):
        r, col = divmod(i, 5)
        cx = 12 + col * 201
        cy = 428 + r * 133
        draw_card(d, (cx, cy, cx + 196, cy + 127), c)
    # bottom: map left, ALSO right
    draw_map(d, (12, 696, 500, 972))
    draw_also(d, (512, 696, 1012, 972))
    # footer
    ff = F(SANS, 11)
    f1 = ("Sources: Reuters  \u00b7  AP  \u00b7  BBC  \u00b7  CNN  \u00b7  NPR  "
          "\u00b7  Xinhua  \u00b7  UKMTO  \u00b7  ONS  \u00b7  KCNA  \u00b7  "
          "All events 26 Nov 2026 unless dated.")
    assert d.textlength(f1, font=ff) <= W - 28, ("FOOTER1", f1)
    d.text((14, 980), f1, font=ff, fill=MUT)
    f2 = ("THE WORLD IN ONE DAY  \u00b7  THURSDAY 26 NOVEMBER 2026  \u00b7  "
          "50 STORIES  \u00b7  make.fun news-image-20261126")
    assert d.textlength(f2, font=ff) <= W - 28, ("FOOTER2", f2)
    d.text((14, 998), f2, font=ff, fill=MUT)
    verify_no_art_intrusion(img)
    img.save(OUT, optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
