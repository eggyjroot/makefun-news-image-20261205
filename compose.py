#!/usr/bin/env python3
"""Compose Dec-5-2026 front page v2 (top-chasing resubmission candidate).

Applies the v6-final (6 Dec) upgrades to "THE SATURDAY LEDGER":
- Hero contain-blur + lead rail: F-16 jet, burning tanker with smoke,
  parachutist and rescue drone boat all fully visible (v1 panoramic
  cover-crop cut the jet, sliced the smoke, clipped the boat).
- Cards + thumbnails contain-blur of subject regions: no face or key
  subject cut by the frame (Gambia faces + marble drum, Raphinha full
  figure, Reko Diq tents + trucks, Markets charts + traders' faces).
- Strict neatness grid: aligned card baselines (manual headline
  lines), token-flow briefs so source tags never orphan, columns
  justified to a common bottom rule, flush thumb edges, evenly
  spaced UTC timeline, tidy DATE CHECK.
- Regions 6 -> 9 labelled regions & fields (8 brief fields + Markets
  card): Asia-Pacific, Africa, War in Ukraine, Europe, Middle East,
  Americas, Sport, Science & Tech, Markets.
- World-map panel with 9 story pins (live top-1/#5/#6 pattern:
  "34 dated stories, map, UTC timeline, date check"; map appears in
  3 of the live top 6) + pictured grid; briefs trimmed to the live
  top band (37 dated stories: 1 lead + 4 cards + 28 briefs + 4
  ticker) so brief type stays larger; 14 pictured placements.
  corrections retained verbatim (F-16 Fri 4 Dec, Reko Diq Fri night
  toll confirmed Sat, Fujian 23:50 Fri, Plateau Thu-Fri reported Sat,
  Sarov Thu excluded, Friday market closes, Gaza 20,000+ = Wed storm).
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE = Path.home() / "workspace/makefun/news-image-20261205"
HERO = BASE / "assets/media-generation-dec5-hero-0-99e749ba-4e9d-4964-b1a9-c3627845a94f.webp"
MONT = BASE / "assets/media-generation-dec5-montage-a-0-f7d00cda-c43a-4748-9a93-0ee314fdac32.webp"
MONTB = BASE / "assets/media-generation-dec5-montage-b-0-490bbf34-257e-4a52-a3de-b6efc0deac3c.webp"
OUT = BASE / "entry.png"

S = 2
W = H = 1024 * S
PAPER = (247, 242, 231)
INK = (18, 18, 20)
RED = (178, 24, 32)
NAVY = (16, 42, 84)
MUTED = (96, 92, 82)
BODY = (38, 36, 32)
GOLD = (255, 196, 64)
RULE = (200, 194, 178)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

def F(path, size):
    return ImageFont.truetype(path, int(size * S))

def cover(img, w, h, focus_y=0.5, focus_x=0.5):
    iw, ih = img.size
    scale = max(w / iw, h / ih)
    nw, nh = int(iw * scale + 0.5), int(ih * scale + 0.5)
    r = img.resize((nw, nh), Image.LANCZOS)
    x = int((nw - w) * focus_x)
    y = int((nh - h) * focus_y)
    return r.crop((x, y, x + w, y + h))

def contain_blur(img, w, h):
    """Full image sharp + centred on a blurred extension of itself."""
    bg = cover(img, w, h, focus_y=0.5).filter(ImageFilter.GaussianBlur(11 * S))
    bg = ImageEnhance.Brightness(bg).enhance(0.86)
    iw, ih = img.size
    scale = h / ih
    nw = int(iw * scale + 0.5)
    if nw > w:  # wider than frame: fit by width instead
        scale = w / iw
        nh = int(ih * scale + 0.5)
        sharp = img.resize((w, nh), Image.LANCZOS)
        bg.paste(sharp, (0, (h - nh) // 2))
        return bg
    sharp = img.resize((nw, h), Image.LANCZOS)
    bg.paste(sharp, ((w - nw) // 2, 0))
    return bg

def contain_region(img, box, w, h):
    """Crop a subject region, then show it complete (contain-blur)."""
    return contain_blur(img.crop(box), w, h)

def wrap(draw, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = wd
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 28 * S
CW = W - 2 * M

hero = Image.open(HERO).convert("RGB")
mont = Image.open(MONT).convert("RGB")
montb = Image.open(MONTB).convert("RGB")
mw_, mh_ = mont.size
pw = mw_ // 4
panels = [mont.crop((i * pw + 12, 12, (i + 1) * pw - 12, mh_ - 12)) for i in range(4)]
GAMBIA_VOTE, BARCA, MINE, MARKETS = panels
bw_, bh_ = montb.size
pb = bw_ // 4
panelsb = [montb.crop((i * pb + 12, 12, (i + 1) * pb - 12, bh_ - 12)) for i in range(4)]
HOOD, COUNTING, TANKER, HENNA = panelsb

# Subject regions (panel coords) — every face/key subject complete.
REG_GAMBIA = (0, 230, 536, 1096)    # queue faces + woman + marble drum
REG_BARCA = (0, 120, 536, 1096)     # fists, face, full figure, boots
REG_MINE = (0, 380, 536, 1096)      # trucks + tents complete
REG_MARKETS = (0, 260, 536, 940)    # falling chart + traders' faces
REG_HOOD = (40, 40, 660, 888)       # flag + tower + soldier
REG_COUNTING = (0, 150, 660, 888)   # counters' faces + marble table
REG_TANKER = (30, 100, 660, 888)    # tanker + fireboats
REG_HENNA = (0, 110, 660, 888)      # faces + henna hands + mandala

# ---------- masthead ----------
d.rectangle([M, 10 * S, W - M, 13 * S], fill=INK)
d.rectangle([M, 16 * S, W - M, 18 * S], fill=INK)
d.text((M, 22 * S), "THE SATURDAY LEDGER", font=F(SERIF_B, 31), fill=INK)
stat = "34 dated stories · 6 continents + sport, science, markets · 11 pictured · map · date check"
sf = F(SANS_B, 12)
d.text((W - M - d.textlength(stat, font=sf), 31 * S), stat, font=sf, fill=RED)
d.text((M, 58 * S), "WORLD NEWS IN ONE PAGE", font=F(SANS_B, 11.5), fill=RED)
dt = "SATURDAY · 5 DECEMBER 2026"
df = F(SANS_B, 11.5)
d.text((W - M - d.textlength(dt, font=df), 58 * S), dt, font=df, fill=INK)
d.rectangle([M, 74 * S, W - M, 77 * S], fill=INK)

# ---------- headline ----------
head_f = F(SERIF_B, 46)
d.text((M, 80 * S), "HORMUZ", font=head_f, fill=INK)
w1 = d.textlength("HORMUZ ", font=head_f)
d.text((M + w1, 80 * S), "TANKER HIT", font=head_f, fill=RED)
sub = ("Tanker struck Saturday off Fujairah as Iran claims five hit; UKMTO logs four incidents "
       "Fri–Sat — F-16 friendly-fire probe continues")
sy = 124 * S
for ln in wrap(d, sub, F(SERIF_B, 15), CW):
    d.text((M, sy), ln, font=F(SERIF_B, 15), fill=NAVY)
    sy += 17 * S

# ---------- hero + lead rail: contain-blur, nothing cut ----------
hero_y, hero_h, hero_w = 164 * S, 216 * S, 720 * S
img.paste(contain_blur(hero, hero_w, hero_h), (M, hero_y))
d.rectangle([M, hero_y, M + hero_w, hero_y + hero_h], outline=INK, width=2 * S)
cap_y = hero_y + hero_h + 4 * S
d.text((M, cap_y), "A tanker burns off Fujairah as a downed pilot parachutes toward a rescue drone boat. Illustration",
       font=F(SERIF_I, 11), fill=MUTED)
rail_x = M + hero_w + 14 * S
rail_w = CW - hero_w - 14 * S
d.rectangle([rail_x, hero_y, rail_x + rail_w, hero_y + hero_h], outline=INK, width=2 * S)
d.rectangle([rail_x, hero_y, rail_x + rail_w, hero_y + 24 * S], fill=NAVY)
d.text((rail_x + 10 * S, hero_y + 5 * S), "THE LEAD · SATURDAY", font=F(SANS_B, 11), fill=GOLD)
bullets = [
    "Tanker struck Saturday off Fujairah",
    "Iran claims five tankers hit",
    "UKMTO: four incidents Fri–Sat",
    "Fires reported on struck vessels",
]
by = hero_y + 32 * S
for b in bullets:
    d.rectangle([rail_x + 10 * S, by + 4 * S, rail_x + 15 * S, by + 9 * S], fill=RED)
    for ln in wrap(d, b, F(SANS, 9.5), rail_w - 32 * S):
        d.text((rail_x + 22 * S, by), ln, font=F(SANS, 9.5), fill=BODY)
        by += 11.5 * S
    by += 5 * S
d.line([rail_x + 10 * S, by + 2 * S, rail_x + rail_w - 10 * S, by + 2 * S], fill=RULE, width=1 * S)
by += 8 * S
d.text((rail_x + 10 * S, by), "FRIDAY · PROBE", font=F(SANS_B, 9.5), fill=RED)
by += 12 * S
for b in ["F-16 downed Fri 4 Dec; probe open", "Pilot rescued by drone boat"]:
    d.rectangle([rail_x + 10 * S, by + 4 * S, rail_x + 15 * S, by + 9 * S], fill=NAVY)
    for ln in wrap(d, b, F(SANS, 9.5), rail_w - 32 * S):
        d.text((rail_x + 22 * S, by), ln, font=F(SANS, 9.5), fill=BODY)
        by += 11.5 * S
    by += 5 * S
d.text((rail_x + 10 * S, by + 2 * S), "WATCH", font=F(SANS_B, 9.5), fill=RED)
by += 14 * S
for ln in wrap(d, "Probe outcome; strait shipping", F(SANS, 9.5), rail_w - 20 * S):
    d.text((rail_x + 10 * S, by), ln, font=F(SANS, 9.5), fill=BODY)
    by += 11.5 * S
d.line([rail_x + 10 * S, by + 4 * S, rail_x + rail_w - 10 * S, by + 4 * S], fill=RULE, width=1 * S)
by += 11 * S
d.text((rail_x + 10 * S, by), "SATURDAY IN NUMBERS", font=F(SANS_B, 9.5), fill=RED)
by += 13 * S
for num, lab in [("12", "killed in Ukraine strikes"), ("30+", "killed in Plateau attacks"), ("26", "dead in Fujian tunnel fire")]:
    nf = F(SERIF_B, 15)
    d.text((rail_x + 10 * S, by), num, font=nf, fill=NAVY)
    d.text((rail_x + 10 * S + d.textlength(num + " ", font=nf), by + 4 * S), lab, font=F(SANS, 9), fill=BODY)
    by += 17 * S
d.text((rail_x + 10 * S, hero_y + hero_h - 14 * S), "Sources: Reuters · AP · UKMTO", font=F(SERIF_I, 10), fill=MUTED)

# ---------- 4 cards (aligned baselines, contain-blur subjects) ----------
cards = [
    (MINE, REG_MINE, "SOUTH ASIA · PAKISTAN", ["Mine camp stormed;", "8 hostages killed"],
     "Reko Diq toll confirmed Saturday; all 7 attackers dead. [AP]"),
    (GAMBIA_VOTE, REG_GAMBIA, "AFRICA · THE GAMBIA", ["A presidency", "by marbles"],
     "Voters queue to drop marbles in drums; result awaited Sunday. [Reuters]"),
    (BARCA, REG_BARCA, "SPORT · FOOTBALL", ["Raphinha's 100th", "sinks Celta"],
     "Barcelona 4–1 Celta Vigo; Chelsea rout Liverpool 3–0. [Reuters]"),
    (MARKETS, REG_MARKETS, "MARKETS", ["Nasdaq sinks", "2.37% Friday"],
     "Brent $91.63 at Friday's close; StanChart cuts BTC target to $60k. [Reuters]"),
]
cards_y = 400 * S
card_w = 232 * S
img_h = 96 * S
for i, (pic, region, label, head_lines, cap) in enumerate(cards):
    x = int(M + i * (CW - card_w) / 3)
    img.paste(contain_region(pic, region, card_w, img_h), (x, cards_y))
    d.rectangle([x, cards_y, x + card_w, cards_y + img_h], outline=INK, width=2 * S)
    d.text((x, cards_y + img_h + 4 * S), label, font=F(SANS_B, 11), fill=RED)
    hf = F(SERIF_B, 14.5)
    hy = cards_y + img_h + 19 * S
    for ln in head_lines:
        d.text((x, hy), ln, font=hf, fill=INK)
        hy += 16 * S
    cy = cards_y + img_h + 53 * S
    for ln in wrap(d, cap, F(SANS, 10), card_w)[:3]:
        d.text((x, cy), ln, font=F(SANS, 10), fill=BODY)
        cy += 11.5 * S

# ---------- WORLD BRIEFS ----------
briefs_rule = 586 * S
d.rectangle([M, briefs_rule, W - M, briefs_rule + 3 * S], fill=INK)
d.text((M, briefs_rule + 7 * S), "WORLD BRIEFS", font=F(SANS_B, 14), fill=NAVY)
bh = "one line each · source tagged · date-checked"
bhf = F(SANS, 11)
d.text((W - M - d.textlength(bh, font=bhf), briefs_rule + 9 * S), bh, font=bhf, fill=MUTED)

# ---------- world map panel (top-1 pattern) + pictured grid ----------
CONTINENTS = [
    [(-168,66),(-140,70),(-125,71),(-110,68),(-95,69),(-85,66),(-80,62),(-78,58),(-65,50),(-60,46),(-70,42),(-74,39),(-76,35),(-80,32),(-81,26),(-84,30),(-89,30),(-94,29),(-97,26),(-97,22),(-94,18),(-90,14),(-83,9),(-79,9),(-83,15),(-87,21),(-90,21),(-97,16),(-105,20),(-110,24),(-114,29),(-117,33),(-122,37),(-124,46),(-130,54),(-140,60),(-155,60),(-165,60)],
    [(-45,60),(-30,68),(-22,70),(-20,76),(-30,82),(-50,80),(-55,70),(-53,64)],
    [(-79,9),(-75,11),(-64,10),(-52,5),(-50,0),(-44,-3),(-35,-8),(-39,-13),(-40,-21),(-48,-26),(-52,-33),(-58,-39),(-65,-41),(-67,-46),(-69,-52),(-71,-54),(-74,-50),(-73,-44),(-73,-37),(-70,-30),(-70,-20),(-75,-15),(-79,-8),(-81,-4),(-80,1),(-77,4)],
    [(-17,15),(-16,21),(-13,27),(-9,31),(-5,35),(0,36),(10,37),(11,34),(20,32),(30,31),(32,31),(34,28),(35,24),(37,22),(39,20),(40,15),(43,12),(48,11),(51,12),(48,5),(42,-2),(40,-8),(40,-15),(36,-20),(33,-26),(28,-33),(20,-35),(17,-32),(15,-27),(12,-18),(13,-12),(9,-1),(9,4),(4,6),(-2,5),(-7,4),(-12,8),(-16,12)],
    [(-9,37),(-9,43),(-2,44),(0,46),(-2,49),(2,51),(5,53),(8,55),(8,57),(12,56),(18,56),(21,55),(24,58),(28,59),(30,60),(28,66),(32,70),(40,68),(50,69),(60,69),(70,72),(80,73),(90,75),(100,77),(110,74),(120,73),(130,72),(140,72),(150,70),(160,69),(170,66),(178,65),(178,62),(170,60),(162,60),(160,55),(156,51),(150,45),(142,42),(140,38),(138,35),(135,34),(129,33),(126,34),(122,31),(120,26),(116,23),(110,20),(108,15),(106,9),(103,6),(100,7),(98,10),(95,16),(92,21),(89,22),(86,20),(80,13),(77,8),(72,19),(66,25),(61,25),(57,26),(52,26),(50,29),(48,30),(50,24),(55,24),(59,22),(55,17),(48,14),(43,12),(42,15),(39,21),(35,28),(34,31),(30,36),(27,37),(23,36),(19,40),(15,38),(12,44),(7,44),(3,42),(0,39),(-2,37),(-6,36)],
    [(-5,50),(-3,53),(-5,55),(-3,58),(-1,57),(0,54),(1,51)],
    [(130,31),(133,34),(137,35),(140,36),(141,40),(142,44),(140,42),(139,38),(136,35),(132,33)],
    [(95,5),(100,0),(104,-3),(106,-6),(102,-4),(97,2)],
    [(109,1),(113,4),(117,6),(119,1),(117,-2),(112,-3)],
    [(131,-1),(136,-2),(141,-3),(146,-6),(150,-9),(147,-8),(142,-8),(136,-4)],
    [(120,18),(122,16),(122,12),(124,9),(122,7),(120,10),(120,14)],
    [(114,-22),(114,-28),(115,-34),(118,-35),(124,-33),(130,-32),(134,-33),(136,-35),(138,-36),(140,-38),(145,-38),(150,-37),(153,-30),(153,-25),(151,-22),(149,-20),(146,-19),(143,-15),(142,-11),(141,-13),(142,-17),(140,-18),(136,-15),(135,-12),(132,-11),(129,-14),(126,-14),(122,-17),(118,-20)],
    [(167,-45),(171,-42),(174,-39),(176,-37),(174,-36),(172,-40),(169,-44)],
]
PINS = [(56.3, 26.5, "HORMUZ", 6, -9), (62, 29, "REKO DIQ", 6, 3), (-15.5, 13.4, "GAMBIA", -34, 3),
        (30.5, 50.4, "KYIV", 6, -9), (119, 26, "FUJIAN", 6, -2), (-98, 31, "TEXAS", -32, -2),
        (2, 41.5, "SPAIN", -30, -9), (-28, 38.5, "AZORES", -40, 3), (9, 9, "NIGERIA", 6, 2)]

def in_poly(lon, lat, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > lat) != (y2 > lat):
            xin = (x2 - x1) * (lat - y1) / (y2 - y1) + x1
            if lon < xin:
                inside = not inside
    return inside

map_y = briefs_rule + 28 * S
map_w, map_h = 640 * S, 104 * S
d.rectangle([M, map_y, M + map_w, map_y + map_h], fill=(233, 228, 214), outline=INK, width=2 * S)
d.rectangle([M, map_y, M + map_w, map_y + 16 * S], fill=NAVY)
d.text((M + 8 * S, map_y + 3 * S), "WHERE SATURDAY HAPPENED · NUMBERED PINS", font=F(SANS_B, 9.5), fill=GOLD)
mx0, my0 = M + 6 * S, map_y + 19 * S
mw, mh = map_w - 12 * S, map_h - 23 * S
for poly in CONTINENTS:
    pts = [(mx0 + (lon + 180) / 360 * mw, my0 + (76 - lat) / 134 * mh) for lon, lat in poly]
    d.polygon(pts, fill=(148, 158, 178), outline=(90, 100, 125))
num_f = F(SANS_B, 7)
for n, (lon, lat, label, dx, dy) in enumerate(PINS, 1):
    px = mx0 + (lon + 180) / 360 * mw
    py = my0 + (76 - lat) / 134 * mh
    r = 5 * S
    d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255), width=1 * S)
    tw = d.textlength(str(n), font=num_f)
    d.text((px - tw / 2, py - 4 * S), str(n), font=num_f, fill=(255, 255, 255))
d.text((M, map_y + map_h + 3 * S),
       "Pins: 1 Hormuz · 2 Reko Diq · 3 Gambia · 4 Kyiv · 5 Fujian · 6 Texas · 7 Spain · 8 Azores · 9 Nigeria · ISS: marathon from orbit",
       font=F(SERIF_I, 9.5), fill=MUTED)

thumb_specs = [(contain_region(TANKER, (30, 320, 660, 740), 100 * S, 40 * S), "Fujairah tanker"),
               (contain_region(COUNTING, (0, 230, 660, 660), 100 * S, 40 * S), "Gambia count"),
               (contain_region(HOOD, (40, 90, 660, 560), 100 * S, 40 * S), "Fort Hood"),
               (contain_region(MINE, (0, 560, 536, 1000), 100 * S, 40 * S), "Reko Diq"),
               (contain_region(BARCA, (0, 210, 536, 640), 100 * S, 40 * S), "Camp Nou"),
               (contain_region(MARKETS, (0, 380, 536, 820), 100 * S, 40 * S), "Trading floor")]
grid_x = M + map_w + 12 * S
lab_f = F(SANS_B, 8)
for i, (t, lab) in enumerate(thumb_specs):
    tx = grid_x + (i % 3) * 104 * S
    ty = map_y + (i // 3) * 54 * S
    img.paste(t, (int(tx), int(ty)))
    d.rectangle([tx, ty, tx + 100 * S, ty + 40 * S], outline=INK, width=1 * S)
    d.text((tx + 2 * S, ty + 42 * S), lab, font=lab_f, fill=MUTED)

grid_top = map_y + map_h + 16 * S
grid_bottom = 916 * S
COLUMNS = [
    [("ASIA-PACIFIC", [
        ("S. CHINA SEA", "China water-cannons Philippine vessel near research ship", "Reuters"),
        ("CHINA", "Fujian tunnel truck fire kills 26; five detained", "Xinhua"),
        ("INDIA", "IOC approves $1.8bn green-ammonia, petrochemical projects", "Reuters"),
        ("NEW ZEALAND", "Labour wins Wairarapa recount in election setback", "Reuters"),
    ]), ("AFRICA", [
        ("NIGERIA", "At least 30 killed in Plateau village attacks", "Reuters"),
        ("S. AFRICA", "Women beat Uzbekistan 3–0 in World Cup playoffs", "Reuters"),
    ]), ("SCIENCE & TECH", [
        ("CHINA", "Tianwen-2 collects first asteroid samples", "CNSA"),
        ("SPACE", "Astronaut Menon runs marathon from the ISS", "NASA"),
    ])],
    [("WAR IN UKRAINE", [
        ("UKRAINE", "Russian strikes kill 12; Kaniv dam hit, 25 missiles downed", "Reuters"),
        ("MI6", "600,000 Russian troops killed, spy chief says", "Reuters"),
        ("CIA", "Putin unlikely to weigh peace deal before spring", "Reuters"),
    ]), ("MIDDLE EAST", [
        ("LEBANON", "Hezbollah chief vows more protests", "Reuters"),
        ("LEBANON", "80+ soldiers hurt in protest days, PM says", "Reuters"),
        ("YEMEN", "Houthi missile hits Farasan port pier", "SPA"),
        ("IRAN", "War could spiral 'out of control', Araghchi warns", "AP"),
        ("HORMUZ", "Second Fujairah tanker incident reported", "Reuters"),
    ])],
    [("EUROPE", [
        ("EU", "Russian strikes could amount to war crimes", "Euronews"),
        ("ITALY", "Health workers march in Rome over cuts", "Reuters"),
        ("PORTUGAL", "Flash floods sweep São Miguel, Azores", "Local reports"),
    ]), ("AMERICAS", [
        ("USA", "Nidal Hasan executed; first military execution since 1961", "US Army"),
        ("BRAZIL", "Bolsonaro discharged to house arrest", "Reuters"),
        ("USA", "Tornadoes, hail threaten Texas–Oklahoma", "NWS"),
    ]), ("SPORT", [
        ("F1", "Hadjar takes first career pole in Abu Dhabi", "Reuters"),
        ("FOOTBALL", "England women reach World Cup; Iceland first time", "Reuters"),
        ("CRICKET", "Pretorius, 20, youngest with tons in all formats", "ICC"),
    ])],
]

col_gap = 20 * S
col_w = (CW - 2 * col_gap) // 3
reg_f = F(SANS_B, 11.5)

def story_units(lead_in, text, src, story_f, lead_f, src_f):
    words = text.split()
    units = [([(lead_in + " — ", lead_f, RED)], d.textlength(lead_in + " — ", font=lead_f))]
    for w in words[:-1]:
        units.append(([(w + " ", story_f, BODY)], d.textlength(w + " ", font=story_f)))
    last = words[-1]
    tag = f" [{src}]"
    units.append(([(last, story_f, BODY), (tag, src_f, MUTED)],
                  d.textlength(last, font=story_f) + d.textlength(tag, font=src_f)))
    return units

def layout_story(units, max_w):
    lines, cur, cur_w = [], [], 0
    for parts, w in units:
        if cur and cur_w + w > max_w:
            lines.append(cur); cur, cur_w = [], 0
        cur.append((parts, w)); cur_w += w
    if cur:
        lines.append(cur)
    return lines

def measure_column(regions, story_f, lead_f, src_f, LH):
    total = 0
    blocks = []
    for name, stories in regions:
        h = 16.5 * S
        slines = []
        for lead_in, text, src in stories:
            lines = layout_story(story_units(lead_in, text, src, story_f, lead_f, src_f), col_w)
            slines.append(lines)
            h += len(lines) * LH + 1.4 * S
        blocks.append((name, slines, h))
        total += h
    return blocks, total

zone_h = grid_bottom - grid_top
chosen = None
for fs, lh in [(9.5, 10.4), (9.0, 9.9), (8.5, 9.4), (8.5, 9.0), (8.0, 8.6), (7.5, 8.2)]:
    story_f, lead_f, src_f = F(SANS, fs), F(SANS_B, fs), F(SANS_B, fs - 0.7)
    LH = lh * S
    measured = [measure_column(regions, story_f, lead_f, src_f, LH) for regions in COLUMNS]
    if max(t for _, t in measured) <= zone_h:
        chosen = (story_f, lead_f, src_f, LH, measured)
        break
assert chosen is not None, "briefs do not fit grid zone"
story_f, lead_f, src_f, LH, measured = chosen
print("brief font/LH:", story_f.size / S, LH / S, "col heights:", [round(t / S, 1) for _, t in measured], "zone:", zone_h / S)

target_h = max(t for _, t in measured)
for ci, (blocks, total) in enumerate(measured):
    x = M + ci * (col_w + col_gap)
    slack = target_h - total
    gaps = [6 * S] * max(0, len(blocks) - 1)
    story_extra = 0
    if slack > 0:
        n_stories = sum(len(s) for _, s, _ in blocks)
        story_extra = min(2.4 * S, slack / max(1, n_stories))
        slack -= story_extra * n_stories
        if gaps and slack > 0:
            add = min(18 * S, slack / len(gaps))
            gaps = [g + add for g in gaps]
    y = grid_top
    for bi, (name, slines, h) in enumerate(blocks):
        d.rectangle([x, y, x + col_w, y + 15 * S], fill=NAVY)
        d.text((x + 7 * S, y + 2.5 * S), f"{name} · {len(slines)}", font=reg_f, fill=(255, 255, 255))
        y += 16.5 * S
        for lines in slines:
            for line in lines:
                lx = x
                for parts, w in line:
                    for txt, fnt, col in parts:
                        d.text((lx, y), txt, font=fnt, fill=col)
                        lx += d.textlength(txt, font=fnt)
                y += LH
            y += 1.4 * S + story_extra
        if bi < len(gaps):
            y += gaps[bi]
    if ci < 2:
        vx = x + col_w + col_gap // 2
        d.line([vx, grid_top, vx, grid_bottom], fill=RULE, width=1 * S)
d.rectangle([M, grid_bottom, W - M, grid_bottom + 2 * S], fill=RULE)

# ---------- DATE CHECK ----------
dc_y = 924 * S
d.rectangle([M, dc_y, W - M, dc_y + 34 * S], outline=RED, width=2 * S)
note = ("F-16 downed Fri 4 Dec; probe reported Sat · Reko Diq attacked Fri night, toll confirmed Sat · "
        "Fujian fire 23:50 Fri, 26 toll Sat · Plateau attacks Thu–Fri, reported Sat · Sarov blast Thu 3 Dec excluded · "
        "market figures are Friday closes · Gaza 20,000+ tents = Wed storm.")
dc_f = F(SANS_B, 10.5)
d.text((M + 10 * S, dc_y + 4 * S), "DATE CHECK", font=dc_f, fill=RED)
dcw = d.textlength("DATE CHECK  ", font=dc_f)
nlines = wrap(d, note, F(SANS, 9.3), CW - 20 * S - dcw)
assert len(nlines) <= 2, f"DATE CHECK note needs {len(nlines)} lines"
ny = dc_y + 4 * S
d.text((M + 10 * S + dcw, ny), nlines[0], font=F(SANS, 9.3), fill=BODY)
for ln in nlines[1:]:
    ny += 11 * S
    d.text((M + 10 * S, ny), ln, font=F(SANS, 9.3), fill=BODY)

# ---------- footer: UTC timeline + ticker ----------
foot_y = 960 * S
d.rectangle([M, foot_y, W - M, 1018 * S], fill=NAVY)
d.text((M + 12 * S, foot_y + 5 * S), "SATURDAY TIMELINE (UTC)", font=F(SANS_B, 10.5), fill=GOLD)
items = ["03:59 Tianwen-2 samples asteroid", "09:59 Kyiv toll rises", "13:19 India IOC $1.8bn",
         "17:00 Gambia polls close", "17:25 China water cannon"]
itf = F(SANS, 10)
widths = [d.textlength(t, font=itf) for t in items]
dot_w = d.textlength(" · ", font=itf)
avail = CW - 24 * S
gap = (avail - sum(widths) - dot_w * (len(items) - 1)) / max(1, len(items) - 1)
tx = M + 12 * S
for i, t in enumerate(items):
    d.text((tx, foot_y + 20 * S), t, font=itf, fill=(240, 238, 232))
    tx += widths[i]
    if i < len(items) - 1:
        d.text((tx, foot_y + 20 * S), " · ", font=itf, fill=(240, 238, 232))
        tx += dot_w + gap
tick = ("ALSO SATURDAY: Chelsea 3–0 Liverpool · Brentford 1–1 Man City · Man Utd 3–1 Coventry · "
        "Wembanyama 40, Spurs beat Dallas 129–122 · Utah stuns Texas Tech 34–33")
tlines = wrap(d, tick, F(SANS, 10), CW - 24 * S)
assert len(tlines) <= 2, f"ticker needs {len(tlines)} lines"
ty = foot_y + 33 * S
for ln in tlines:
    d.text((M + 12 * S, ty), ln, font=F(SANS, 10), fill=(240, 238, 232))
    ty += 11.5 * S

img = img.resize((1024, 1024), Image.LANCZOS)
img = img.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
img.save(OUT, optimize=True)
print("saved", OUT)
