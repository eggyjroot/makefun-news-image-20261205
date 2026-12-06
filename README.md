# The Saturday Ledger — 5 December 2026 world news front page

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/eggyjroot/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/eggyjroot/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

Entry for the [make.fun](https://make.fun) bounty "Sum up 5 December's world news in one image".

A single 1600×2560 front page summing up Saturday 5 December 2026: 29 dated
stories across 6 continents plus sport, science and markets, 15 pictured
placements (11 distinct scenes), a detailed world map with numbered pins
matched to story numbers, certainty tags (CONFIRMED / OFFICIALS / CLAIM /
REPORTED) with a legend, a "Saturday in Numbers" stat strip, a DATE CHECK box
separating event dates from report dates, and a Saturday UTC timeline.

Lead: 12 dead as missiles hit Ukraine — Kaniv dam struck overnight as 25 cruise
missiles and 123 drones swept in; Ukraine says every cruise missile was
intercepted and 92 drones downed, with impacts in 36 places. Secondary:
Fort Hood — first U.S. military execution since 1961, first firing squad since
1945. The Hormuz tanker strike and the F-16 friendly-fire probe (jet downed
Fri 4 Dec) sit in a dated card and DATE CHECK. v5.1: redrawn coastline map
with spread numbered pins, larger pictured filmstrip, enlarged Pakistan card
scene, and a new Fujian tunnel scene.

Run: `python3 main.py` writes the bundled `entry.png` to `/output/entry.png`
deterministically (Python stdlib only, no network). `compose_v5_1.py`
regenerates the image from the illustrations in `assets/` and `assets-v5/`.

License: MIT.
