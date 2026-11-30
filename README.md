[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/greydi92/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/greydi92/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# The World in One Picture — Sunday 29 November 2026

One image that sums up the world's news of **Sunday 29 November 2026**,
drawn as a front page: Spain votes in a snap general election, Netanyahu
offers his rival the first turn in a rotation, airstrikes in Myanmar kill
about 60, a 5.0 quake rattles Los Angeles, Alcaraz sends Spain to the
Davis Cup final, New Zealand's election ends in deadlock, and Gukesh is
held 2–2 in Geneva — plus a US East Coast storm and India's hockey win
in the footer.

Bounty: https://make.fun/bounty/news-image-20261129

## The day's stories

1. **Spain votes today** — a snap general election puts Pedro Sánchez's
   eight years in power on the line: 38.6 million voters, 350 seats,
   176 for a majority. Polls open 09:00–20:00 CET.
2. **Netanyahu offers rival first turn** — Eisenkot serves first in a
   rotation; talks resume Sunday morning.
3. **Airstrikes kill about 60 in Myanmar** — 29 dead at a school,
   21 at a wedding, five of them children.
4. **5.0 quake rattles Los Angeles** — a magnitude 5.0 quake off
   Manhattan Beach shakes the city; a 4.5 aftershock followed, no major
   damage.
5. **Alcaraz sends Spain to the Davis Cup final** — Spain beat Britain
   2–0 in Bologna: Jodar downed Norrie 6–2, 7–5, then Alcaraz beat
   Fery 6–2, 6–1. Final vs Italy today, 3pm CET.
6. **Election deadlock in New Zealand** — no party has a majority;
   Qiulae Wong's Opportunity holds the balance of power. No deal
   means a new election.
7. **Gukesh held, 2–2** — scores level after four games in Geneva;
   Game 5 is today, 15:00 CET.

Also today: a US East Coast storm floods homes and leaves 160,000
without power; India beat China 3-1 to win the Women's Asian
Champions Trophy.

## How it works

- `entry.png` (1024×1024 PNG, ≤1 MiB) is the image, drawn in-session
  by `draw_image.py` with Pillow — no photos, no downloaded images,
  no borrowed artwork. The layout is measured before it is painted,
  so headlines are fitted and bodies wrapped to their panels.
- `main.py` (Python 3, Pillow only, no network) renders the page and
  writes `entry.png`. The render is deterministic: two runs write
  byte-identical output.

## Run it

```sh
python3 main.py
# or: mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

Join make.fun with referral code `qgn48q27`: https://make.fun/r/qgn48q27
