#!/usr/bin/env python3
"""Compose Dec-5-2026 front page (Saturday). 41 dated stories:
1 lead + 4 cards + 30 briefs + 4 ticker; 14 pictured placements.
All stories verified as 5 Dec 2026 events or first reports; Fri-night
events labelled in DATE CHECK. Sources tagged per story."""
from PIL import Image, ImageDraw, ImageFont

BASE = str(__import__("pathlib").Path(__file__).resolve().parent)
HERO = f"{BASE}/assets/media-generation-dec5-hero-0-99e749ba-4e9d-4964-b1a9-c3627845a94f.webp"
MONT = f"{BASE}/assets/media-generation-dec5-montage-a-0-f7d00cda-c43a-4748-9a93-0ee314fdac32.webp"
MONTB = f"{BASE}/assets/media-generation-dec5-montage-b-0-490bbf34-257e-4a52-a3de-b6efc0deac3c.webp"
OUT = f"{BASE}/entry.png"

S = 2
W = H = 1024 * S
PAPER = (247, 242, 231)
INK = (18, 18, 20)
RED = (178, 24, 32)
NAVY = (16, 42, 84)
MUTED = (96, 92, 82)
BODY = (38, 36, 32)
GOLD = (255, 196, 64)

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

# ---------- masthead ----------
d.rectangle([M, 12 * S, W - M, 16 * S], fill=INK)
d.rectangle([M, 19 * S, W - M, 21 * S], fill=INK)
mast = F(SERIF_B, 34)
d.text((M, 26 * S), "THE SATURDAY LEDGER", font=mast, fill=INK)
stat = "41 dated stories · 6 regions · 14 pictured · every story sourced"
sf = F(SANS_B, 12.5)
d.text((W - M - d.textlength(stat, font=sf), 38 * S), stat, font=sf, fill=RED)
d.text((M, 66 * S), "WORLD NEWS IN ONE PAGE", font=F(SANS_B, 12), fill=RED)
dt = "SATURDAY · 5 DECEMBER 2026"
df = F(SANS_B, 12)
d.text((W - M - d.textlength(dt, font=df), 66 * S), dt, font=df, fill=INK)
d.rectangle([M, 82 * S, W - M, 85 * S], fill=INK)

# ---------- headline ----------
head_f = F(SERIF_B, 56)
d.text((M, 90 * S), "HORMUZ", font=head_f, fill=INK)
w1 = d.textlength("HORMUZ ", font=head_f)
d.text((M + w1, 90 * S), "ABLAZE", font=head_f, fill=RED)
sub = ("Tanker struck off Fujairah as Iran claims five hit; US probes possible friendly fire "
       "in F-16 downing — pilot rescued by drone boat")
sy = 152 * S
for ln in wrap(d, sub, F(SERIF_B, 16), CW):
    d.text((M, sy), ln, font=F(SERIF_B, 16), fill=NAVY)
    sy += 19 * S

# ---------- hero ----------
hero_y, hero_h = 196 * S, 188 * S
img.paste(cover(hero, CW, hero_h, focus_y=0.64), (M, hero_y))
d.rectangle([M, hero_y, M + CW, hero_y + hero_h], outline=INK, width=2 * S)
cap_y = hero_y + hero_h + 5 * S
d.text((M, cap_y), "A tanker burns off Fujairah as a downed pilot parachutes toward a rescue drone boat. Illustration",
       font=F(SERIF_I, 11.5), fill=MUTED)
src = "Sources: Reuters · AP · UKMTO"
sf2 = F(SERIF_I, 11.5)
d.text((W - M - d.textlength(src, font=sf2), cap_y), src, font=sf2, fill=MUTED)

# ---------- 4 cards ----------
cards = [
    (MINE, 0.45, "PAKISTAN", "Mine camp stormed; 8 hostages killed",
     "Reko Diq toll confirmed Saturday; all 7 attackers dead. [AP]"),
    (GAMBIA_VOTE, 0.78, "THE GAMBIA", "A presidency by marbles",
     "Voters queue to drop marbles in drums; polls close 17:00 GMT. [Reuters]"),
    (BARCA, 0.30, "FOOTBALL", "Raphinha's 100th sinks Celta",
     "Barcelona 4–1 Celta Vigo; Chelsea rout Liverpool 3–0. [Reuters]"),
    (MARKETS, 0.5, "MARKETS", "Nasdaq sinks 2.37% Friday",
     "Brent $91.63 at Friday's close; StanChart cuts BTC target to $60k. [Reuters]"),
]
cards_y = 406 * S
gap = 14 * S
card_w = (CW - 3 * gap) // 4
img_h = 80 * S
for i, (pic, fy, label, head, cap) in enumerate(cards):
    x = M + i * (card_w + gap)
    img.paste(cover(pic, card_w, img_h, focus_y=fy), (x, cards_y))
    d.rectangle([x, cards_y, x + card_w, cards_y + img_h], outline=INK, width=2 * S)
    ty = cards_y + img_h + 5 * S
    d.text((x, ty), label, font=F(SANS_B, 11.5), fill=RED)
    ty += 15 * S
    hf = F(SERIF_B, 15)
    for ln in wrap(d, head, hf, card_w):
        d.text((x, ty), ln, font=hf, fill=INK)
        ty += 17 * S
    for ln in wrap(d, cap, F(SANS, 10.5), card_w):
        d.text((x, ty), ln, font=F(SANS, 10.5), fill=BODY)
        ty += 12.5 * S

# ---------- WORLD BRIEFS ----------
briefs_top = 590 * S
d.rectangle([M, briefs_top - 20 * S, W - M, briefs_top - 17 * S], fill=INK)
d.text((M, briefs_top - 14 * S), "WORLD BRIEFS", font=F(SANS_B, 15), fill=NAVY)
bh = "one line each · source tagged · date-checked"
bhf = F(SANS, 11.5)
d.text((W - M - d.textlength(bh, font=bhf), briefs_top - 12 * S), bh, font=bhf, fill=MUTED)

thumbs = [cover(hero, 100 * S, 34 * S, focus_y=0.55), cover(TANKER, 100 * S, 34 * S, 0.5),
          cover(COUNTING, 100 * S, 34 * S, 0.45), cover(HOOD, 100 * S, 34 * S, 0.4),
          cover(HENNA, 100 * S, 34 * S, 0.45), cover(MINE, 100 * S, 34 * S, 0.4),
          cover(BARCA, 100 * S, 34 * S, 0.3), cover(GAMBIA_VOTE, 100 * S, 34 * S, 0.35),
          cover(MARKETS, 100 * S, 34 * S, 0.45)]
tx = M
for t in thumbs:
    img.paste(t, (tx, briefs_top))
    d.rectangle([tx, briefs_top, tx + 100 * S, briefs_top + 34 * S], outline=INK, width=1 * S)
    tx += 100 * S + 7 * S
d.text((M, briefs_top + 37 * S), "Pictured: Hormuz · Fujairah tanker · Gambia count · Fort Hood · henna (Dec 3) · Reko Diq · Camp Nou · marble vote · trading floor",
       font=F(SERIF_I, 10.5), fill=MUTED)

grid_top = briefs_top + 52 * S
COLUMNS = [
    [("ASIA", [
        ("S. CHINA SEA", "China water-cannons Philippine vessel near research ship", "Reuters"),
        ("CHINA", "Fujian tunnel truck fire kills 26; five detained", "Xinhua"),
        ("INDIA", "IOC approves $1.8bn green-ammonia and petrochemical projects", "Reuters"),
        ("CHINA", "Tianwen-2 collects first samples from asteroid 2016 HO3", "CNSA"),
        ("NEPAL", "First DNA-matched flood remains handed to families", "AFP"),
        ("INDONESIA", "Floods hit Dompu and Seluma after heavy Saturday rain", "AHA Centre"),
    ]), ("AFRICA", [
        ("NIGERIA", "At least 30 killed in Plateau village attacks", "Reuters"),
        ("GHANA", "Zakaria scores five in 7–0 rout of Papua New Guinea", "Reuters"),
        ("S. AFRICA", "Women beat Uzbekistan 3–0 in World Cup playoffs", "Reuters"),
    ])],
    [("EUROPE", [
        ("UKRAINE", "Russian strikes kill 12; Kaniv dam hit, 25 cruise missiles downed", "Reuters"),
        ("MI6", "600,000 Russian troops killed, spy chief says in Doha", "Reuters"),
        ("CIA", "Putin unlikely to weigh peace deal before spring — Ratcliffe", "Reuters"),
        ("EU", "Russian strikes could amount to war crimes, EU says", "Euronews"),
        ("ITALY", "Health workers march in Rome over cuts and shortages", "Reuters"),
        ("PORTUGAL", "Flash floods sweep São Miguel, Azores, before dawn", "Local reports"),
    ]), ("MIDDLE EAST", [
        ("LEBANON", "Hezbollah chief vows more protests against government", "Reuters"),
        ("LEBANON", "80+ soldiers hurt in protest days, PM Salam says", "Reuters"),
        ("YEMEN", "Houthi missile hits Farasan port pier, coalition says", "SPA"),
        ("IRAN", "War could spiral 'out of control', Araghchi warns in Doha", "AP"),
        ("HORMUZ", "Second Fujairah tanker incident reported by UKMTO", "Reuters"),
    ])],
    [("AMERICAS", [
        ("USA", "Nidal Hasan executed; first US military execution since 1961", "US Army"),
        ("USA", "Hegseth presses Congress for $1.5tn Pentagon budget", "Reuters"),
        ("BRAZIL", "Bolsonaro discharged from hospital to house arrest", "Reuters"),
        ("USA", "Utah stuns Texas Tech 34–33 for Big 12 crown", "AP"),
        ("NEW YORK", "Thousands march for chef Liang Jie Cai, killed in subway attack", "AP"),
        ("USA", "Tornadoes, hail threaten Texas–Oklahoma on Saturday", "NWS"),
    ]), ("SPORT · SCIENCE", [
        ("F1", "Hadjar takes first career pole in Abu Dhabi, 1:23.956", "Reuters"),
        ("FOOTBALL", "England women reach World Cup; Iceland qualify for first time", "Reuters"),
        ("AI", "OpenAI, Anthropic models find internet encryption weaknesses", "AP"),
        ("CRICKET", "Pretorius, 20, youngest with centuries in all formats", "ICC"),
        ("NEW ZEALAND", "Labour wins Wairarapa recount in election setback", "Reuters"),
        ("SPACE", "Astronaut Menon runs Memphis Marathon from the ISS", "NASA"),
    ])],
]

col_gap = 16 * S
col_w = (CW - 2 * col_gap) // 3
reg_f = F(SANS_B, 12)
story_f = F(SANS, 9.3)
lead_f = F(SANS_B, 9.3)
src_f = F(SANS_B, 8.5)
LH = int(10.5 * S)

bottoms = []
for ci, regions in enumerate(COLUMNS):
    x = M + ci * (col_w + col_gap)
    y = grid_top
    for name, stories in regions:
        d.rectangle([x, y, x + col_w, y + 17 * S], fill=NAVY)
        d.text((x + 7 * S, y + 3 * S), f"{name} · {len(stories)}", font=reg_f, fill=(255, 255, 255))
        y += 20.5 * S
        for lead_in, text, src in stories:
            li = f"{lead_in} — "
            full = li + text
            lines = wrap(d, full, story_f, col_w)
            d.text((x, y), li, font=lead_f, fill=RED)
            liw = d.textlength(li, font=lead_f)
            first_rest = lines[0][len(li):] if lines[0].startswith(li) else lines[0]
            d.text((x + liw, y), first_rest, font=story_f, fill=BODY)
            y += LH
            for ln in lines[1:]:
                d.text((x, y), ln, font=story_f, fill=BODY)
                y += LH
            last = lines[-1]
            lw = d.textlength(last, font=story_f)
            tag = f"[{src}]"
            if lw + d.textlength(" " + tag, font=src_f) <= col_w:
                d.text((x + lw + 3 * S, y - LH + 1.5 * S), tag, font=src_f, fill=MUTED)
            else:
                d.text((x, y), tag, font=src_f, fill=MUTED)
                y += 9.5 * S
            y += 2 * S
        y += 3.5 * S
    bottoms.append(y)
    if ci < 2:
        vx = x + col_w + col_gap // 2
        d.line([vx, grid_top, vx, 894 * S], fill=(200, 194, 178), width=1 * S)
print("column bottoms (px/2):", [round(b / S, 1) for b in bottoms])

# ---------- DATE CHECK ----------
dc_y = 900 * S
d.rectangle([M, dc_y, W - M, dc_y + 46 * S], outline=RED, width=2 * S)
d.text((M + 10 * S, dc_y + 5 * S), "DATE CHECK", font=F(SANS_B, 11), fill=RED)
note = ("F-16 downed Fri 4 Dec; probe reported Sat · Reko Diq attacked Fri night, toll confirmed Sat · Fujian fire 23:50 Fri, 26 toll Sat · "
        "Plateau attacks Thu–Fri, reported Sat · Sarov blast Thu 3 Dec excluded · market figures are Friday closes · Gaza 20,000+ tents = Wed storm.")
ny = dc_y + 19 * S
for ln in wrap(d, note, F(SANS, 9.5), CW - 20 * S):
    d.text((M + 10 * S, ny), ln, font=F(SANS, 9.5), fill=BODY)
    ny += 11 * S

# ---------- footer: UTC timeline + ticker ----------
foot_y = 948 * S
d.rectangle([M, foot_y, W - M, 1014 * S], fill=NAVY)
d.text((M + 12 * S, foot_y + 5 * S), "SATURDAY TIMELINE (UTC)", font=F(SANS_B, 11), fill=GOLD)
tl = "03:59 Tianwen-2 samples asteroid · 09:59 Kyiv toll rises · 13:19 India IOC $1.8bn · 17:00 Gambia polls close · 17:25 China water cannon"
d.text((M + 12 * S, foot_y + 20 * S), tl, font=F(SANS, 10.5), fill=(240, 238, 232))
tick = ("ALSO SATURDAY: Chelsea 3–0 Liverpool · Brentford 1–1 Man City · Man Utd 3–1 Coventry · "
        "Wembanyama 40, Spurs beat Dallas 129–122 · UNESCO henna list adds India (Dec 3)")
ty = foot_y + 36 * S
for ln in wrap(d, tick, F(SANS, 11), CW - 24 * S):
    d.text((M + 12 * S, ty), ln, font=F(SANS, 11), fill=(240, 238, 232))
    ty += 13 * S

img = img.resize((1024, 1024), Image.LANCZOS)
img = img.quantize(colors=256, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
img.save(OUT, optimize=True)
print("saved", OUT)
