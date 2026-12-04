# news-image-20261204-r2 — Friday 4 December 2026 in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Alim-14-code/news-image-20261204-r2/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Alim-14-code/news-image-20261204-r2/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun bounty **"Sum up 4 December's world news in one image"**
($100, top 50, deadline 6 Dec 2026 07:00 WIB).

## The image

`entry.png` (1024×1024) sums up Friday 4 December 2026: **37 stories, 9 regions,
10+ fields — every one dated Friday 4 December 2026.**

- **3 lead cards** with drawn vector scenes: Kyiv's day of mourning (13 killed
  in the capital, 21 across Ukraine on 2 Dec), the US November jobs report due
  13:30 UTC (+90,000 expected, jobless 4.1%), and eurozone inflation easing to
  3.7% — each with a "WHY IT MATTERS" line, source and verification badge.
- **FRIDAY IN NUMBERS** stat band (21 · +90,000 · 3.7% · 41°C · 5–3 · €112bn),
  a UTC timeline (00:00 → 20:02), 10 numbered mid cards (4–13), a numbered
  world map (pins 1–13), an ALSO ON list (14–37), and a DATE CHECK box listing
  big 3 December stories that were deliberately left out.
- Every story is sourced per card from wire/primary outlets only
  (Reuters, AP, BBC, Bloomberg, Guardian, AFP, Al Jazeera, BLS, Eurostat,
  WMO, FIDE, KCNA, NHS England, ACCC) and tagged CONFIRMED / OFFICIAL /
  REPORTED / CLAIM / FORECAST. Scenes are editorial illustrations, not
  photographs. All figures were verified against live reporting on 4 Dec 2026
  before rendering; scheduled daytime events (jobs, chess Game 9, Falcon 9)
  carry the FORECAST badge.

## How it is built

`render.py` (Python 3.13 + Pillow, no other dependencies) draws `entry.png`
from scratch — layout, vector scenes, icons and the world map are all drawn
in code. `main.ts` (Node 22, stdlib only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`.

```sh
python3.13 render.py            # draws entry.png (1024x1024, <=1 MiB)
MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
