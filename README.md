# Saturday 28 November 2026 — 40 dated stories, 7 regions

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/xb1jaa/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard)
[![reward](https://make.fun/badge/news-image-20261128/xb1jaa/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128/leaderboard)

A dense newspaper front page summing up Saturday 28 November 2026 in one
image (1024×1024): 40 dated stories, 7 regions, 16 fields, a UTC timeline,
a numbers strip, 3 illustrated leads, 10 mid stories, a world map with
numbered pins, 27 briefs, and a DATE CHECK naming the big stories left out
because they broke before Saturday — with their dates.

Leads: Russia says it downed 1,246 Ukrainian drones in one night · Taiwan
votes under the shadow of 33 Chinese warplanes · cult leader Paul Mackenzie
guilty over 123 fasting deaths in Kenya.

## How it works

`draw.py` renders `entry.png` at build time with PIL, using only the fonts
vendored in `fonts/` (Noto Serif Display and DejaVu, with their licences).
`main.py` is the submitted program: standard library only, it copies the
repo's own `entry.png` to `MAKEFUN_OUTPUT_DIR` (default `/output`). No
network, no packages, no system paths — the grader runs it in a minimal
sandbox, so everything it needs ships in this repo.

## Licence

MIT — see LICENSE. Fonts in `fonts/` keep their own licences
(`fonts/OFL.txt`, `fonts/DejaVu-LICENSE.txt`).
