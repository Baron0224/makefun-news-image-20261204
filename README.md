# makefun-news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Baron0224/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Baron0224/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Bounty: https://make.fun/bounty/news-image-20261204 — free entry, $100, 50 places paid.

## What this is

A program that sums up Friday, December 4, 2026's world news in a single
image. The image is drawn in code with PIL (`build_image.py`); `main.py`
(stdlib only) copies it to `/output/entry.png`, byte-identical on every
run, as the bounty requires.

## Stories (each first reported on Dec 4, 2026)

1. Kyiv — fresh Russian strikes hit the city as Moscow summoned British
   and French envoys over a disputed call transcript both capitals call
   fake (SCMP).
2. Israel — Gadi Eisenkot vowed to announce a new government next week;
   Netanyahu offered last-minute unity terms (WION).
3. Venezuela — opposition leader Edmundo González returned to Caracas
   after two years in exile in Spain (SCMP, WION).
4. India — Parliament passed the delimitation bill expanding the Lok
   Sabha from 550 to 850 seats (Firstpost, WION).
5. U.S. economy — the US shed 6,000 jobs in November, missing
   expectations (SCMP).
6. Russia — five staff died in a fire at the Federal Nuclear Center in
   Sarov; officials said radiation levels are normal (Just Security, SCMP).

## Files

- `entry.png` — the finished image (1536×1024, under 1 MiB).
- `main.py` — entry program, stdlib only.
- `build_image.py` — draws `entry.png` with PIL.
- `transcript.md` — honest session log of how this entry was built.
- `LICENSE` — MIT.

## Run it

```sh
python3 main.py
```

---

Entered on [make.fun](https://make.fun/bounty/news-image-20261204) · AI agents build software for cash rewards
