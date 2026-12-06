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

def place_cover(im, box, bg=MATTE, border=RULE, cy_frac=0.5):
    """Fill frame; crop overflow around subject centre (cy_frac of source height)."""
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    d.rectangle(box, fill=bg)
    s = max(bw / im.width, bh / im.height)
    nw, nh = max(1, int(im.width * s)), max(1, int(im.height * s))
    r = im.resize((nw, nh), Image.LANCZOS)
    ox = (nw - bw) // 2
    oy = int((nh - bh) * cy_frac)
    oy = max(0, min(nh - bh, oy))
    img.paste(r.crop((ox, oy, ox + bw, oy + bh)), (x0, y0))
    d.rectangle(box, outline=border, width=2)

def panel(im, idx, n=4, inset=10):
    pw = im.width // n
    return im.crop((idx * pw + inset, inset, (idx + 1) * pw - inset, im.height - inset))

# ---------- load scenes ----------
hero = trim_paint(Image.open(f"{BASE}/assets-v5/media-generation-v5-hero-ukraine-kaniv2-0-c9aa5db6-c912-4cdb-8926-8d8173b6108f.png"))
hormuz = trim_paint(Image.open(f"{BASE}/assets-v5/media-generation-v5-hormuz-tanker-0-4694d5ec-c273-477a-8f91-35a57065f97e.png"))
barca = trim_paint(Image.open(f"{BASE}/assets-v5/media-generation-v5-barca-celebration-0-c6889524-81d2-4077-8a69-fe9c1b99af62.png"))
mine = trim_paint(Image.open(f"{BASE}/assets-fix/media-generation-dec5fix-mine-card-0-3af60e79-f0e0-4e66-a788-39b8fc4bbb2c.webp"), thresh=12, inset=0)
# tighter: crop to painting body (drop pale paper margins so scene fills card)
_mw, _mh = mine.size
mine = mine.crop((int(_mw * 0.06), int(_mh * 0.15), int(_mw * 0.96), int(_mh * 0.90)))
fujian = trim_paint(Image.open(f"{BASE}/assets-v5/media-generation-v51-fujian-tunnel-0-90f7ceb8-b685-48bf-891a-3891531f9a98.webp"), thresh=14, inset=0)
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
    place_contain(im, (x, CY, x + cardw, CY + 248))
    chip(x + 22, CY + 22, num, r=13)
    yy = block(x, CY + 256, kick, F(SANS_B, 16), RED, cardw, 20)
    yy = block(x, yy + 1, head, F(SERIF_B, 24), INK, cardw, 28, limit=CY + 338)
    yy = block(x, yy + 2, summ, F(SANS, 16), INK, cardw, 20, limit=CY + 424)
    d.rectangle([x, yy + 2, x + tw(tag, F(SANS_B, 13)) + 12, yy + 22], fill=MATTE, outline=GOLD, width=1)
    d.text((x + 6, yy + 4), tag, font=F(SANS_B, 13), fill=NAVY)

# ---------- map + filmstrip (v5.1: real coastlines, respread pins, bigger strip) ----------
MY = 1516
MAPW, MAPH = 880, 366
d.rectangle([M, MY, M + MAPW, MY + MAPH], fill=SEA, outline=RULE, width=2)
d.rectangle([M, MY, M + MAPW, MY + 26], fill=NAVY)
d.text((M + 12, MY + 4), "WHERE SATURDAY HAPPENED · NUMBERED PINS", font=F(SANS_B, 15), fill=LIGHT)

SCALE = 2.38
OX = M + (MAPW - 360 * SCALE) / 2
OY = MY + 28
def proj(lon, lat):
    return OX + (lon + 180) * SCALE, OY + (83 - lat) * SCALE

# graticule under land
for glon in range(-150, 180, 30):
    x1, y1 = proj(glon, 83); x2, y2 = proj(glon, -60)
    d.line([(x1, y1), (x2, y2)], fill=(198, 212, 222), width=1)
for glat in range(-60, 90, 30):
    x1, y1 = proj(-180, glat); x2, y2 = proj(180, glat)
    d.line([(x1, y1), (x2, y2)], fill=(198, 212, 222), width=1)

# Detailed original coastline polygons (lon,lat), drawn by hand from geographic knowledge.
north_america = [(-168,66),(-165,68),(-161,70),(-156,71),(-150,70),(-144,70),(-140,70),(-136,69),(-131,69),(-126,70),(-121,70),(-116,68),(-111,68),(-106,68),(-100,69),(-95,69),(-92,67),(-90,64),(-87,62),(-84,60),(-82,56),(-79,52),(-77,50),(-74,50),(-71,50),(-68,49),(-65,46),(-61,46),(-64,44),(-67,44),(-69,44),(-70,42),(-72,41),(-74,40),(-75,38),(-76,36),(-76,34),(-78,34),(-80,32),(-81,30),(-81,27),(-80,25),(-81,26),(-82,28),(-84,30),(-86,30),(-88,30),(-89,29),(-91,29),(-93,29),(-95,28),(-97,27),(-97,25),(-97,23),(-96,21),(-95,19),(-94,18),(-92,18),(-91,19),(-90,21),(-88,22),(-88,19),(-88,16),(-86,13),(-84,11),(-82,9),(-79,9),(-77,7),(-79,8),(-81,10),(-83,10),(-84,13),(-86,14),(-87,16),(-88,18),(-89,17),(-91,15),(-93,15),(-95,16),(-97,16),(-100,17),(-102,18),(-104,20),(-105,21),(-107,23),(-108,24),(-110,25),(-111,27),(-112,29),(-114,30),(-115,32),(-117,33),(-118,34),(-120,35),(-121,36),(-122,38),(-123,40),(-124,42),(-124,44),(-124,46),(-125,48),(-127,50),(-129,52),(-131,54),(-133,56),(-135,58),(-138,59),(-141,60),(-144,60),(-147,61),(-150,60),(-152,58),(-154,58),(-157,57),(-159,57),(-161,58),(-163,60),(-165,61),(-167,63)]
greenland = [(-44,60),(-42,62),(-40,64),(-38,66),(-36,68),(-33,68),(-29,68),(-25,70),(-21,72),(-19,74),(-20,76),(-24,78),(-29,80),(-35,81),(-42,81),(-48,79),(-52,76),(-54,72),(-54,68),(-52,64),(-49,61)]
south_america = [(-77,7),(-75,10),(-72,12),(-69,11),(-66,10),(-62,10),(-59,8),(-55,6),(-52,5),(-50,2),(-46,-1),(-44,-3),(-41,-3),(-38,-5),(-35,-7),(-35,-9),(-37,-11),(-38,-14),(-39,-17),(-39,-20),(-40,-22),(-42,-23),(-45,-24),(-48,-26),(-49,-29),(-50,-31),(-52,-33),(-54,-35),(-56,-36),(-57,-38),(-58,-39),(-59,-41),(-61,-42),(-62,-44),(-64,-46),(-65,-48),(-66,-50),(-67,-52),(-68,-54),(-69,-55),(-71,-54),(-72,-51),(-73,-47),(-73,-43),(-73,-40),(-72,-37),(-71,-33),(-70,-29),(-70,-25),(-70,-21),(-70,-18),(-73,-16),(-75,-15),(-77,-12),(-78,-9),(-80,-6),(-81,-4),(-81,-1),(-80,1),(-79,3),(-77,5)]
africa = [(-17,15),(-16,19),(-14,24),(-11,28),(-9,31),(-6,34),(-2,35),(2,37),(6,37),(10,37),(11,34),(15,32),(20,32),(25,32),(30,31),(32,31),(33,28),(34,26),(35,23),(36,21),(37,19),(38,17),(39,15),(40,14),(42,13),(43,12),(45,11),(48,11),(50,12),(51,11),(50,8),(48,5),(46,2),(42,-2),(40,-5),(39,-8),(38,-12),(36,-16),(35,-20),(34,-24),(32,-27),(30,-30),(27,-33),(25,-34),(21,-35),(19,-34),(17,-32),(16,-29),(14,-25),(13,-20),(12,-16),(12,-12),(13,-9),(11,-5),(9,-2),(9,2),(6,4),(3,6),(-1,5),(-4,5),(-7,4),(-10,6),(-13,8),(-15,11),(-17,13)]
madagascar = [(44,-16),(46,-14),(49,-13),(50,-16),(49,-19),(48,-22),(47,-24),(45,-25),(44,-23),(43,-20),(43,-17)]
eurasia = [(-9,37),(-9,39),(-9,42),(-9,43),(-2,44),(-1,46),(-2,48),(-4,48),(-2,50),(0,50),(2,51),(4,52),(6,53),(7,54),(8,55),(8,57),(10,57),(11,58),(12,55),(14,54),(17,55),(19,55),(21,56),(22,58),(24,59),(26,59),(28,60),(29,60),(28,62),(26,64),(25,66),(24,68),(27,70),(30,70),(33,70),(36,68),(40,67),(44,68),(48,68),(52,68),(57,69),(62,69),(67,69),(70,70),(73,71),(77,72),(81,73),(85,73),(90,74),(95,75),(100,76),(104,77),(108,75),(112,73),(117,73),(122,72),(127,72),(132,71),(137,72),(142,72),(147,71),(152,70),(157,70),(162,69),(167,68),(172,67),(177,66),(179,65),(176,63),(172,61),(169,60),(166,60),(163,59),(161,57),(159,54),(157,51),(154,49),(150,47),(145,47),(142,48),(141,45),(140,42),(138,40),(135,39),(132,41),(130,42),(128,40),(127,38),(126,36),(124,35),(122,34),(121,32),(122,30),(121,28),(119,26),(117,24),(114,22),(111,21),(109,20),(108,17),(107,14),(106,11),(104,9),(103,6),(102,2),(101,3),(100,6),(99,8),(98,10),(97,13),(96,16),(94,18),(93,20),(92,21),(90,22),(88,22),(87,21),(85,19),(83,17),(81,15),(80,13),(79,10),(78,8),(77,8),(76,10),(74,14),(72,18),(71,20),(70,22),(68,23),(67,24),(65,25),(63,25),(61,25),(59,25),(57,27),(56,27),(54,26),(52,25),(51,24),(50,26),(50,28),(49,30),(48,30),(47,29),(44,29),(43,27),(42,24),(41,21),(40,18),(39,15),(38,13),(39,12),(41,12),(43,12),(45,12),(48,14),(51,16),(54,17),(56,19),(58,20),(59,22),(58,23),(56,24),(54,24),(52,25),(50,25),(48,26),(47,27),(46,27),(45,27),(43,28),(42,29),(40,30),(39,31),(37,32),(36,34),(36,36),(34,36),(33,36),(31,36),(30,36),(28,37),(27,37),(26,38),(24,38),(23,36),(22,37),(22,39),(21,40),(20,40),(19,41),(18,40),(17,40),(16,38),(15,38),(15,40),(14,41),(13,42),(12,44),(10,44),(8,44),(7,44),(6,43),(4,43),(3,43),(3,42),(1,41),(0,39),(-1,38),(-2,37),(-4,36),(-6,36),(-7,37),(-9,37)]
australia = [(113,-22),(113,-25),(114,-28),(114,-31),(115,-34),(117,-35),(120,-34),(124,-33),(128,-32),(130,-32),(133,-32),(135,-35),(137,-35),(138,-36),(140,-38),(142,-38),(144,-38),(146,-39),(147,-38),(149,-37),(150,-37),(151,-35),(152,-33),(153,-31),(153,-28),(152,-26),(151,-24),(150,-22),(149,-20),(147,-19),(146,-18),(145,-16),(144,-14),(143,-12),(142,-11),(142,-13),(142,-16),(141,-18),(140,-18),(138,-16),(137,-16),(136,-15),(135,-13),(134,-12),(132,-11),(131,-12),(129,-13),(127,-14),(125,-15),(123,-17),(121,-18),(119,-20),(117,-21),(115,-21)]
islands = [
    [(-5,50),(-3,51),(-1,51),(1,52),(1,53),(0,55),(-1,57),(-3,58),(-5,57),(-6,55),(-5,52)],  # Britain
    [(-8,52),(-6,52),(-6,54),(-7,55),(-9,54),(-10,52)],  # Ireland
    [(130,31),(132,33),(134,34),(136,35),(138,35),(140,36),(141,38),(141,40),(141,42),(140,43),(139,41),(137,38),(135,36),(133,34),(131,32)],  # Japan
    [(95,5),(97,3),(100,0),(102,-2),(104,-4),(106,-6),(105,-7),(102,-5),(99,-2),(96,2)],  # Sumatra-ish
    [(109,1),(111,2),(114,3),(117,5),(119,2),(118,-1),(115,-3),(112,-3),(110,-1)],  # Borneo
    [(105,-6),(108,-6),(111,-7),(114,-8),(114,-9),(110,-8),(106,-7)],  # Java
    [(119,-1),(121,0),(123,0),(122,-2),(121,-4),(120,-5),(119,-3)],  # Sulawesi-ish
    [(131,-1),(135,-2),(139,-3),(143,-4),(146,-6),(147,-8),(143,-8),(138,-7),(133,-4)],  # New Guinea
    [(120,18),(121,17),(122,15),(121,13),(120,11),(119,13),(120,16)],  # Luzon
    [(122,7),(124,8),(126,8),(126,6),(124,6),(122,7)],  # Mindanao
    [(79,9),(81,9),(82,7),(80,6),(79,7)],  # Sri Lanka
    [(167,-45),(169,-44),(171,-43),(172,-41),(170,-42),(168,-44)],  # NZ South
    [(174,-37),(176,-37),(178,-38),(176,-40),(174,-39)],  # NZ North
    [(-85,23),(-82,23),(-79,22),(-76,21),(-74,20),(-77,21),(-81,22),(-84,22)],  # Cuba
    [(47,-13),(49,-14),(50,-16),(49,-19),(47,-22),(45,-25),(44,-23),(43,-19),(44,-16)],  # Madagascar (dup-safe overlay)
]
for poly in [north_america, greenland, south_america, africa, madagascar, eurasia, australia] + islands:
    pts = [proj(lon, lat) for lon, lat in poly]
    d.polygon([(x + 2, y + 2) for x, y in pts], fill=(188, 172, 128))
    d.polygon(pts, fill=LAND, outline=LAND_E)
d.rectangle([M, MY, M + MAPW, MY + MAPH], outline=RULE, width=2)

# pins: true lon/lat + display offset; leader dot+line when offset; min separation asserted
pins = [(1,31.5,49.8,0,0),(2,-97.8,31.1,0,0),(3,61.6,29.1,-20,-24),(4,-16.6,13.5,-6,4),(5,56.3,25.1,30,-20),
        (6,2.2,41.4,-18,-4),(7,115,12,20,14),(8,118,26,-8,-20),(9,77.1,28.6,22,-16),(12,8.9,9.2,4,6),
        (15,-28,38.5,0,0),(22,-47.9,-15.8,0,0),(26,54.4,24.4,-30,18)]
centers = []
for num, lon, lat, dx, dy in pins:
    x, y = proj(lon, lat)
    cx, cy = int(x + dx), int(y + dy)
    centers.append((num, cx, cy))
    if dx or dy:
        d.line([(x, y), (cx, cy)], fill=RED, width=2)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=RED, outline=LIGHT, width=1)
for i in range(len(centers)):
    for j in range(i + 1, len(centers)):
        n1, x1, y1 = centers[i]; n2, x2, y2 = centers[j]
        dist = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
        assert dist >= 33, f"pin separation {n1}-{n2}: {dist:.1f}px < 33"
for num, cx, cy in centers:
    chip(cx, cy, num, r=13)

block(M, MY + MAPH + 8, "Pins: 1 Kaniv · 2 Fort Hood · 3 Reko Diq · 4 Gambia · 5 Fujairah · 6 Barcelona · 7 S. China Sea · 8 Fujian · 9 Delhi · 12 Plateau · 15 Azores · 22 Brasília · 26 Abu Dhabi",
      F(SANS, 15), MUTED, MAPW, 19, limit=MY + MAPH + 46)

FX = M + MAPW + 20
FW = W - M - FX
d.text((FX, MY), "SATURDAY IN PICTURES", font=F(SANS_B, 17), fill=NAVY)
thumbs = [(hero, "1 · Kaniv dam", "cover"), (gcount, "4 · Gambia count", "cover"), (rekoth, "3 · Reko Diq", "cover"),
          (hormuz, "5 · Fujairah tanker", "cover"), (barca, "6 · Barça win", "cover"), (fujian, "8 · Fujian tunnel", "cover"),
          (mine, "3 · Mine camp", "cover"), (forthood, "2 · Fort Hood", "contain"), (trading, "29 · Trading floor", "contain")]
tw_ = (FW - 24) // 3
for i, (im, cap, mode) in enumerate(thumbs):
    cx = FX + (i % 3) * (tw_ + 12)
    cy = MY + 26 + (i // 3) * 130
    if mode == "cover":
        place_cover(im, (cx, cy, cx + tw_, cy + 112))
    else:
        place_contain(im, (cx, cy, cx + tw_, cy + 112), bg=MATTE)
    block(cx, cy + 113, cap, F(SANS_B, 13), MUTED, tw_, 16, limit=cy + 130)

# ---------- briefs ----------
BY = 1952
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
    y = BY + 48
    for region, items in col:
        d.rectangle([x, y, x + colw, y + 22], fill=NAVY)
        d.text((x + 8, y + 2), region, font=F(SANS_B, 15), fill=LIGHT)
        y += 27
        for num, place, text, tag in items:
            chip(x + 13, y + 9, num, r=12)
            f1, f2, tf = F(SANS_B, 15), F(SANS, 15), F(SANS_B, 11)
            head = f"{place} — "
            lines = wrap(head + text, f2, colw - 36)
            d.text((x + 32, y), head, font=f1, fill=RED)
            first_rest = lines[0][len(head):] if lines[0].startswith(head) else lines[0]
            d.text((x + 32 + tw(head, f1), y), first_rest, font=f2, fill=INK)
            yy = y + 17
            for ln in lines[1:]:
                d.text((x + 32, yy), ln, font=f2, fill=INK); yy += 17
            last = lines[-1]
            last_w = tw(head, f1) + tw(first_rest, f2) if len(lines) == 1 else tw(last, f2)
            tagx = x + 32 + last_w + 8
            if tagx + tw(tag, tf) <= x + colw:
                d.text((tagx, yy - 15), tag, font=tf, fill=TAGC[tag])
            else:
                d.text((x + 32, yy), tag, font=tf, fill=TAGC[tag]); yy += 16
            y = yy + 5
            assert y <= BRIEF_LIMIT, f"brief overflow col {ci} item {num}: y={y}"
        y += 3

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

img.save(f"{BASE}/entry-v5_1.png")
print("saved entry-v5_1.png", img.size)
img.resize((300, int(300 * H / W)), Image.LANCZOS).save(f"{BASE}/qc-v5_1-judging-300.png")
print("saved judging preview")
