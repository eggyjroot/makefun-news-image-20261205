# News 5 Dec — v5 CONTENT REBUILD report

**Status: NOT SUBMITTED. Awaiting jroot approval (buffer 06:00 WIB, deadline Mon 07:00 WIB).**
Counted entry is still defective v3 (submitted 23:27 WIB without approval — breach on record).
v5 replaces it only after jroot approves.

- Image: `entry-v5.png` — 1600×2560, 2,185,885 bytes
- SHA-256: `f506ca2902dc99eab64be092cd64ed0cfe6876708a8ef25958b4037c38d818ef`
- Deterministic: two runs byte-identical ✓
- Build: `compose_v5.py` (fresh code; no flagged legacy script was run)
- QC crops: `qc-v5/` (hero, rail, cards, map-film, briefs, footer) + `qc-v5-judging-300.png` + `qc-v5-sidebyside-300.png`

## Why v5 exists

jroot: "isi berita emang dah sama" — v4.1 fixed pixels but kept v2's 34 stories and the
wrong lead (Hormuz, a Friday-adjacent story). Practice score stuck at 95.49% vs paid
threshold 98.90% (gap 3.41 pts). Rank-1 research: the top-3 share one skeleton and one
lead order — **Ukraine 12 killed → Pakistan mine → Fort Hood** — plus pin map, "Saturday
in numbers" strip, certainty tags, single numbering, 27–34 dated stories.

## Content diff: v4.1 → v5

| # | Change | v4.1 | v5 | Verified from |
|---|--------|------|----|---------------|
| 1 | **Lead replaced** | Hormuz tanker (Fri-adjacent) | **Ukraine: 12 dead, Kaniv dam struck, 25 cruise missiles + 123 drones, Ukraine says all 25 cruise missiles downed / 92 drones intercepted, impacts in 36 places, dam closed** | Reuters (toll, dam); Ukrainian Air Force via ISW (25 Kh-101 all intercepted, 92/123 drones, 36 impact sites) |
| 2 | **Fort Hood promoted** | 1-line brief | Secondary rail story: executed 19:17 UTC, first U.S. military execution since 1961, first by firing squad since 1945, Supreme Court rejected stay minutes before | U.S. Army (19:17 UTC = 13:17 CST); CNN (stay rejected) |
| 3 | **Hormuz demoted** | Lead hero | Card 5 with DATE CHECK kicker; F-16 moved to DATE CHECK strip only; "five hit" tagged CLAIM | UKMTO (4 incidents Fri–Sat); Iran claim attributed |
| 4 | **Reko Diq strengthened** | "Mine camp stormed; 8 hostages killed" | Rescue-outcome framing: 8 hostages + 1 soldier + 7 attackers dead, 1,000+ workers evacuated, toll confirmed Sat | AP/officials reporting |
| 5 | **Gambia strengthened** | "Marbles in drums; result awaited Sunday" | + ~1.15M registered voters, 1,773 polling stations, polls closed 17:00 GMT | AP; IEC via Atlantic Digest |
| 6 | **NEW: SpiceJet halt** | absent (top-field story we lacked) | Brief 9: scheduled flights halted Dec 5–10, charters continue, announced Fri | SpiceJet Dec 4 release |
| 7 | **NEW: EU air-defence €1.79bn** | vague "EU war-crimes warning" | Brief 14: €1.79bn paid Fri for SAMP/T NG + Piorun + drones (FRI-labelled, ties to lead) | European Commission release Dec 4 |
| 8 | **Plateau corrected** | "at least 30 killed" | + "dozens of homes burned"; Thu–Fri attacks, toll reported Sat (Reuters text opened; weaker "1,000+ houses" rejected) | Reuters article |
| 9 | **Fujian dated honestly** | "kills 26; five detained" | + 10 injured, five detained incl. drivers, ~midnight Fri–Sat in DATE CHECK | Xinhua/AP |
| 10 | **Dropped fillers** | CIA Putin-before-spring analysis; 2nd Fujairah incident as separate story; EU war-crimes warning | Removed (analysis/duplicate/vague); MI6 600k kept but tagged CLAIM | — |
| 11 | **Stat strip added** | small rail numbers | Full-width "SATURDAY IN NUMBERS": 12 / 30+ / 26 / 1.15M / 19:17 | as above |
| 12 | **Certainty system added** | source brackets only | Every story tagged CONFIRMED / OFFICIALS / CLAIM / REPORTED + printed legend | — |
| 13 | **Single numbering** | map pins ≠ story order | Stories numbered 1–29; map pins use the same numbers (13 pins) | — |
| 14 | **Timeline rebuilt** | included unverified times | Only verified UTC times: overnight barrage · 03:59 Tianwen-2 · 17:00 Gambia close · 19:17 execution | CNSA; AP; U.S. Army |

Story count: 29 numbered dated stories (top-50 band is 29–37; #5 sits at 99.1% with 27).
Continents: Asia, Africa, Europe, North America, South America, Oceania = 6 ✓.
Pictured: 6 scenes (hero dam, Fort Hood, mine, Gambia, tanker, Barça) + 6 filmstrip thumbs.

## Judge-eye verdict vs top 5 (criteria in order, evidence at ~300px)

1. **Completeness / date discipline** — v5 now matches the top-3 skeleton: correct
   Saturday lead, DATE CHECK strip separating every Friday item (F-16, Reko Diq attack,
   Fujian midnight fire, Plateau Thu–Fri, EU payment, SpiceJet announcement, Friday
   market closes), UTC timeline with only verified times. v4.1 failed this on the lead.
   **Verdict: equal to top 5.**
2. **Depth / coverage** — 29 stories, 6 continents, sport + science + markets; top-50
   band 29–37 stories / 13 drawn scenes. v5 has 6 pictured scenes + 6 thumbs (12 images)
   vs their ~13 scenes. **Verdict: equal on stories, slightly behind on pictured count.**
3. **Factual fidelity** — every swap verified before printing (table above); claims
   attributed (Iran five-hit = CLAIM, interceptions = "Ukraine says", MI6 = CLAIM);
   Plateau houses corrected to Reuters' "dozens". **Verdict: equal, arguably cleaner
   than field entries that print claims as facts.**
4. **Originality** — original masthead, layout, headlines, illustrations; references
   used as benchmarks only. **Verdict: equal.**
5. **Readability / craft** — at 300px: headline, hero, toll box, stat strip, 4 cards
   and map pins all read; briefs become texture (true for every entry at this size, but
   v5's briefs are larger type than v4.1's square). **Verdict: exceeds v4.1; equal to
   top-5 structure.**

**Overall judge-eye: v5 is a legitimate top challenger on structure and content —
it closes the exact minus that capped v4.1 at 95.49% (wrong lead + same stories).
It does not guarantee top-50: the final heat re-judges from zero and the field is
~19,000 entries. Honest remaining minuses: (a) pictured-scene count 12 vs top band ~13;
(b) map is stylized (recognizable continents, accurate pins, but simpler coastline than
the best field maps); (c) Pakistan card scene sits smaller in its frame than the other
three cards (wide-short painted area, subjects whole).**

## Reader-eye check

Image matches story in every slot (dam↔lead, flag/soldier↔Fort Hood, tents/trucks↔mine,
marble drum↔Gambia, tanker↔Hormuz, celebration↔Barça). Hierarchy: headline → hero →
toll → numbers → cards → map → briefs reads top-to-bottom without hunting. No text over
any image; captions sit below frames.

## 5x QC evidence (crops in `qc-v5/`)

- **hero.png** — dam whole bank-to-bank, rescue crew on crest whole, smoke + trails clear
  of text; caption below frame, no collision (assert-guarded).
- **rail.png** — toll box bullets inside navy, tag line clear; Fort Hood flag + soldier
  whole, body text inside box.
- **cards.png** — all four subjects whole: tents/trucks/workers; three voters + drum;
  tanker + both fire boats; player head-to-boots (crowd mass reaches frame edges, main
  subject whole with margin).
- **map-film.png** — equal-scale projection, 13 pins separated (3/5/26 fixed), pin
  caption below map; six thumbs whole subjects.
- **briefs.png** — chips 7–29 inside circles, no text overlap, tags clear of column edges.
- **footer.png** — DATE CHECK + timeline + ticker inside their bands.
- All text blocks assert-guarded in code (build fails on overflow); zero overflows in
  final build. Two runs byte-identical.

## What happens next (needs jroot)

1. jroot views `entry-v5.png` (and side-by-side vs v4.1) and approves or rejects.
2. Only after approval: executor points the repo entry at `entry-v5.png`, kit-checks,
   bundles, resubmits before the 06:00 WIB buffer (last submit counts; replaces v3).
3. No submit from any scheduled job.
