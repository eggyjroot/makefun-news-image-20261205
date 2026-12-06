#!/usr/bin/env python3
"""News 5 Dec v5 — content rebuild. Fresh compose (own code).
Lead: Ukraine 12 dead / Kaniv. Hormuz demoted with DATE CHECK.
29 numbered stories, certainty tags, stat strip, pin map, assert-guarded text.
"""
from PIL import Image, ImageDraw, ImageFont, ImageChops
import os

BASE = os.path.expanduser("~/workspace/makefun/news-image-20261205")
W, H = 1600, 2560
M = 40
CW = W - 2 * M

PAPER = (247, 242, 231)
INK = (26, 24, 20)
NAVY = (16, 47, 79)
NAVY2 = (23, 68, 110)
RED = (176, 42, 30)
GOLD = (201, 138, 27)
MUTED = (90, 83, 72)
LIGHT = (255, 252, 244)
RULE = (60, 54, 44)
SEA = (214, 226, 232)
LAND = (216, 199, 158)
LAND_E = (150, 128, 84)
MATTE = (238, 232, 218)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(text, font):
    b = d.textbbox((0, 0), text, font=font)
    return b[2] - b[0]

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def block(x, y, text, font, color, maxw, lh, limit=None, align="left"):
    lines = wrap(text, font, maxw)
    for i, ln in enumerate(lines):
        xx = x
        if align == "right": xx = x + maxw - tw(ln, font)
        if align == "center": xx = x + (maxw - tw(ln, font)) // 2
        d.text((xx, y + i * lh), ln, font=font, fill=color)
    bottom = y + len(lines) * lh
    if limit is not None:
        assert bottom <= limit, f"text overflow: '{text[:40]}...' bottom={bottom} limit={limit}"
    return bottom

def hline(y, color=RULE, wdt=2, x0=M, x1=W - M):
    d.line([(x0, y), (x1, y)], fill=color, width=wdt)

def chip(x, y, num, r=15):
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=LIGHT, width=2)
    f = F(SANS_B, 17 if num < 10 else (14 if r >= 13 else 12))
    t = str(num)
    d.text((x - tw(t, f) // 2, y - (10 if r >= 13 else 8)), t, font=f, fill=LIGHT)

def trim_paint(im, thresh=26, inset=6):
    im = im.convert("RGB")
    corner = im.getpixel((4, 4))
    bg = Image.new("RGB", im.size, corner)
    diff = ImageChops.difference(im, bg).convert("L").point(lambda p: 255 if p > thresh else 0)
    bbox = diff.getbbox()
    if bbox:
        x0, y0, x1, y1 = bbox
        x0 = max(0, x0 - inset); y0 = max(0, y0 - inset)
        x1 = min(im.width, x1 + inset); y1 = min(im.height, y1 + inset)
        return im.crop((x0, y0, x1, y1))
    return im

def place_contain(im, box, bg=PAPER, border=RULE):
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    d.rectangle(box, fill=bg)
    s = min(bw / im.width, bh / im.height)
    nw, nh = max(1, int(im.width * s)), max(1, int(im.height * s))
    r = im.resize((nw, nh), Image.LANCZOS)
    img.paste(r, (x0 + (bw - nw) // 2, y0 + (bh - nh) // 2))
    d.rectangle(box, outline=border, width=2)

def panel(im, idx, n=4, inset=10):
    pw = im.width // n
    return im.crop((idx * pw + inset, inset, (idx + 1) * pw - inset, im.height - inset))

# ---------- load scenes ----------
hero = trim_paint(Image.open(f"{BASE}/assets-v5/media-generation-v5-hero-ukraine-kaniv2-0-c9aa5db6-c912-4cdb-8926-8d8173b6108f.png"))
hormuz = trim_paint(Image.open(f"{BASE}/assets-v5/media-generation-v5-hormuz-tanker-0-4694d5ec-c273-477a-8f91-35a57065f97e.png"))
barca = trim_paint(Image.open(f"{BASE}/assets-v5/media-generation-v5-barca-celebration-0-c6889524-81d2-4077-8a69-fe9c1b99af62.png"))
mine = trim_paint(Image.open(f"{BASE}/assets-fix/media-generation-dec5fix-mine-card-0-3af60e79-f0e0-4e66-a788-39b8fc4bbb2c.webp"), thresh=42, inset=2)
gambia = trim_paint(Image.open(f"{BASE}/assets-fix/media-generation-dec5fix-gambia-card-0-45b4ebb0-3abd-4a9d-bdbd-da720e525035.webp"), thresh=42, inset=2)
gcount = trim_paint(Image.open(f"{BASE}/assets-fix/media-generation-dec5fix-gambia-count-0-6c3e8b04-fdae-40f0-a4b7-313dd4f34e97.webp"), thresh=42, inset=2)
rekoth = trim_paint(Image.open(f"{BASE}/assets-fix/media-generation-dec5fix-reko-thumb-0-e9cfd62f-d0c9-497e-b59f-919643a68213.webp"), thresh=42, inset=2)
montB = Image.open(f"{BASE}/assets/media-generation-dec5-montage-b-0-490bbf34-257e-4a52-a3de-b6efc0deac3c.webp").convert("RGB")
montA = Image.open(f"{BASE}/assets/media-generation-dec5-montage-a-0-f7d00cda-c43a-4748-9a93-0ee314fdac32.webp").convert("RGB")
forthood = panel(montB, 0)
trading = panel(montA, 3)

# ---------- masthead ----------
y = 26
d.text((M, y), "THE SATURDAY LEDGER", font=F(SERIF_B, 58), fill=INK)
d.text((M, y + 66), "WORLD NEWS IN ONE PAGE", font=F(SANS_B, 19), fill=RED)
block(M + 900, y + 6, "29 dated stories · 6 continents · map · date check", F(SANS_B, 20), INK, 620, 26, align="right")
block(M + 900, y + 40, "SATURDAY · 5 DECEMBER 2026", F(SANS_B, 20), INK, 620, 26, align="right")
hline(y + 100, wdt=3)
hline(y + 106, color=RED, wdt=1)

# ---------- headline ----------
y = 142
f_h = F(SERIF_B, 60)
d.text((M, y), "12 DEAD", font=f_h, fill=RED)
d.text((M + tw("12 DEAD ", f_h), y), "AS MISSILES HIT UKRAINE", font=f_h, fill=INK)
block(M, y + 74, "Kaniv dam struck as 25 cruise missiles and 123 drones sweep in overnight — Ukraine says every cruise missile was intercepted  [Reuters · officials]",
      F(SANS, 24), INK, CW, 31, limit=286)

# ---------- lead row ----------
LY = 292
place_contain(hero, (M, LY, M + 990, LY + 600))
chip(M + 26, LY + 26, 1)
block(M, LY + 608, "Kaniv dam on the Dnipro at dawn as missile trails cross the sky and smoke rises over the town. Illustration.",
      F(SANS, 18), MUTED, 990, 23, limit=LY + 640)

RX = M + 1010
RW = W - M - RX
# toll box (316 tall)
d.rectangle([RX, LY, RX + RW, LY + 316], fill=NAVY)
d.text((RX + 18, LY + 12), "THE LEAD · SATURDAY", font=F(SANS_B, 19), fill=GOLD)
d.text((RX + 18, LY + 38), "12", font=F(SERIF_B, 84), fill=LIGHT)
block(RX + 132, LY + 56, "killed in Russian strikes on Ukraine", F(SANS_B, 22), LIGHT, RW - 150, 28)
bullets = [
    "25 cruise missiles + 123 drones launched",
    "Ukraine says all 25 cruise missiles downed",
    "92 drones intercepted; impacts in 36 places",
    "Kaniv dam closed to traffic",
]
by = LY + 140
for b in bullets:
    d.rectangle([RX + 18, by + 7, RX + 26, by + 15], fill=RED)
    by = block(RX + 36, by, b, F(SANS, 18), LIGHT, RW - 54, 22, limit=LY + 284) + 4
block(RX + 18, LY + 288, "Toll CONFIRMED · interceptions: Ukraine says", F(SANS_B, 15), GOLD, RW - 36, 19, limit=LY + 312)

# Fort Hood box (270 tall)
FY = LY + 330
d.rectangle([RX, FY, RX + RW, LY + 600], fill=LIGHT, outline=RULE, width=2)
place_contain(forthood, (RX + 10, FY + 10, RX + 170, LY + 590), bg=MATTE)
chip(RX + 28, FY + 28, 2, r=13)
tx = RX + 182
block(tx, FY + 12, "USA · FORT HOOD", F(SANS_B, 17), RED, RW - 194, 21)
ty = block(tx, FY + 36, "First military execution since 1961", F(SERIF_B, 24), INK, RW - 194, 29, limit=FY + 140)
block(tx, ty + 4, "Nidal Hasan executed by firing squad at 19:17 UTC — first U.S. military execution since 1961, first by firing squad since 1945. Supreme Court rejected a stay minutes before. [U.S. Army · CNN]",
      F(SANS, 17), INK, RW - 194, 21, limit=LY + 592)

# ---------- stat strip ----------
SY = 944
d.rectangle([M, SY, W - M, SY + 96], fill=NAVY)
d.text((M + 16, SY + 8), "SATURDAY IN NUMBERS", font=F(SANS_B, 15), fill=GOLD)
stats = [("12", "killed in Ukraine strikes"), ("30+", "killed in Plateau attacks"),
         ("26", "dead in Fujian tunnel fire"), ("1.15M", "Gambia voters · marble ballots"),
         ("19:17", "UTC · Fort Hood execution")]
sw = CW // 5
for i, (n, lab) in enumerate(stats):
    cx = M + i * sw + 16
    d.text((cx, SY + 28), n, font=F(SERIF_B, 40), fill=LIGHT)
    block(cx, SY + 72, lab, F(SANS, 14), (200, 214, 228), sw - 24, 17, limit=SY + 94)
    if i: d.line([(M + i * sw, SY + 30), (M + i * sw, SY + 88)], fill=NAVY2, width=2)

# ---------- cards ----------
CY = 1056
cards = [
    (3, mine, "PAKISTAN · REKO DIQ", "Mine siege ends: 8 hostages dead",
     "Rescue ends after the Fri-night attack: 8 hostages, 1 soldier and 7 attackers killed; 1,000+ workers evacuated. Toll confirmed Sat. [AP · officials]", "CONFIRMED"),
    (4, gambia, "AFRICA · THE GAMBIA", "A presidency by marbles",
     "~1.15M voters drop marbles into drums at 1,773 polling stations. Polls closed 17:00 GMT; result awaited Sunday. [AP · Reuters]", "CONFIRMED"),
    (5, hormuz, "HORMUZ · DATE CHECK", "Tanker struck off Fujairah",
     "Iran claims five tankers hit; UKMTO logged four incidents Fri–Sat. F-16 downed Fri — friendly-fire probe open. [UKMTO · Iran claim]", "CLAIM: five hit"),
    (6, barca, "SPORT · FOOTBALL", "Raphinha's 100th sinks Celta",
     "Barça 4–1 Celta as Raphinha's brace brings his 100th Barça goal. Chelsea rout Liverpool 3–0. [Reuters]", "CONFIRMED"),
]
cardw = (CW - 3 * 16) // 4
for i, (num, im, kick, head, summ, tag) in enumerate(cards):
    x = M + i * (cardw + 16)
    place_contain(im, (x, CY, x + cardw, CY + 225))
    chip(x + 22, CY + 22, num, r=13)
    yy = block(x, CY + 234, kick, F(SANS_B, 16), RED, cardw, 20)
    yy = block(x, yy + 1, head, F(SERIF_B, 24), INK, cardw, 28, limit=CY + 318)
    yy = block(x, yy + 2, summ, F(SANS, 16), INK, cardw, 20, limit=CY + 400)
    d.rectangle([x, yy + 2, x + tw(tag, F(SANS_B, 13)) + 12, yy + 22], fill=MATTE, outline=GOLD, width=1)
    d.text((x + 6, yy + 4), tag, font=F(SANS_B, 13), fill=NAVY)

# ---------- map + filmstrip ----------
MY = 1510
d.rectangle([M, MY, M + 990, MY + 338], fill=SEA, outline=RULE, width=2)
d.rectangle([M, MY, M + 990, MY + 26], fill=NAVY)
d.text((M + 12, MY + 4), "WHERE SATURDAY HAPPENED · NUMBERED PINS", font=F(SANS_B, 15), fill=LIGHT)

SCALE = 2.2
OX = M + (990 - 360 * SCALE) / 2
OY = MY + 30
def proj(lon, lat):
    return OX + (lon + 180) * SCALE, OY + (82 - lat) * SCALE

continents = [
    [(-168,66),(-160,71),(-145,70),(-135,69),(-125,70),(-115,68),(-105,68),(-95,69),(-90,69),(-85,66),(-82,62),(-78,58),(-70,55),(-65,50),(-60,47),(-65,44),(-70,42),(-72,40),(-74,38),(-75,35),(-76,33),(-79,32),(-81,30),(-81,26),(-82,28),(-84,30),(-87,30),(-89,29),(-92,29),(-94,29),(-97,27),(-97,24),(-96,20),(-94,18),(-92,15),(-88,13),(-84,10),(-80,8),(-78,7),(-80,9),(-83,10),(-85,13),(-87,15),(-88,17),(-88,20),(-90,21),(-91,19),(-94,17),(-96,16),(-100,17),(-104,19),(-107,22),(-109,24),(-111,27),(-114,30),(-117,33),(-120,35),(-122,38),(-124,41),(-124,46),(-127,50),(-130,54),(-134,57),(-139,60),(-145,61),(-152,59),(-158,58),(-162,60),(-166,61)],
    [(-45,60),(-42,65),(-38,70),(-32,68),(-25,70),(-20,74),(-22,78),(-30,80),(-40,80),(-50,78),(-55,73),(-54,68),(-52,62)],
    [(-79,9),(-72,12),(-64,10),(-52,5),(-44,-3),(-35,-8),(-39,-13),(-40,-22),(-48,-26),(-52,-33),(-58,-39),(-62,-41),(-65,-45),(-67,-50),(-68,-54),(-71,-54),(-73,-46),(-73,-37),(-70,-30),(-70,-20),(-75,-15),(-79,-8),(-81,-4),(-80,1),(-77,4)],
    [(-17,15),(-10,29),(-6,35),(3,37),(10,37),(20,32),(30,31),(33,27),(35,22),(38,20),(40,15),(43,12),(48,11),(51,12),(48,5),(41,-2),(40,-8),(37,-18),(35,-24),(31,-29),(27,-34),(20,-35),(17,-32),(14,-22),(12,-15),(13,-10),(9,-1),(6,4),(-3,5),(-8,5),(-13,8)],
    [(-9,43),(-2,49),(0,51),(5,53),(8,55),(8,57),(12,56),(18,56),(21,60),(25,60),(28,59),(30,60),(28,66),(32,70),(40,68),(45,68),(50,69),(60,69),(68,70),(75,72),(85,73),(95,76),(105,77),(115,73),(125,72),(135,72),(145,72),(155,70),(165,69),(175,66),(170,60),(162,56),(156,51),(142,50),(140,45),(132,43),(127,40),(122,38),(120,35),(122,30),(118,25),(110,20),(108,15),(105,9),(103,2),(100,6),(98,10),(94,17),(91,22),(88,22),(85,19),(80,13),(77,8),(73,16),(70,21),(66,25),(61,25),(57,27),(52,26),(50,29),(48,30),(44,29),(42,15),(43,12),(38,20),(35,24),(34,28),(36,36),(30,36),(27,37),(23,36),(22,38),(19,40),(15,38),(16,40),(12,44),(7,44),(3,42),(0,39),(-2,37),(-6,36),(-9,37)],
    [(113,-22),(114,-28),(115,-34),(118,-35),(124,-33),(129,-32),(132,-32),(135,-35),(138,-35),(140,-38),(145,-38),(147,-38),(150,-37),(153,-32),(153,-27),(151,-24),(149,-20),(146,-19),(143,-15),(142,-11),(141,-13),(141,-17),(136,-15),(135,-12),(132,-11),(130,-12),(126,-14),(122,-17),(118,-20)],
]
for poly in continents:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND, outline=LAND_E)
for lon, lat, rx, ry in [(-3, 54, 7, 10), (138, 37, 8, 7), (172, -42, 6, 9), (168, -46, 5, 7), (107, -6, 16, 5), (47, -19, 6, 10), (121, 14, 5, 8), (102, 2, 10, 4), (113, -1, 7, 5)]:
    x, y = proj(lon, lat)
    d.ellipse([x - rx, y - ry, x + rx, y + ry], fill=LAND, outline=LAND_E)
# faint graticule
for glon in range(-150, 180, 30):
    x1, y1 = proj(glon, 82); x2, y2 = proj(glon, -58)
    d.line([(x1, y1), (x2, y2)], fill=(196, 210, 220), width=1)
for glat in range(-60, 90, 30):
    x1, y1 = proj(-180, glat); x2, y2 = proj(180, glat)
    d.line([(x1, y1), (x2, y2)], fill=(196, 210, 220), width=1)
d.rectangle([M, MY, M + 990, MY + 338], outline=RULE, width=2)

pins = [(1,31.5,49.8,0,0),(2,-97.8,31.1,0,0),(3,61.6,29.1,-4,-16),(4,-16.6,13.5,0,0),(5,56.3,25.1,18,4),
        (6,2.2,41.4,-10,-10),(7,115,12,0,0),(8,118,26,0,0),(9,77.1,28.6,10,2),(12,8.9,9.2,0,0),
        (15,-28,38.5,0,0),(22,-47.9,-15.8,0,0),(26,54.4,24.4,-12,2)]
for num, lon, lat, dx, dy in pins:
    x, y = proj(lon, lat)
    chip(int(x + dx), int(y + dy), num, r=13)

block(M, MY + 346, "Pins: 1 Kaniv · 2 Fort Hood · 3 Reko Diq · 4 Gambia · 5 Fujairah · 6 Barcelona · 7 S. China Sea · 8 Fujian · 9 Delhi · 12 Plateau · 15 Azores · 22 Brasília · 26 Abu Dhabi",
      F(SANS, 15), MUTED, 990, 19, limit=MY + 384)

FX = M + 1010
d.text((FX, MY), "SATURDAY IN PICTURES", font=F(SANS_B, 16), fill=NAVY)
thumbs = [(hero, "Kaniv dam"), (gcount, "Gambia count"), (rekoth, "Reko Diq"),
          (hormuz, "Fujairah tanker"), (barca, "Barça win"), (forthood, "Fort Hood")]
tw_ = (RW - 10) // 2
for i, (im, cap) in enumerate(thumbs):
    cx = FX + (i % 2) * (tw_ + 10)
    cy = MY + 24 + (i // 2) * 104
    place_contain(im, (cx, cy, cx + tw_, cy + 84), bg=MATTE)
    block(cx, cy + 86, cap, F(SANS, 13), MUTED, tw_, 16, limit=cy + 102)

# ---------- briefs ----------
BY = 1924
d.text((M, BY), "WORLD BRIEFS", font=F(SERIF_B, 30), fill=INK)
block(M + 300, BY + 8, "CERTAINTY TAGS — CONFIRMED: verified outcome · OFFICIALS: authority statement · CLAIM: one side's claim · REPORTED: single-source report",
      F(SANS, 14), MUTED, CW - 300, 18, limit=BY + 30)
hline(BY + 40, wdt=2)

TAGC = {"CONFIRMED": (30, 110, 60), "OFFICIALS": NAVY2, "CLAIM": RED, "REPORTED": (150, 100, 20)}
cols = [
    [("ASIA-PACIFIC", [
        (7, "S. CHINA SEA", "China water-cannons Philippine vessel [Reuters]", "CONFIRMED"),
        (8, "CHINA · FUJIAN", "Tunnel fire kills 26, injures 10; five detained incl. drivers [Xinhua]", "CONFIRMED"),
        (9, "INDIA", "SpiceJet halts scheduled flights Dec 5–10; charters continue [SpiceJet]", "CONFIRMED"),
        (10, "INDIA", "IOC approves $1.8bn green-ammonia projects [Reuters]", "CONFIRMED"),
        (11, "NEW ZEALAND", "Labour wins Wairarapa recount [Reuters]", "CONFIRMED")]),
     ("AFRICA", [
        (12, "NIGERIA · PLATEAU", "At least 30 killed in village attacks; dozens of homes burned [Reuters]", "CONFIRMED"),
        (13, "SOUTH AFRICA", "Women beat Uzbekistan 3–0 in World Cup playoffs [Reuters]", "CONFIRMED")])],
    [("EUROPE", [
        (14, "EU", "€1.79bn paid Fri for Ukraine air defence incl. SAMP/T NG [EU Commission]", "CONFIRMED"),
        (15, "PORTUGAL · AZORES", "Flash floods sweep São Miguel [Local reports]", "REPORTED"),
        (16, "ITALY", "Health workers march in Rome over cuts [Reuters]", "CONFIRMED"),
        (17, "UKRAINE", "MI6 chief claims 600,000 Russian troops killed [Reuters]", "CLAIM")]),
     ("MIDDLE EAST", [
        (18, "LEBANON", "Hezbollah chief vows more protests [Reuters]", "CONFIRMED"),
        (19, "LEBANON", "80+ soldiers hurt in protest days, PM says [Reuters]", "OFFICIALS"),
        (20, "YEMEN", "Houthi missile hits Farasan port pier [SPA]", "OFFICIALS"),
        (21, "IRAN", "Araghchi warns war could spiral 'out of control' [AP]", "CONFIRMED")])],
    [("AMERICAS", [
        (22, "BRAZIL", "Bolsonaro leaves hospital, returns to house arrest [Reuters]", "CONFIRMED"),
        (23, "USA", "Tornado watch issued for Texas–Oklahoma [NWS]", "OFFICIALS")]),
     ("SCIENCE & TECH", [
        (24, "CHINA · SPACE", "Tianwen-2 collects first asteroid samples, 03:59 UTC [CNSA]", "CONFIRMED"),
        (25, "SPACE", "Astronaut Menon runs marathon from the ISS [NASA]", "CONFIRMED")]),
     ("SPORT & MARKETS", [
        (26, "F1", "Hadjar takes first career pole in Abu Dhabi, 1:23.956 [Reuters]", "CONFIRMED"),
        (27, "FOOTBALL", "England women reach World Cup; Iceland first [Reuters]", "CONFIRMED"),
        (28, "CRICKET", "Pretorius, 20, youngest with tons in all formats [ICC]", "CONFIRMED"),
        (29, "MARKETS", "Nasdaq −2.37% Friday; Brent $91.63 Fri close [Reuters]", "CONFIRMED")])],
]
colw = (CW - 2 * 24) // 3
BRIEF_LIMIT = 2420
for ci, col in enumerate(cols):
    x = M + ci * (colw + 24)
    y = BY + 52
    for region, items in col:
        d.rectangle([x, y, x + colw, y + 24], fill=NAVY)
        d.text((x + 8, y + 3), region, font=F(SANS_B, 15), fill=LIGHT)
        y += 30
        for num, place, text, tag in items:
            chip(x + 13, y + 9, num, r=12)
            f1, f2, tf = F(SANS_B, 15), F(SANS, 15), F(SANS_B, 11)
            head = f"{place} — "
            lines = wrap(head + text, f2, colw - 36)
            d.text((x + 32, y), head, font=f1, fill=RED)
            first_rest = lines[0][len(head):] if lines[0].startswith(head) else lines[0]
            d.text((x + 32 + tw(head, f1), y), first_rest, font=f2, fill=INK)
            yy = y + 18
            for ln in lines[1:]:
                d.text((x + 32, yy), ln, font=f2, fill=INK); yy += 18
            last = lines[-1]
            last_w = tw(head, f1) + tw(first_rest, f2) if len(lines) == 1 else tw(last, f2)
            tagx = x + 32 + last_w + 8
            if tagx + tw(tag, tf) <= x + colw:
                d.text((tagx, yy - 15), tag, font=tf, fill=TAGC[tag])
            else:
                d.text((x + 32, yy), tag, font=tf, fill=TAGC[tag]); yy += 16
            y = yy + 7
            assert y <= BRIEF_LIMIT, f"brief overflow col {ci} item {num}: y={y}"
        y += 5

# ---------- date check + footer ----------
DY = 2426
d.rectangle([M, DY, W - M, DY + 48], fill=(250, 244, 230), outline=RED, width=2)
block(M + 12, DY + 6, "DATE CHECK — F-16 downed Fri 4 Dec, probe open · Reko Diq attacked Fri night, toll confirmed Sat · Fujian fire ~midnight Fri–Sat · Plateau attacks Thu–Fri, toll reported Sat · EU €1.79bn paid Fri · SpiceJet halt announced Fri, began Sat · Market figures are Friday closes · Gaza Wednesday-storm tolls excluded",
      F(SANS, 15), INK, CW - 24, 19, limit=DY + 46)

FY2 = 2478
d.rectangle([M, FY2, W - M, H - 24], fill=NAVY)
block(M + 14, FY2 + 7, "TIMELINE (UTC) — Overnight: 25 missiles + 123 drones over Ukraine · 03:59 Tianwen-2 samples asteroid · 17:00 Gambia polls close · 19:17 Hasan executed",
      F(SANS_B, 15), LIGHT, CW - 28, 19, limit=FY2 + 28)
block(M + 14, FY2 + 27, "ALSO SATURDAY — Chelsea 3–0 Liverpool · Brentford 1–1 Man City · Man Utd 3–1 Coventry · Wembanyama 40, Spurs 129–122 Dallas · Utah 34–33 Texas Tech",
      F(SANS, 15), (200, 214, 228), CW - 28, 19, limit=H - 26)

img.save(f"{BASE}/entry-v5.png")
print("saved entry-v5.png", img.size)
img.resize((300, int(300 * H / W)), Image.LANCZOS).save(f"{BASE}/qc-v5-judging-300.png")
print("saved judging preview")
