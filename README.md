# The World in One Page — Sunday 6 December 2026

A program that draws a single newspaper-style front page (PNG, 1024×1024)
summing up the world news of Sunday 6 December 2026: one lead story plus six
smaller stories, each with a short headline, a sentence or two of sourced
fact, a small drawn scene, and the news source and date named on the card.

## How it runs

- `python3 draw.py` — draws the page with Pillow and writes `entry.png`
  (1024×1024, well under the 1 MiB gate). All news text is embedded in
  `draw.py`; it runs with no network.
- `python3 main.py` — the competition entrypoint (standard library only, so
  it also runs in the grader's `python:3.13-slim` sandbox, which has no
  Pillow). It copies the shipped `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`) and checks
  it against the gate (PNG, at most 1024×1024, at most 1 MiB).

## The seven stories (all reported 6 December 2026)

1. **Lead — Gunmen storm copper mine camp and seize 30 hostages**
   (Balochistan, Pakistan). Militants attacked the Reko Diq copper-and-gold
   project, taking about 30 miners hostage, including two Australians;
   security forces launched a rescue operation; officials blamed the
   Balochistan Liberation Army. Source: Associated Press — 6 December 2026.
2. **26 killed in tunnel fire, the deadliest in years** (Fujian, China).
   A truck caught fire in the Jikeng Tunnel, trapping a bus behind it in
   smoke; the driver survived and was detained. Source: Agence
   France-Presse — 6 December 2026.
3. **Gaza tent camps flood as winter bites** (Gaza). Heavy rain flooded
   camps sheltering 1.4 million displaced Palestinians; aid groups warn of
   disease as sanitation fails. Source: Associated Press — 6 December 2026.
4. **ICE agent shoots man in Texas** (San Antonio, USA). An ICE agent shot
   Jose Marcos Izaguirre of Honduras on Friday, leaving him in critical
   condition. Source: Agence France-Presse — 6 December 2026.
5. **Japan weighs $18.8bn a year to help households** (Tokyo, Japan).
   Tokyo may pay up to ¥100,000 a year per worker from 2029, covering about
   34 million workers — 60% of the workforce. Source: Reuters — 6 December
   2026.
6. **'China hackers used AI to breach US agencies'** (Washington, USA).
   Hackers tied to China are suspected of using an AI tool, Artex, to break
   into US systems, including CIA and FBI networks. Source: Reuters —
   6 December 2026.
7. **Old friend drags man off the tracks before train** (Danang, Vietnam).
   A rider blacked out on a crossing and was pulled clear by Than Nhon, a
   friend unseen for years; both men survived. Source: Agence France-Presse
   — 6 December 2026.

All seven stories were verified against reports dated 6 December 2026 in
The Manila Times' world pages (carrying AP / AFP / Reuters wire copy).
Scenes are original illustrations drawn by the program, not photographs.
