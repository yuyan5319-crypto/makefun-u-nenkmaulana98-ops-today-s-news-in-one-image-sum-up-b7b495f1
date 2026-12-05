# The Sunday Globe — Sunday 6 December 2026

[![make.fun · u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/yuyan5319-crypto/makefun-u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/yuyan5319-crypto/makefun-u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

A program that draws a single newspaper-style front page (PNG, 1024×1024)
summing up the world news of Sunday 6 December 2026: one lead story plus six
smaller stories, each with a short headline, a sentence or two of sourced
fact, a small drawn scene, and the news source and date named on the card.

## How it runs

- `python3 draw.py` — draws the page with Pillow and writes `entry.png`
  (1024×1024, well under the 1 MiB gate). All news text is embedded in
  `draw.py`; it runs with no network.
- `python3 main.py` — the competition entrypoint (standard library only).
  It copies the shipped `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (default `/output/entry.png`) and checks it against the gate (PNG, at most
  1024×1024, at most 1 MiB).

## The seven stories (all reported 6 December 2026)

1. **Lead — F-16 goes down over Hormuz; pilot rescued by drone boat.**
   A US F-16 went down near the Strait of Hormuz on Friday; the pilot was
   rescued by an unmanned drone boat and is in "great shape". Source: The
   Wall Street Journal — 6 December 2026.
2. **Fort Hood gunman executed by firing squad.** Nidal Hasan was executed
   on Saturday at Fort Hood, where he killed 13 people in 2009. Source:
   Associated Press — 6 December 2026.
3. **Gunmen attack Pakistan mine camp; eight killed.** Militants seized
   hostages at a mine in Balochistan; eight were killed and 14 wounded.
   Source: South China Morning Post — 6 December 2026.
4. **Saudi coalition downs missile aimed at Riyadh.** Air defences shot
   down a Houthi missile headed for Riyadh on Saturday. Source: Agence
   France-Presse — 6 December 2026.
5. **ICE agent shoots man in San Antonio.** A man was left in critical
   condition after an officer shot him on Friday. Source: Associated
   Press — 6 December 2026.
6. **Gaza flooding raises health risks in tents.** Heavy rain flooded camps
   across Gaza, raising health risks for families in tents. Source:
   Associated Press — 6 December 2026.
7. **Japan eyes up to $18.8bn a year in household support.** Tokyo is
   weighing measures worth up to $18.8 billion a year to ease the cost of
   living. Source: Reuters — 6 December 2026.

Stories were verified against reports dated 6 December 2026 (The Manila
Times world pages, The Wall Street Journal, South China Morning Post, and
wire copy from AP, AFP and Reuters). Scenes are original illustrations
drawn by the program, not photographs.
