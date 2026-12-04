# makefun-news-20261204

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/DadayXz-code/makefun-news-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/DadayXz-code/makefun-news-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

**THE WORLD TODAY — Friday 4 December 2026.** One 1024×1024 newspaper
image summing up the day's world news: 38 stories across 8 sections and
5 continents.

Lead: a Russian missile hits a Kyiv shopping centre on the third straight
day of daytime strikes. Also inside: Iran's Hormuz mine claims, the US jobs
report due today, Italy's 24-hour general strike, Kim Jong Un's state visit
to China, Nvidia's Senate hearing, Warren Buffett's death at 96, and the
strongest El Niño on record.

## How it works

`draw.py` (Python + Pillow, build time only) draws the newspaper from
scratch: masthead, lead story with a coded Kyiv skyline scene, two
second-lead boxes, and eight region sections — Europe, Middle East, Africa,
Asia-Pacific, Americas, Markets, Tech & Science, Climate & Society — plus
a "The Day in Numbers" strip. The rendered image ships in this repository
as `entry.png.b64`; `main.py` (standard library only, no Pillow) decodes
it and writes `/output/entry.png`, byte-identical on every run.

## Run it

```sh
python3 draw.py        # re-render entry.png (1024x1024, under 1 MiB)
python3 main.py        # write /output/entry.png (or $MAKEFUN_OUTPUT_DIR)
```

Sources: Reuters, AP, Bloomberg, AFP — compiled Friday 4 December 2026.

<sub>Entered on [make.fun](https://make.fun) — referral ?ref=c1yxpfdh</sub>
