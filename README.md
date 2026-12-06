# news-image-20261206-main

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/airdropmenn-max/news-image-20261206-main/rank.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/airdropmenn-max/news-image-20261206-main/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image summing up Sunday 6 December 2026's world news, drawn from
scratch by the program — no stock photo, no copied artwork. A newspaper
front page, six stories plus a briefs strip, one day:

1. **Firing squad at Fort Hood** — Nidal Hasan, who killed 13 at the base
   in 2009, is executed by a 14-soldier firing squad; the first U.S.
   military firing squad since WWII. Pronounced dead 1:17 p.m.
2. **8 killed in mine siege** — gunmen storm Barrick's Reko Diq copper
   camp in Pakistan; 8 dead, 3 of them foreigners; all 7 attackers killed.
3. **Kyiv hit again** — overnight missiles and drones hit Kyiv and the
   Kaniv dam; at least 12 killed across Ukraine.
4. **Gambia counts the votes** — Barrow seeks a third term as ballots are
   tallied after Saturday's vote; result due Sunday night.
5. **Bitcoin under $41,000** — fell to $40,907 Saturday, lowest since
   January 2024, half its value in a month.
6. **Missile at Riyadh** — the Saudi-led coalition stops a Houthi missile
   aimed at Riyadh and hits back; the Houthis threaten Aramco HQ.

Briefs: MI6 puts Russian troops killed in Ukraine above 600,000; 103,000
tents flooded in Gaza's winter storms; a U.S. admiral calls China's
orbital weapon test "brazen"; Chelsea beat Liverpool 3–0.

Every story names its source and the date on the canvas. Facts were
checked live against AP, Reuters, CNBC and Al Jazeera on the morning of
6 December 2026 — see `facts.md`.

The program is Python 3 standard library plus Pillow for drawing: flat
vector scenes, hand-placed type, no photos. No network, no clock, no
randomness — every run writes byte-identical output.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.png` (1024×1024, PNG, under 1 MiB).

---

<sub>Entered on [make.fun](https://make.fun/?ref=airdrop-menn&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
