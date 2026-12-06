#!/usr/bin/env python3
"""News 5 Dec v6 — square 1024x1024 rebuild of v5.1 content (harness gate:
dimensions <=1024x1024, bytes <=1048576). Same stories/facts/lead as v5.1:
Ukraine 12 dead lead, Fort Hood secondary, 29 numbered stories, certainty
tags, stat strip, coastline pin map, DATE CHECK. Own layout code."""
from PIL import Image, ImageDraw, ImageFont, ImageChops
import os, sys
sys.path.insert(0, os.path.expanduser("~/workspace/makefun/news-image-20261205"))
from v51_data import (north_america, greenland, south_america, africa, madagascar,
                      eurasia, australia, islands, cols)

BASE = os.path.expanduser("~/workspace/makefun/news-image-20261205")
W = H = 1024
M = 22
CW = W - 2 * M

PAPER = (247, 242, 231); INK = (26, 24, 20); NAVY = (16, 47, 79); NAVY2 = (23, 68, 110)
RED = (176, 42, 30); GOLD = (201, 138, 27); MUTED = (90, 83, 72); LIGHT = (255, 252, 244)
RULE = (60, 54, 44); SEA = (214, 226, 232); LAND = (216, 199, 158); LAND_E = (150, 128, 84)
MATTE = (238, 232, 218); PALE = (200, 214, 228)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
SERIF_B = "DejaVuSerif-Bold.ttf"; SANS = "DejaVuSans.ttf"; SANS_B = "DejaVuSans-Bold.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def tw(text, font):
    b = d.textbbox((0, 0), text, font=font); return b[2] - b[0]

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w_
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

def chip(x, y, num, r=10):
    d.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=LIGHT, width=1)
    f = F(SANS_B, 11 if num < 10 else 9)
    t = str(num)
    d.text((x - tw(t, f) // 2, y - 6), t, font=f, fill=LIGHT)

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
    x0, y0, x1, y1 = box; bw, bh = x1 - x0, y1 - y0
    d.rectangle(box, fill=bg)
    s = min(bw / im.width, bh / im.height)
    nw, nh = max(1, int(im.width * s)), max(1, int(im.height * s))
    r = im.resize((nw, nh), Image.LANCZOS)
    img.paste(r, (x0 + (bw - nw) // 2, y0 + (bh - nh) // 2))
    d.rectangle(box, outline=border, width=1)

def place_cover(im, box, bg=MATTE, border=RULE, cy_frac=0.5):
    x0, y0, x1, y1 = box; bw, bh = x1 - x0, y1 - y0
    d.rectangle(box, fill=bg)
    s = max(bw / im.width, bh / im.height)
    nw, nh = max(1, int(im.width * s)), max(1, int(im.height * s))
    r = im.resize((nw, nh), Image.LANCZOS)
    ox = (nw - bw) // 2
    oy = max(0, min(nh - bh, int((nh - bh) * cy_frac)))
    img.paste(r.crop((ox, oy, ox + bw, oy + bh)), (x0, y0))
    d.rectangle(box, outline=border, width=1)

def panel(im, idx, n=4, inset=10):
    pw = im.width // n
    return im.crop((idx * pw + inset, inset, (idx + 1) * pw - inset, im.height - inset))

hero = trim_paint(Image.open(f"{BASE}/assets-v5/media-generation-v5-hero-ukraine-kaniv2-0-c9aa5db6-c912-4cdb-8926-8d8173b6108f.png"))
hormuz = trim_paint(Image.open(f"{BASE}/assets-v5/media-generation-v5-hormuz-tanker-0-4694d5ec-c273-477a-8f91-35a57065f97e.png"))
barca = trim_paint(Image.open(f"{BASE}/assets-v5/media-generation-v5-barca-celebration-0-c6889524-81d2-4077-8a69-fe9c1b99af62.png"))
mine = trim_paint(Image.open(f"{BASE}/assets-fix/media-generation-dec5fix-mine-card-0-3af60e79-f0e0-4e66-a788-39b8fc4bbb2c.webp"), thresh=12, inset=0)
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
y = 8
d.text((M, y), "THE SATURDAY LEDGER", font=F(SERIF_B, 34), fill=INK)
d.text((M, y + 38), "WORLD NEWS IN ONE PAGE", font=F(SANS_B, 11), fill=RED)
block(M + 560, y + 2, "29 dated stories · 6 continents · map · date check", F(SANS_B, 12), INK, 416, 15, align="right")
block(M + 560, y + 22, "SATURDAY · 5 DECEMBER 2026", F(SANS_B, 12), INK, 416, 15, align="right")
hline(y + 54, wdt=2); hline(y + 58, color=RED, wdt=1)

# ---------- headline ----------
y = 64
f_h = F(SERIF_B, 31)
d.text((M, y), "12 DEAD", font=f_h, fill=RED)
d.text((M + tw("12 DEAD ", f_h), y), "AS MISSILES HIT UKRAINE", font=f_h, fill=INK)
block(M, y + 38, "Kaniv dam struck as 25 cruise missiles and 123 drones sweep in overnight — Ukraine says every cruise missile was intercepted  [Reuters · officials]",
      F(SANS, 13), INK, CW, 16, limit=138)

# ---------- lead row ----------
LY = 140
place_contain(hero, (M, LY, M + 566, LY + 204))
chip(M + 16, LY + 16, 1)
block(M, LY + 206, "Kaniv dam on the Dnipro at dawn as missile trails cross the sky and smoke rises over the town. Illustration.",
      F(SANS, 10), MUTED, 566, 12, limit=LY + 230)

RX = M + 578; RW = W - M - RX
d.rectangle([RX, LY, RX + RW, LY + 128], fill=NAVY)
d.text((RX + 10, LY + 6), "THE LEAD · SATURDAY", font=F(SANS_B, 11), fill=GOLD)
d.text((RX + 10, LY + 20), "12", font=F(SERIF_B, 44), fill=LIGHT)
block(RX + 72, LY + 28, "killed in Russian strikes on Ukraine", F(SANS_B, 12), LIGHT, RW - 82, 15)
bullets = ["25 cruise missiles + 123 drones launched",
           "Ukraine says all 25 cruise missiles downed",
           "92 drones intercepted; impacts in 36 places",
           "Kaniv dam closed to traffic"]
by = LY + 64
for b in bullets:
    d.rectangle([RX + 10, by + 4, RX + 15, by + 9], fill=RED)
    by = block(RX + 20, by, b, F(SANS, 9), LIGHT, RW - 30, 11, limit=LY + 112) + 1
block(RX + 10, LY + 114, "Toll CONFIRMED · interceptions: Ukraine says", F(SANS_B, 9), GOLD, RW - 20, 11, limit=LY + 126)

FY = LY + 134
d.rectangle([RX, FY, RX + RW, LY + 230], fill=LIGHT, outline=RULE, width=1)
place_contain(forthood, (RX + 6, FY + 6, RX + 96, LY + 224), bg=MATTE)
chip(RX + 17, FY + 17, 2, r=9)
tx = RX + 102
block(tx, FY + 6, "USA · FORT HOOD", F(SANS_B, 10), RED, RW - 108, 12)
ty = block(tx, FY + 19, "First military execution since 1961", F(SERIF_B, 13), INK, RW - 108, 16, limit=FY + 54)
block(tx, ty + 2, "Nidal Hasan executed by firing squad at 19:17 UTC — first U.S. military execution since 1961, first by firing squad since 1945. Supreme Court rejected a stay minutes before. [U.S. Army · CNN]",
      F(SANS, 9), INK, RW - 108, 11, limit=LY + 228)

# ---------- stat strip ----------
SY = 376
d.rectangle([M, SY, W - M, SY + 44], fill=NAVY)
d.text((M + 8, SY + 3), "SATURDAY IN NUMBERS", font=F(SANS_B, 9), fill=GOLD)
stats = [("12", "killed in Ukraine strikes"), ("30+", "killed in Plateau attacks"),
         ("26", "dead in Fujian tunnel fire"), ("1.15M", "Gambia voters · marble ballots"),
         ("19:17", "UTC · Fort Hood execution")]
sw = CW // 5
for i, (n, lab) in enumerate(stats):
    cx = M + i * sw + 8
    d.text((cx, SY + 14), n, font=F(SERIF_B, 20), fill=LIGHT)
    block(cx, SY + 34, lab, F(SANS, 8), PALE, sw - 12, 9, limit=SY + 43)
    if i: d.line([(M + i * sw, SY + 14), (M + i * sw, SY + 40)], fill=NAVY2, width=1)

# ---------- cards ----------
CY = 420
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
cardw = (CW - 3 * 10) // 4
for i, (num, im, kick, head, summ, tag) in enumerate(cards):
    x = M + i * (cardw + 10)
    place_contain(im, (x, CY, x + cardw, CY + 78))
    chip(x + 13, CY + 13, num, r=9)
    yy = block(x, CY + 81, kick, F(SANS_B, 9), RED, cardw, 11)
    yy = block(x, yy + 1, head, F(SERIF_B, 12), INK, cardw, 14, limit=CY + 122)
    yy = block(x, yy + 1, summ, F(SANS, 9), INK, cardw, 11, limit=CY + 166)
    d.rectangle([x, yy + 1, x + tw(tag, F(SANS_B, 8)) + 8, yy + 13], fill=MATTE, outline=GOLD, width=1)
    d.text((x + 4, yy + 2), tag, font=F(SANS_B, 8), fill=NAVY)

# ---------- map + filmstrip ----------
MY = 594
MAPW, MAPH = 606, 146
d.rectangle([M, MY, M + MAPW, MY + MAPH], fill=SEA, outline=RULE, width=1)
d.rectangle([M, MY, M + MAPW, MY + 16], fill=NAVY)
d.text((M + 7, MY + 2), "WHERE SATURDAY HAPPENED · NUMBERED PINS", font=F(SANS_B, 10), fill=LIGHT)

SCALE = MAPW / 372
OX = M + (MAPW - 360 * SCALE) / 2
OY = MY + 17
def proj(lon, lat):
    return OX + (lon + 180) * SCALE, OY + (83 - lat) * SCALE * 0.62

for glon in range(-150, 180, 30):
    x1, y1 = proj(glon, 83); x2, y2 = proj(glon, -60)
    d.line([(x1, y1), (x2, y2)], fill=(198, 212, 222), width=1)
for glat in range(-60, 90, 30):
    x1, y1 = proj(-180, glat); x2, y2 = proj(180, glat)
    d.line([(x1, y1), (x2, y2)], fill=(198, 212, 222), width=1)

for poly in [north_america, greenland, south_america, africa, madagascar, eurasia, australia] + islands:
    pts = [proj(lon, lat) for lon, lat in poly]
    d.polygon([(x + 1, y + 1) for x, y in pts], fill=(188, 172, 128))
    d.polygon(pts, fill=LAND, outline=LAND_E)
d.rectangle([M, MY, M + MAPW, MY + MAPH], outline=RULE, width=1)

pins = [(1,31.5,49.8,0,0),(2,-97.8,31.1,0,0),(3,61.6,29.1,-14,-16),(4,-16.6,13.5,-4,3),(5,56.3,25.1,20,-13),
        (6,2.2,41.4,-12,-3),(7,115,12,14,9),(8,118,26,-5,-13),(9,77.1,28.6,15,-11),(12,8.9,9.2,3,4),
        (15,-28,38.5,0,0),(22,-47.9,-15.8,0,0),(26,54.4,24.4,-20,12)]
centers = []
for num, lon, lat, dx, dy in pins:
    x, y = proj(lon, lat)
    cx, cy = int(x + dx), int(y + dy)
    centers.append((num, cx, cy))
    if dx or dy:
        d.line([(x, y), (cx, cy)], fill=RED, width=1)
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=RED, outline=LIGHT, width=1)
for i in range(len(centers)):
    for j in range(i + 1, len(centers)):
        n1, x1, y1 = centers[i]; n2, x2, y2 = centers[j]
        dist = ((x1 - x2) ** 2 + (y1 - y2) ** 2) ** 0.5
        assert dist >= 20, f"pin separation {n1}-{n2}: {dist:.1f}px < 20"
for num, cx, cy in centers:
    chip(cx, cy, num, r=8)

block(M, MY + MAPH + 3, "Pins: 1 Kaniv · 2 Fort Hood · 3 Reko Diq · 4 Gambia · 5 Fujairah · 6 Barcelona · 7 S. China Sea · 8 Fujian · 9 Delhi · 12 Plateau · 15 Azores · 22 Brasília · 26 Abu Dhabi",
      F(SANS, 9), MUTED, MAPW, 11, limit=MY + MAPH + 25)

FX = M + MAPW + 12
FW = W - M - FX
d.text((FX, MY), "SATURDAY IN PICTURES", font=F(SANS_B, 10), fill=NAVY)
thumbs = [(hero, "1 · Kaniv dam", "cover"), (gcount, "4 · Gambia count", "cover"), (rekoth, "3 · Reko Diq", "cover"),
          (hormuz, "5 · Fujairah tanker", "cover"), (barca, "6 · Barça win", "cover"), (fujian, "8 · Fujian tunnel", "cover"),
          (mine, "3 · Mine camp", "cover"), (forthood, "2 · Fort Hood", "contain"), (trading, "29 · Trading floor", "contain")]
tw_ = (FW - 16) // 3
for i, (im, cap, mode) in enumerate(thumbs):
    cx = FX + (i % 3) * (tw_ + 8)
    cy = MY + 14 + (i // 3) * 54
    if mode == "cover": place_cover(im, (cx, cy, cx + tw_, cy + 42))
    else: place_contain(im, (cx, cy, cx + tw_, cy + 42), bg=MATTE)
    block(cx, cy + 43, cap, F(SANS_B, 8), MUTED, tw_, 10, limit=cy + 54)

# ---------- briefs ----------
BY = 766
d.text((M, BY), "WORLD BRIEFS", font=F(SERIF_B, 17), fill=INK)
block(M + 168, BY + 4, "CERTAINTY TAGS — CONFIRMED: verified outcome · OFFICIALS: authority statement · CLAIM: one side's claim · REPORTED: single-source report",
      F(SANS, 9), MUTED, CW - 168, 11, limit=BY + 16)
hline(BY + 20, wdt=1)

TAGC = {"CONFIRMED": (30, 110, 60), "OFFICIALS": NAVY2, "CLAIM": RED, "REPORTED": (150, 100, 20)}
colw = (CW - 2 * 16) // 3
BRIEF_LIMIT = 974
for ci, col in enumerate(cols):
    x = M + ci * (colw + 16)
    y = BY + 24
    for region, items in col:
        d.rectangle([x, y, x + colw, y + 12], fill=NAVY)
        d.text((x + 5, y + 1), region, font=F(SANS_B, 9), fill=LIGHT)
        y += 13
        for num, place, text, tag in items:
            chip(x + 8, y + 5, num, r=7)
            f1, f2, tf = F(SANS_B, 8), F(SANS, 8), F(SANS_B, 7)
            head = f"{place} — "
            lines = wrap(head + text, f2, colw - 20)
            d.text((x + 19, y), head, font=f1, fill=RED)
            first_rest = lines[0][len(head):] if lines[0].startswith(head) else lines[0]
            d.text((x + 19 + tw(head, f1), y), first_rest, font=f2, fill=INK)
            yy = y + 9
            for ln in lines[1:]:
                d.text((x + 19, yy), ln, font=f2, fill=INK); yy += 9
            last_w = tw(head, f1) + tw(first_rest, f2) if len(lines) == 1 else tw(lines[-1], f2)
            tagx = x + 19 + last_w + 5
            if tagx + tw(tag, tf) <= x + colw:
                d.text((tagx, yy - 8), tag, font=tf, fill=TAGC[tag])
            else:
                d.text((x + 19, yy), tag, font=tf, fill=TAGC[tag]); yy += 8
            y = yy + 1
            assert y <= BRIEF_LIMIT, f"brief overflow col {ci} item {num}: y={y}"
        y += 2

# ---------- date check + footer ----------
DY = 978
d.rectangle([M, DY, W - M, DY + 21], fill=(250, 244, 230), outline=RED, width=1)
block(M + 7, DY + 2, "DATE CHECK — F-16 downed Fri 4 Dec, probe open · Reko Diq attacked Fri night, toll confirmed Sat · Fujian fire ~midnight Fri–Sat · Plateau attacks Thu–Fri, toll reported Sat · EU €1.79bn paid Fri · SpiceJet halt announced Fri, began Sat · Market figures are Friday closes · Gaza Wednesday-storm tolls excluded",
      F(SANS, 8), INK, CW - 14, 9, limit=DY + 20)

FY2 = 1000
d.rectangle([M, FY2, W - M, H - 2], fill=NAVY)
block(M + 8, FY2 + 1, "TIMELINE (UTC) — Overnight: 25 missiles + 123 drones over Ukraine · 03:59 Tianwen-2 samples asteroid · 17:00 Gambia polls close · 19:17 Hasan executed",
      F(SANS_B, 8), LIGHT, CW - 16, 9, limit=FY2 + 11)
block(M + 8, FY2 + 10, "ALSO SATURDAY — Chelsea 3–0 Liverpool · Brentford 1–1 Man City · Man Utd 3–1 Coventry · Spurs 129–122 Dallas · Utah 34–33 Texas Tech",
      F(SANS, 8), PALE, CW - 16, 9, limit=H - 3)

# quantize to fit byte gate, keep full resolution
q = img.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
q.save(f"{BASE}/entry-v6.png", optimize=True)
import os as _os
print("saved entry-v6.png", q.size, _os.path.getsize(f"{BASE}/entry-v6.png"))
img.resize((300, 300), Image.LANCZOS).save(f"{BASE}/qc-v6-judging-300.png")
print("saved judging preview")
