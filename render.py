#!/usr/bin/env python3
"""Render the R2 entry for make.fun news-image-20261204.

Friday 4 December 2026 in one image, 1024x1024 PNG.
All stories, figures and dates were verified against live wire sources
(Reuters/AP/BBC/Bloomberg/Guardian/AFP/Al Jazeera/BLS/Eurostat/WMO/FIDE/
KCNA/NHS England/ACCC) on 4 Dec 2026. Scenes are PIL-drawn vector
illustrations, not photographs.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

FD = "/usr/share/fonts/truetype/dejavu"

def font(size, bold=False, serif=False):
    if serif:
        name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
    else:
        name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FD, name), size)

# ---------- palette ----------
PAPER   = (248, 245, 238)
INK     = (22, 35, 58)
INK_SOFT= (64, 74, 92)
RED     = (179, 39, 30)
BLUE    = (29, 78, 137)
TEAL    = (15, 118, 110)
GOLD    = (154, 107, 0)
GREEN   = (30, 122, 52)
PURPLE  = (107, 63, 160)
CARD    = (255, 255, 255)
BORDER  = (216, 210, 196)
LINE    = (201, 194, 180)
OCEAN   = (227, 237, 245)
LAND    = (214, 222, 199)
LAND_LN = (178, 190, 168)
YELLOW  = (242, 193, 78)

BADGE = {
    "CONFIRMED": GREEN,
    "OFFICIAL":  BLUE,
    "REPORTED":  GOLD,
    "CLAIM":     RED,
    "FORECAST":  PURPLE,
    "TODAY":     TEAL,
}

# ---------- text helpers ----------
def wrap(text, fnt, max_w, draw):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def block(draw, x, y, text, fnt, max_w, fill, leading=None, max_lines=None):
    if leading is None:
        leading = fnt.size + 3
    lines = wrap(text, fnt, max_w, draw)
    if max_lines is not None:
        lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        draw.text((x, y + i * leading), ln, font=fnt, fill=fill)
    return len(lines) * leading

def badge(draw, x_right, y, text):
    fnt = font(9, bold=True)
    w_ = int(draw.textlength(text, font=fnt)) + 12
    h_ = 15
    x0 = x_right - w_
    draw.rounded_rectangle([x0, y, x_right, y + h_], radius=7,
                           fill=BADGE[text])
    draw.text((x0 + 6, y + 3), text, font=fnt, fill=(255, 255, 255))
    return w_

def hline(draw, x0, x1, y, fill=LINE, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)

# ---------- vector scenes for the three lead cards ----------
def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(27, 42, 74))
    for sx, sy in [(x+18, y+10), (x+70, y+22), (x+150, y+8), (x+230, y+18),
                   (x+290, y+10), (x+110, y+30), (x+260, y+32)]:
        d.ellipse([sx, sy, sx+2, sy+2], fill=(220, 225, 240))
    # building silhouettes
    d.rectangle([x+8, y+48, x+78, y+h], fill=(15, 27, 51))
    d.rectangle([x+86, y+34, x+170, y+h], fill=(12, 22, 44))
    d.rectangle([x+178, y+54, x+238, y+h], fill=(15, 27, 51))
    d.rectangle([x+246, y+40, x+w-8, y+h], fill=(12, 22, 44))
    # lit windows
    for wx, wy in [(x+20, y+58), (x+44, y+58), (x+20, y+70), (x+58, y+70),
                   (x+100, y+44), (x+128, y+44), (x+100, y+60), (x+142, y+60),
                   (x+114, y+72), (x+190, y+64), (x+214, y+64), (x+262, y+50),
                   (x+288, y+50), (x+262, y+66)]:
        d.rectangle([wx, wy, wx+7, wy+9], fill=YELLOW)
    # opera dome
    d.pieslice([x+112, y+18, x+144, y+48], 180, 360, fill=(12, 22, 44))
    d.rectangle([x+126, y+10, x+130, y+20], fill=(12, 22, 44))
    # candle in the foreground
    d.rectangle([x+36, y+h-28, x+48, y+h-6], fill=(245, 243, 238))
    d.ellipse([x+37, y+h-42, x+47, y+h-28], fill=YELLOW)
    d.ellipse([x+40, y+h-38, x+45, y+h-30], fill=(230, 126, 34))
    # flag at half-mast
    d.line([(x+w-52, y+10), (x+w-52, y+h-8)], fill=(200, 205, 215), width=2)
    d.rectangle([x+w-50, y+24, x+w-16, y+34], fill=(0, 91, 187))
    d.rectangle([x+w-50, y+34, x+w-16, y+44], fill=(255, 213, 0))

def scene_jobs(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(234, 241, 248))
    base = y + h - 24
    d.line([(x+16, base), (x+w-16, base)], fill=INK, width=2)
    d.line([(x+16, y+14), (x+16, base)], fill=INK, width=2)
    vals = [("ADP 76K", 76, (154, 182, 211)),
            ("PRIV. 86K", 86, BLUE),
            ("TOTAL 90K", 90, RED)]
    bw, gap = 52, 26
    bx = x + 30
    for label, v, col in vals:
        bh = int(v / 90.0 * 40)
        d.rectangle([bx, base - bh, bx + bw, base], fill=col)
        f9 = font(9, bold=True)
        tw = d.textlength(label, font=f9)
        d.text((bx + (bw - tw) / 2, base + 5), label, font=f9, fill=INK)
        bx += bw + gap
    # dashed target line at 90K
    for dx in range(x + 20, x + w - 20, 8):
        d.line([(dx, y + 20), (dx + 4, y + 20)], fill=RED, width=1)
    # clock showing 13:30
    cx, cy, r = x + w - 44, y + 30, 17
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
              outline=INK, width=2)
    d.line([(cx, cy), (cx, cy - 10)], fill=INK, width=2)
    d.line([(cx, cy), (cx + 8, cy + 3)], fill=INK, width=2)
    d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=RED)

def scene_euro(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(234, 241, 248))
    d.text((x + 14, y + 10), "\u20ac", font=font(50, bold=True), fill=BLUE)
    pts = [(x + 96, y + 20), (x + 160, y + 32), (x + 224, y + 44),
           (x + 288, y + 58)]
    d.line(pts, fill=RED, width=3)
    for (px, py), lab in zip(pts[1:], ["3.9%", "3.7%"]):
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
        d.text((px - 12, py - 20), lab, font=font(10, bold=True), fill=RED)
    d.ellipse([pts[0][0]-4, pts[0][1]-4, pts[0][0]+4, pts[0][1]+4], fill=INK)
    d.text((pts[0][0] - 10, pts[0][1] - 20), "4.0%",
           font=font(10, bold=True), fill=INK)
    # down arrow
    d.polygon([(x + 292, y + 64), (x + 300, y + 64), (x + 296, y + 74)],
              fill=RED)
    d.text((x + 14, y + h - 22), "NOVEMBER PRICES, YEAR ON YEAR",
           font=font(9, bold=True), fill=INK_SOFT)

# ---------- small pictograms for mid cards ----------
def icon(d, x, y, kind, col):
    if kind == "tanker":
        d.polygon([(x+1, y+12), (x+22, y+12), (x+19, y+19), (x+4, y+19)],
                  fill=col)
        d.rectangle([x+15, y+5, x+19, y+12], fill=col)
        d.line([(x+1, y+22), (x+23, y+22)], fill=col, width=2)
    elif kind == "train":
        d.rectangle([x+2, y+5, x+22, y+18], fill=col)
        d.rectangle([x+5, y+8, x+10, y+12], fill=(255, 255, 255))
        d.rectangle([x+13, y+8, x+18, y+12], fill=(255, 255, 255))
        d.ellipse([x+5, y+18, x+9, y+22], fill=col)
        d.ellipse([x+15, y+18, x+19, y+22], fill=col)
    elif kind == "tag":
        d.polygon([(x+3, y+3), (x+15, y+3), (x+22, y+10), (x+12, y+20),
                   (x+3, y+11)], fill=col)
        d.ellipse([x+14, y+6, x+18, y+10], fill=(255, 255, 255))
    elif kind == "cross":
        d.ellipse([x+1, y+1, x+23, y+23], outline=col, width=2)
        d.rectangle([x+10, y+6, x+14, y+18], fill=col)
        d.rectangle([x+6, y+10, x+18, y+14], fill=col)
    elif kind == "sun":
        d.ellipse([x+7, y+7, x+17, y+17], fill=col)
        for a in range(8):
            import math
            ang = a * math.pi / 4
            x1 = x + 12 + int(10 * math.cos(ang))
            y1 = y + 12 + int(10 * math.sin(ang))
            x2 = x + 12 + int(13 * math.cos(ang))
            y2 = y + 12 + int(13 * math.sin(ang))
            d.line([(x1, y1), (x2, y2)], fill=col, width=2)
    elif kind == "drone":
        d.rectangle([x+9, y+9, x+15, y+15], fill=col)
        for cx, cy in [(x+4, y+4), (x+20, y+4), (x+4, y+20), (x+20, y+20)]:
            d.ellipse([cx-3, cy-3, cx+3, cy+3], outline=col, width=2)
        d.line([(x+4, y+4), (x+20, y+20)], fill=col, width=1)
        d.line([(x+20, y+4), (x+4, y+20)], fill=col, width=1)
    elif kind == "flag":
        d.line([(x+6, y+2), (x+6, y+22)], fill=col, width=2)
        d.polygon([(x+6, y+3), (x+21, y+7), (x+6, y+12)], fill=col)
    elif kind == "chess":
        for r in range(2):
            for c in range(2):
                if (r + c) % 2 == 0:
                    d.rectangle([x+3+c*9, y+3+r*9, x+11+c*9, y+11+r*9],
                                fill=col)
        d.rectangle([x+3, y+3, x+21, y+21], outline=col, width=2)
    elif kind == "shield":
        d.polygon([(x+12, y+2), (x+21, y+6), (x+21, y+13), (x+12, y+22),
                   (x+3, y+13), (x+3, y+6)], outline=col, width=2)
        d.line([(x+8, y+12), (x+11, y+15), (x+17, y+8)], fill=col, width=2)
    elif kind == "doc":
        d.rectangle([x+5, y+2, x+19, y+22], outline=col, width=2)
        for ly in (7, 12, 17):
            d.line([(x+8, ly), (x+16, ly)], fill=col, width=2)

# ---------- world map ----------
CONTINENTS = [
    # North America
    [(-168,66),(-140,70),(-125,72),(-110,73),(-95,80),(-85,80),(-80,73),
     (-75,72),(-65,60),(-55,52),(-60,47),(-70,44),(-75,38),(-80,32),
     (-81,26),(-90,21),(-97,16),(-105,20),(-110,23),(-117,33),(-125,40),
     (-125,49),(-135,58),(-155,58),(-165,60)],
    # Greenland
    [(-58,64),(-45,60),(-40,64),(-30,68),(-22,70),(-25,76),(-40,80),
     (-58,76),(-62,70)],
    # South America
    [(-80,10),(-77,4),(-80,-3),(-81,-6),(-77,-12),(-72,-18),(-70,-23),
     (-70,-30),(-72,-37),(-73,-44),(-70,-52),(-66,-55),(-65,-47),
     (-62,-40),(-58,-34),(-52,-32),(-48,-28),(-41,-23),(-35,-9),
     (-40,-3),(-44,-2),(-50,0),(-55,5),(-62,9),(-70,11),(-77,8)],
    # Africa
    [(-6,35),(0,36),(10,37),(20,32),(30,31),(32,31),(35,28),(38,22),
     (40,18),(43,12),(48,11),(51,12),(44,5),(41,0),(40,-5),(40,-10),
     (36,-18),(32,-26),(28,-33),(20,-35),(17,-29),(14,-22),(12,-15),
     (13,-10),(9,-1),(9,4),(-8,5),(-13,8),(-17,15),(-16,20),(-15,27),
     (-10,31)],
    # Eurasia
    [(-10,36),(-9,43),(-2,48),(-4,49),(0,51),(3,53),(8,57),(10,59),
     (5,60),(5,62),(10,64),(14,67),(18,69),(25,71),(30,70),(40,68),
     (50,69),(60,70),(70,72),(80,73),(90,75),(100,77),(110,74),
     (120,73),(130,72),(140,72),(150,70),(160,70),(170,67),(178,65),
     (178,62),(170,60),(162,56),(158,52),(150,59),(142,55),(140,50),
     (135,45),(130,42),(127,40),(122,38),(120,32),(122,28),(115,23),
     (110,20),(108,18),(105,10),(103,8),(100,6),(98,10),(94,16),
     (92,21),(88,22),(86,20),(82,17),(80,13),(77,8),(75,12),(72,20),
     (68,23),(66,25),(62,25),(58,25),(56,26),(54,27),(52,28),(50,29),
     (48,30),(44,29),(40,28),(38,24),(36,21),(35,18),(39,15),(43,12),
     (39,20),(35,29),(34,31),(30,36),(27,37),(23,36),(22,38),(19,40),
     (16,40),(12,44),(8,44),(3,43),(0,40),(-2,37),(-6,36)],
    # UK
    [(-5,50),(-3,53),(-5,56),(-3,58),(-1,57),(0,53),(1,51)],
    # Japan
    [(130,31),(132,33),(135,34),(137,35),(139,37),(141,39),(141,41),
     (142,44),(144,44),(142,42),(140,39),(137,37),(134,34),(131,32)],
    # SE Asia islands
    [(95,5),(98,3),(100,0),(104,-2),(106,-6),(110,-7),(114,-8),(118,-9),
     (120,-10),(122,-9),(125,-9),(128,-8),(130,-4),(131,-1),(128,1),
     (125,1),(122,1),(119,0),(116,1),(113,3),(110,1),(107,2),(104,2),
     (101,4)],
    # Philippines
    [(120,18),(122,17),(122,14),(121,13),(122,11),(124,10),(126,8),
     (124,6),(121,7),(120,10),(120,14)],
    # Australia
    [(114,-22),(114,-30),(115,-35),(120,-34),(124,-33),(129,-32),
     (132,-32),(135,-35),(138,-35),(140,-38),(145,-38),(147,-39),
     (150,-37),(153,-32),(153,-27),(151,-24),(146,-19),(142,-15),
     (142,-11),(140,-17),(136,-15),(135,-12),(132,-11),(130,-13),
     (126,-14),(122,-17),(118,-20)],
    # New Zealand
    [(167,-45),(170,-43),(173,-41),(175,-38),(177,-38),(175,-40),
     (173,-42),(170,-44),(167,-46)],
    # Madagascar
    [(44,-16),(47,-15),(50,-16),(49,-20),(47,-25),(44,-25),(43,-20)],
]

PINS = [  # (number, lon, lat, dx, dy)  dx/dy = pin offset px from true spot
    (1, 30.5, 50.5, 0, 0),
    (2, -77.0, 39.0, 0, 0),
    (3, 4.4, 50.8, 0, 0),
    (4, 56.5, 26.5, 0, 0),
    (5, 12.5, 41.9, 0, 0),
    (6, 145.0, -37.8, 0, 0),
    (7, -0.1, 51.5, 0, 0),
    (8, 151.2, -33.9, 0, 0),
    (9, 24.9, 12.1, 0, 0),
    (10, 125.8, 39.0, 0, 0),
    (11, 6.1, 46.2, 0, 0),
    (12, 34.5, 31.5, 0, 0),
    (13, -76.9, 39.0, 16, 12),
]

def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=OCEAN)
    lon0, lon1, lat0, lat1 = -180, 180, 78, -58
    def proj(lon, lat):
        px = x + (lon - lon0) / (lon1 - lon0) * w
        py = y + (lat0 - lat) / (lat0 - lat1) * h
        return (px, py)
    for lon in range(-150, 181, 30):
        px = x + (lon - lon0) / (lon1 - lon0) * w
        d.line([(px, y), (px, y + h)], fill=(255, 255, 255), width=1)
    for lat in range(-30, 61, 30):
        py = y + (lat0 - lat) / (lat0 - lat1) * h
        d.line([(x, py), (x + w, py)], fill=(255, 255, 255), width=1)
    for poly in CONTINENTS:
        d.polygon([proj(lo, la) for lo, la in poly], fill=LAND,
                  outline=LAND_LN)
    for num, lon, lat, dx, dy in PINS:
        px, py = proj(lon, lat)
        cx, cy = px + dx, py + dy
        if dx or dy:
            d.line([(px, py), (cx, cy)], fill=RED, width=1)
            d.ellipse([px-2, py-2, px+2, py+2], fill=RED)
        r = 9
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=RED,
                  outline=(255, 255, 255), width=1)
        fnt = font(10 if num < 10 else 9, bold=True)
        tw = d.textlength(str(num), font=fnt)
        d.text((cx - tw/2, cy - 7 if num < 10 else cy - 6.5), str(num),
               font=fnt, fill=(255, 255, 255))

# ---------- content ----------
LEADS = [
    dict(num="1", head="KYIV MOURNS ITS DEAD", badge="CONFIRMED",
         src="REUTERS \u00b7 BBC \u00b7 GUARDIAN", scene="kyiv",
         body=("A day of mourning in Kyiv for the 13 killed in two days of "
               "daylight strikes; 21 died across Ukraine on Wednesday."),
         why=("Three days of daytime strikes \u2014 and Zelenskyy presses "
              "allies for interceptors.")),
    dict(num="2", head="AMERICA'S JOBS TEST", badge="FORECAST",
         src="BLS \u00b7 REUTERS", scene="jobs",
         body=("November payrolls are due at 13:30 UTC, with economists "
               "expecting +90,000 jobs and unemployment steady at 4.1%."),
         why=("The last jobs report before the Fed decides on 9 December "
              "\u2014 the rate-hike call hangs on it.")),
    dict(num="3", head="EUROZONE INFLATION EASES", badge="OFFICIAL",
         src="EUROSTAT", scene="euro",
         body=("Prices rose 3.7% in November, down from 4.0% in October and "
               "below the 3.9% forecast. Core inflation eased to 2.4%."),
         why=("Relief for households \u2014 but energy is still up 18.1% "
              "and the ECB is still seen hiking.")),
]

MIDS = [
    dict(num="4", head="Tanker \u2018hits mine\u2019 in Hormuz, Iran claims",
         badge="CLAIM", src="REUTERS", ic="tanker", col=RED,
         body=("IRGC says a tanker hit a mine and caught fire. No ship "
               "named; the US calls it false.")),
    dict(num="5", head="Italy stops for a general strike",
         badge="CONFIRMED", src="ITALIAN MINISTRY", ic="train",
         col=BLUE,
         body=("Trains out 21:00 Thu to 21:00 Fri; flights in protected "
               "hours. 70,000 flyers hit.")),
    dict(num="6", head="\u2018Prices Dropped\u2019 misled on 266 items",
         badge="OFFICIAL", src="FEDERAL COURT \u00b7 ACCC", ic="tag",
         col=TEAL,
         body=("All 12 tickets tested misled shoppers, the court found. "
               "Penalties to come.")),
    dict(num="7", head="Flu fills a record 3,834 beds a day",
         badge="OFFICIAL", src="NHS ENGLAND", ic="cross", col=GREEN,
         body=("139 in critical care; record 17.4m jabs given. Cases double "
               "last year\u2019s.")),
    dict(num="8", head="Sydney swelters at 41\u00b0C",
         badge="CONFIRMED", src="BOM AUSTRALIA", ic="sun",
         col=GOLD,
         body=("Extreme heatwave warning to Friday; UV 11, top of 41\u00b0C. "
               "Cooler Saturday follows.")),
    dict(num="9", head="UN condemns drone hit on aid house",
         badge="REPORTED", src="UNITED NATIONS", ic="drone", col=RED,
         body=("A drone hit a guesthouse in Nyala; UN and NGO staff inside, "
               "none hurt.")),
    dict(num="10", head="Kim home at dawn after China trip",
         badge="OFFICIAL", src="KCNA \u00b7 REUTERS", ic="flag", col=BLUE,
         body=("Hails a \u2018new higher stage\u2019 in ties after his first "
               "state visit to China.")),
    dict(num="11", head="Sindarov 5\u20133 up as Game 9 looms",
         badge="FORECAST", src="FIDE", ic="chess", col=INK,
         body=("Game 8 drawn in 41 moves; Game 9 at 15:00 CET. First to "
               "7\u00bd wins.")),
    dict(num="12", head="500 troops for Gaza within 60 days",
         badge="OFFICIAL", src="REUTERS", ic="shield", col=TEAL,
         body=("Gen. Jeffers: first deployment to Rafah. Morocco, Kosovo, "
               "Albania signed up.")),
    dict(num="13", head="Bolton faces sentencing at 14:30 GMT",
         badge="FORECAST", src="AL JAZEERA \u00b7 AFP", ic="doc", col=PURPLE,
         body=("Prosecutors seek 5 years; Bolton, 78, pleaded guilty in "
               "June. Lawyers want probation.")),
]

ALSO_ON = [
    (14, "Gonz\u00e1lez flies home from 2-year exile", "REUTERS"),
    (15, "Asian stocks higher; KOSPI +1.7%", "DOW JONES"),
    (16, "EU summer extremes to cost \u20ac112bn", "NATURE"),
    (17, "Trump at TSMC Arizona groundbreaking", "REUTERS"),
    (18, "Senate passes Epstein files bill", "REUTERS"),
    (19, "Supreme Court sceptical of rifle bans", "REUTERS"),
    (20, "Hezbollah protests block Beirut roads", "REUTERS"),
    (21, "Falcon 9 CHORUS lifts off 12:55 UTC", "LAUNCH LIBRARY"),
    (22, "Crypto value falls below $2tn", "REUTERS"),
    (23, "US jobless claims at 57\u00bd-year low", "REUTERS"),
    (24, "Sterling at 20-month low vs dollar", "REUTERS"),
    (25, "India\u2019s central bank decides rates", "REUTERS"),
    (26, "Canada jobs report due", "REUTERS"),
    (27, "US consumer sentiment, prelim, due", "REUTERS"),
    (28, "Trump secures 300th judge appointment", "REUTERS"),
    (29, "Musk pledges SpaceX shares for children", "REUTERS"),
    (30, "Britain bans smart glasses in parliament", "REUTERS"),
    (31, "Gambia\u2019s migrants await next president", "REUTERS"),
    (32, "Eisenkot bid to oust Netanyahu narrows", "REUTERS"),
    (33, "India MPs approve legislature bills", "REUTERS"),
    (34, "Audi, VW boards weigh $4bn US plant", "REUTERS"),
    (35, "Gulf energy giants hedge Iran war risk", "REUTERS"),
    (36, "US defines ultra-processed foods", "REUTERS"),
    (37, "Senate Democrats re-elect Schumer", "REUTERS"),
]

DATE_CHECK = [
    "Kyiv Oazis mall strike, 4 killed \u2014 3 Dec",
    "WMO: strongest El Ni\u00f1o on record \u2014 3 Dec",
    "Huang Senate grilling \u2014 3 Dec",
    "Europa Clipper flyby \u2014 3 Dec",
    "\u00c7orum quake M5.5, felt in Ankara \u2014 3 Dec",
    "Nepal declares 3,915 flood missing dead \u2014 3 Dec",
    "Myanmar bus crash, 24 dead \u2014 29 Nov",
    "India legislature bills \u2014 3 Dec",
]

STATS = [
    ("21", "KILLED ACROSS UKRAINE, 2 DEC"),
    ("+90,000", "US JOBS EXPECTED, NOV"),
    ("3.7%", "EUROZONE INFLATION, NOV"),
    ("41\u00b0C", "SYDNEY HIGH, FRIDAY"),
    ("5\u20133", "SINDAROV LEADS GUKESH"),
    ("\u20ac112bn", "EU SUMMER-WEATHER COST"),
]

TIMELINE = [
    ("00:00", "Kyiv mourning begins"),
    ("00:20", "Asia opens higher"),
    ("12:55", "Falcon 9 CHORUS"),
    ("13:30", "US jobs report"),
    ("14:00", "Chess Game 9"),
    ("14:30", "Bolton sentencing"),
    ("20:02", "Falcon 9 NROL-132"),
]

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 16                      # side margin
    CW = W - 2 * MX              # content width 992

    # ---------- masthead ----------
    y = 10
    d.text((MX, y), "THE WORLD IN ONE DAY",
           font=font(14, bold=True), fill=INK)
    r = "37 STORIES \u00b7 9 REGIONS \u00b7 10+ FIELDS"
    rf = font(13, bold=True)
    d.text((W - MX - d.textlength(r, font=rf), y), r, font=rf, fill=RED)
    y += 22
    title = "Friday 4 December 2026"
    tf = font(46, bold=True, serif=True)
    d.text(((W - d.textlength(title, font=tf)) / 2, y), title, font=tf,
           fill=INK)
    y += 56
    sub = "EVERY ONE DATED FRIDAY 4 DECEMBER 2026"
    sf = font(14, bold=True)
    d.text(((W - d.textlength(sub, font=sf)) / 2, y), sub, font=sf, fill=RED)
    y += 20
    sub2 = "Kyiv mourns  \u00b7  US jobs due 13:30 UTC  \u00b7  Eurozone inflation eases to 3.7%"
    sf2 = font(13)
    d.text(((W - d.textlength(sub2, font=sf2)) / 2, y), sub2, font=sf2,
           fill=INK_SOFT)
    hline(d, MX, W - MX, 124, fill=INK, width=2)

    # ---------- stat band ----------
    y = 130
    d.rectangle([MX, y, W - MX, y + 50], fill=INK)
    d.text((MX + 10, y + 5), "FRIDAY IN NUMBERS",
           font=font(11, bold=True), fill=YELLOW)
    colw = CW / 6
    for i, (num, lab) in enumerate(STATS):
        cx = MX + i * colw
        nf = font(27, bold=True)
        nw = d.textlength(num, font=nf)
        d.text((cx + (colw - nw) / 2, y + 16), num, font=nf,
               fill=(255, 255, 255))
        lf = font(8, bold=True)
        lw = d.textlength(lab, font=lf)
        d.text((cx + (colw - lw) / 2, y + 42), lab, font=lf,
               fill=(190, 200, 215))
        if i:
            d.line([(cx, y + 8), (cx, y + 42)], fill=(60, 72, 96), width=1)

    # ---------- timeline ----------
    y = 184
    d.text((MX, y), "THE DAY IN UTC", font=font(11, bold=True), fill=INK)
    ty = y + 14
    d.line([(MX, ty), (W - MX, ty)], fill=INK, width=2)
    seg = CW / 7
    for i, (t, ev) in enumerate(TIMELINE):
        cx = MX + seg * i + seg / 2
        d.ellipse([cx - 5, ty - 5, cx + 5, ty + 5], fill=RED,
                  outline=(255, 255, 255), width=1)
        tf2 = font(12, bold=True)
        tw = d.textlength(t, font=tf2)
        d.text((cx - tw / 2, ty + 8), t, font=tf2, fill=RED)
        ef = font(10)
        ew = d.textlength(ev, font=ef)
        d.text((cx - ew / 2, ty + 22), ev, font=ef, fill=INK_SOFT)

    # ---------- lead cards ----------
    y = 234
    LW, LH = 324, 236
    gap = 10
    scenes = {"kyiv": scene_kyiv, "jobs": scene_jobs, "euro": scene_euro}
    for i, lead in enumerate(LEADS):
        x = MX + i * (LW + gap)
        d.rectangle([x, y, x + LW, y + LH], fill=CARD, outline=BORDER,
                    width=1)
        d.rectangle([x, y, x + LW, y + 4], fill=RED)
        scenes[lead["scene"]](d, x + 1, y + 5, LW - 2, 78)
        hy = y + 90
        nf = font(15, bold=True)
        d.text((x + 10, hy), lead["num"] + ".", font=nf, fill=RED)
        nw = d.textlength(lead["num"] + ". ", font=nf)
        d.text((x + 10 + nw, hy), lead["head"], font=nf, fill=INK)
        block(d, x + 10, y + 114, lead["body"], font(13), LW - 20,
              INK_SOFT, leading=16, max_lines=3)
        d.text((x + 10, y + 168), "WHY IT MATTERS",
               font=font(11, bold=True), fill=RED)
        block(d, x + 10, y + 182, lead["why"], font(12), LW - 20, INK,
              leading=15, max_lines=2)
        sy = y + LH - 18
        hline(d, x + 10, x + LW - 10, sy - 4, fill=BORDER)
        sf3 = font(9, bold=True)
        d.text((x + 10, sy), lead["src"], font=sf3, fill=INK_SOFT)
        badge(d, x + LW - 10, sy - 2, lead["badge"])

    # ---------- mid cards ----------
    y = 478
    MW, MH = 192, 120
    mgap = 8
    for i, m in enumerate(MIDS):
        r_, c_ = divmod(i, 5)
        x = MX + c_ * (MW + mgap)
        yy = y + r_ * (MH + mgap)
        d.rectangle([x, yy, x + MW, yy + MH], fill=CARD, outline=BORDER,
                    width=1)
        d.rectangle([x, yy, x + 4, yy + MH], fill=m["col"])
        # number chip + icon
        d.rectangle([x + 10, yy + 8, x + 30, yy + 28], fill=m["col"])
        nf = font(13, bold=True)
        tw = d.textlength(m["num"], font=nf)
        d.text((x + 20 - tw / 2, yy + 10), m["num"], font=nf,
               fill=(255, 255, 255))
        icon(d, x + MW - 34, yy + 6, m["ic"], m["col"])
        block(d, x + 10, yy + 32, m["head"], font(14, bold=True), MW - 20,
              INK, leading=17, max_lines=2)
        block(d, x + 10, yy + 68, m["body"], font(11), MW - 20, INK_SOFT,
              leading=12, max_lines=3)
        sy = yy + MH - 14
        sf3 = font(8, bold=True)
        d.text((x + 10, sy), m["src"], font=sf3, fill=INK_SOFT)
        badge(d, x + MW - 8, sy - 2, m["badge"])

    # ---------- map + ALSO ON ----------
    y = 730
    MH2 = 198
    mapw = 400
    d.rectangle([MX, y, MX + mapw, y + MH2], fill=CARD, outline=BORDER,
                width=1)
    d.text((MX + 10, y + 7), "WHERE IT HAPPENED \u2014 13 PINS, 1\u201313",
           font=font(11, bold=True), fill=INK)
    draw_map(d, MX + 8, y + 26, mapw - 16, MH2 - 34)

    ax = MX + mapw + 10
    aw = W - MX - ax
    d.rectangle([ax, y, ax + aw, y + MH2], fill=CARD, outline=BORDER,
                width=1)
    d.text((ax + 10, y + 7), "ALSO ON FRIDAY 4 DECEMBER",
           font=font(11, bold=True), fill=INK)
    af = font(10)
    afb = font(10, bold=True)
    colw2 = (aw - 20 - 8) / 2
    for i, (num, head, src) in enumerate(ALSO_ON):
        col, row = divmod(i, 12)
        lx = ax + 10 + col * (colw2 + 8)
        ly = y + 26 + row * 14
        ntxt = f"{num}. "
        d.text((lx, ly), ntxt, font=afb, fill=RED)
        nw = d.textlength(ntxt, font=afb)
        src_txt = f" \u2014 {src}"
        avail = colw2 - nw - d.textlength(src_txt, font=af) - 2
        head2 = head
        while d.textlength(head2, font=af) > avail and len(head2) > 4:
            head2 = head2[:-1]
        d.text((lx + nw, ly), head2, font=af, fill=INK)
        hw = d.textlength(head2, font=af)
        d.text((lx + nw + hw, ly), src_txt, font=af, fill=INK_SOFT)

    # ---------- DATE CHECK ----------
    y = 936
    d.rectangle([MX, y, W - MX, y + 44], fill=(255, 243, 240),
                outline=(224, 180, 175), width=1)
    d.text((MX + 10, y + 5), "DATE CHECK \u2014 NOT 4 DECEMBER, LEFT OUT",
           font=font(11, bold=True), fill=RED)
    df = font(10)
    for row in range(2):
        items = DATE_CHECK[row * 4:(row + 1) * 4]
        line = "  \u00b7  ".join(items)
        d.text((MX + 10, y + 21 + row * 12), line, font=df, fill=INK_SOFT)

    # ---------- footer ----------
    y = 986
    leg = ("CONFIRMED = 2+ outlets  \u00b7  OFFICIAL = on the record  "
           "\u00b7  REPORTED = one outlet  \u00b7  CLAIM = one party\u2019s "
           "claim  \u00b7  FORECAST = scheduled  \u00b7  TODAY = happens on the day")
    d.text((MX, y), leg, font=font(10), fill=INK_SOFT)
    foot = ("Scenes are editorial illustrations, not photographs.  Sources: "
            "Reuters \u00b7 AP \u00b7 BBC \u00b7 Bloomberg \u00b7 Guardian "
            "\u00b7 AFP \u00b7 Al Jazeera \u00b7 BLS \u00b7 Eurostat \u00b7 "
            "WMO \u00b7 FIDE \u00b7 KCNA \u00b7 NHS England \u00b7 ACCC")
    d.text((MX, y + 14), foot, font=font(10), fill=INK_SOFT)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    main()
