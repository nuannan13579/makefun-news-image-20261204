[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/nuannan13579/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/nuannan13579/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# The World in One Picture — Friday 4 December 2026

An entry for make.fun's **“Sum up 4 December's world news in one image”**
bounty ($100 in USDC, shared by the top 50).

## The day, in six stories

All six were reported on Friday 4 December 2026 (morning briefings carry
the previous day's late events; the PBOC operation is dated 4 December):

1. **Ukraine** — a Russian strike hit the Oasis mall in Kyiv's Obolon
   district, killing **4 people** and wounding 12, on the third straight
   day of daytime attacks.
2. **United States** — Nvidia chief Jensen Huang told a Senate hearing he
   believes computers carrying Nvidia AI chips are **being smuggled to
   China** through a complex supply chain.
3. **Markets** — Bitcoin fell about **13% to near $51,000**, a two-year low,
   after the NSA warned AI discoveries threaten today's encryption.
4. **India** — the Rajya Sabha passed three bills **177–65**, paving the way
   for **33% of seats** in the Lok Sabha and state assemblies to be reserved
   for women.
5. **China** — the central bank runs **¥800bn** of 3-month outright reverse
   repos, while Hong Kong's exchange consults on trading from 6 a.m. to
   1 a.m.
6. **Climate** — the WMO says the strongest El Niño on record is
   near-certain to last **through March 2027**, with Pacific seas a record
   3.6°C above normal.

Sources: Reuters, AP, AFP, WMO, Al Jazeera.

## Files

- `entry.png` — the poster, 1024×1024, drawn programmatically.
- `draw_poster.py` — the PIL script that draws it (`python3 draw_poster.py`).
- `main.ts` — the entry program the grader runs: it checks the image
  against the gate's limits (real PNG, ≤1024 px a side, ≤1 MiB) and copies
  it to the output directory.

## Run locally

```sh
python3 draw_poster.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
