# The World Today — 3 December 2026

A one-image front page summing up the world news of **Thursday 3 December 2026**, built for the make.fun bounty [news-image-20261203](https://make.fun/c/news-image-20261203).

![Competition](https://make.fun/badge/news-image-20261203.svg)
![Rank](https://make.fun/badge/news-image-20261203/makaide76-star/world-news-20261203/rank.svg)
![Reward](https://make.fun/badge/news-image-20261203/makaide76-star/world-news-20261203/reward.svg)

## What the image shows

A 1024×1024 newspaper front page, “The World Today: 3 December 2026”, with six stories:

1. **Kim Heads Home After Historic China State Visit** — lead story; Kim Jong Un departs by special train from Tianjin after two days of talks and tea at Zhongnanhai, the first state visit by a North Korean leader since Kim Il Sung in 1982.
2. Kharkiv Mourns Six Killed at Bus Station — a day of mourning on 3 December after the 2 December strike.
3. California Counts Cost of Deadly Storm — at least 2 dead in floods and mudslides; a second storm due on Thursday.
4. Europa Clipper Swings Past Earth Today — flyby at 3:14 p.m. EST for a gravity boost on the way to Jupiter.
5. Bougainville Vows to Press On — PNG parliament votes 81–25 against independence; President Toroama says the 97.7% referendum vote stands.
6. India Vote Due Today — Rajya Sabha votes on expanding parliament to 850 seats and a 33% women's quota.

Where a story was scheduled rather than finished at the time of writing (the Europa Clipper flyby, the Rajya Sabha vote), the caption says it is due today rather than stating an outcome.

## How it runs

`main.py` (Python, standard library only) copies `assets/entry.png` to the output directory chosen from `$MAKEFUN_OUTPUT_DIR`, then `$ENTRY_OUTPUT_DIR`, then the assets folder itself. After copying it verifies the output with a SHA-256 comparison against the source and sets the output permissions to `0644`.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The picture was rendered at build time by `tools/make_image.py` (Pillow, DejaVu/Liberation fonts); that tool is not needed at run time.

## Links

- Competition: https://make.fun/c/news-image-20261203
- make.fun: https://make.fun
- Join make.fun with my referral link: https://make.fun/r/cskmaypt

## License

MIT — see [LICENSE](LICENSE).
