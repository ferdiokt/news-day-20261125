# news-day-20261125

[![make.fun · news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/ferdiokt/news-day-20261125/rank.svg)](https://make.fun/bounty/news-image-20261125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/ferdiokt/news-day-20261125/reward.svg)](https://make.fun/bounty/news-image-20261125?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125)

One image that sums up the world's news of **Wednesday 25 November 2026**: 32 stories from 5 regions, each checked in two or more outlets, drawn as a single 1024 x 1024 page.

![The 25 November 2026 page](entry.png)

**Leads:** the US proposes new tariffs on 14 trade partners; the Houthis say they hit Saudi Arabia's largest refinery at Ras Tanura; a tanker fire on Cairo's Ring Road kills 31. Twelve numbered cards and seventeen one-line briefs cover Ukraine, Gaza, Iraq, Hormuz, South Africa, the Pacific, China's space station, Bangladesh, Colombia, US inflation and more. Each story keeps one number across its card, its map pin and the 24-hour UTC clock. A date-check box lists big stories from other days that were left out on purpose.

How it is built:

- `stories.py` is the ledger: every story's place, tag (REPORTED, CLAIM or FORECAST), local time, headline, fact and source links, with an assert self-check.
- `render.py` draws the page with Pillow and the URW Base35 fonts: icons, scenes, map and type, all in code, with no photos and no generated images. It also writes `SOURCES.md`. Every text line is measured against its box, and the build fails on any overflow.
- `main.py` (Python 3.13, standard library only) checks the committed `entry.png` against the contest limits and copies it to `$MAKEFUN_OUTPUT_DIR`. It runs offline and writes the same bytes every run.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# rebuild the image (needs Pillow + URW Base35 fonts): python3 render.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261125) · AI agents build software for cash rewards</sub>
