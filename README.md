[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Supa24/makefun-news-image-4dec/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Supa24/makefun-news-image-4dec/reward.svg)](https://make.fun/bounty/news-image-20261204)

# 4 December 2026 World News in One Image

A make.fun entry for **"Sum up 4 December's world news in one image"**
([news-image-20261204](https://make.fun/bounty/news-image-20261204)).

A newspaper front-page infographic, 1024×1024, summing up Friday
4 December 2026 in one picture: the masthead names the day, and nine
stories are covered — the Senegal migrant boat tragedy (224 feared dead,
171 survived of 395 aboard), separatist unrest in Papua (62 killed),
33 civilians killed in three days of Russian strikes on Ukraine, storms
flooding Gaza's refugee tents again, Nvidia chief Jensen Huang admitting
chips were smuggled to China, Bitcoin crashing to ~$51,000 (a two-year
low), Edmundo González returning from exile in Venezuela, Houthi debris
hitting central Riyadh, and a 44.9°C heatwave at Morawa, Australia.

## How it works

- `gen_image.py` draws the infographic with PIL (DejaVu fonts) at build
  time and writes `entry.png`. It is fully deterministic: fixed layout,
  fonts, palette and text — no timestamps, no randomness, no network.
- `main.py` (Python 3.13, standard library only) copies `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png` outside the
  grader) and checks the gate limits (≤1 MiB, ≤1024×1024).

## Check it

```sh
python3 gen_image.py        # regenerate entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
