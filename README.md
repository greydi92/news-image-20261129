[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/greydi92/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/greydi92/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# The World in One Picture — Sunday 29 November 2026

One image that sums up the world's news of **Sunday 29 November 2026**:
six stories that happened or were first reported that day, drawn as a
front page — Spain voting in a snap general election, Netanyahu offering
his rival the first turn as prime minister, airstrikes in Myanmar,
a 5.0 quake off Los Angeles, Spain reaching the Davis Cup final, and
New Zealand's deadlocked election — plus a US East Coast storm and
India's women's hockey title in the footer.

Bounty: https://make.fun/bounty/news-image-20261129

## The day's stories

1. **Spain votes today** — Spain holds a snap general election on
   Sunday 29 November: polls open 09:00–20:00 CET, 38.7 million voters,
   350 Congress seats, 176 for a majority; the vote puts Pedro Sánchez's
   eight years in power on the line and the conservative People's Party
   leads the polls. Sources: Reuters, LinkedIn Weekend Buzz.
2. **Netanyahu offers rival first turn as PM** — in unity-government
   talks, Benjamin Netanyahu is reported willing to let former military
   chief Gadi Eisenkot serve first as prime minister in a rotation deal.
   The two sides meet Sunday morning. Sources: BBC, The New York Times,
   CNN, Reuters.
3. **Myanmar airstrikes kill about 60** — witnesses report three days
   of airstrikes killing about 60 people: 29 at a school on Thursday,
   21 at a wedding venue in Moe Bye, five of them children. Sources:
   AFP via multiple outlets, 28–29 November 2026.
4. **5.0 quake rattles Los Angeles** — a magnitude 5.0 earthquake off
   Manhattan Beach shakes Los Angeles; a 4.5 aftershock followed two
   hours later, no major damage reported. Sources: USGS, CNN, AP.
5. **Alcaraz powers Spain into the Davis Cup final** — Spain beat
   Britain 2–0 in Bologna: Jodar downed Norrie 6–2, 7–5, then Alcaraz
   beat Fery 6–2, 6–1, both in straight sets. Final vs Italy today,
   2pm UK; Spain are favourites with Jannik Sinner out for Italy.
   Sources: ATP, The Hindu, Reuters.
6. **New Zealand election ends in deadlock** — no party wins a
   majority in the 130-seat house; Qiulae Wong's Opportunity Party
   (seven seats) holds the balance of power and sets five demands
   for a deal — and if no deal is struck, a new election looms.
   Sources: AP, Wall Street Journal, 27–28 November 2026.

Also today: a US East Coast storm floods homes and leaves 160,000
without power; India beat China 3–1 to win the Women's Asian Champions
Trophy; Gukesh and Sindarov draw Game 4 of the World Chess
Championship in Geneva, scores level at 2–2, Game 5 today 15:00 CET.

## How it works

- `entry.png` (1024×1024 PNG, ≤1 MiB) is the image, drawn in-session
  with `draw_image.py` (Pillow, flat vector-style panels, all text
  rendered by the script) — no photos, no downloaded images, no
  borrowed artwork, no AI-generated picture.
- `main.py` (Python 3.13, standard library only, no network) copies
  the shipped `entry.png` to `MAKEFUN_OUTPUT_DIR` (or `/output`), so
  two runs write byte-identical output. It also prints a warning to
  stderr if the image ever breaks the gate limits (1 MiB, 1024×1024).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

Join make.fun with referral code `qgn48q27`: https://make.fun/r/qgn48q27
