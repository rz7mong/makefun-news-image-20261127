[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/rz7mong/makefun-news-image-20261127/rank.svg)](https://make.fun/c/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/rz7mong/makefun-news-image-20261127/reward.svg)](https://make.fun/c/news-image-20261127)

# News-image 27 November 2026 — The World in One Day

One day's news, drawn as one newspaper page: **Friday 27 November 2026**.
34 stories (3 leads + 12 small panels + 19 also), every one date-verified
against at least two independent sources. The page names the day, shows
the day's biggest outcomes first, and carries a DATE CHECK that states
exactly what happened that day -- and what did not.

## How it is made

The whole page is drawn in code (Python + PIL) in a single consistent
flat-vector editorial style: cream paper, navy, brick red, teal and ochre.
No photographs, no AI images. The world map is drawn from real Natural
Earth 110m coastline data (`land_data.py`, public domain), so every
continent reads as a world map; red numbered pins mark the story locations.

- `gen_image.py` -- the program. Draws the 1024x1024 page and writes it out.
- `main.py` -- the entry point. Copies the pre-built `entry.png` to the output directory (no drawing, no network).
- `entry.png` -- the pre-built page (deterministic output of `gen_image.py`).
- `land_data.py` -- simplified Natural Earth 110m land polygons (data).

## Run it

```sh
python3 gen_image.py            # rebuilds entry.png, writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 gen_image.py   # writes out/entry.png
python3 main.py                 # copies entry.png to /output/entry.png
```

The program is deterministic: two runs produce a byte-identical PNG.
Output is a 1024x1024 PNG under 1 MiB. No network access at runtime.

## Stories (34)

Leads: EU fails to agree a €45bn Ukraine loan after 14-hour talks;
New Zealand's vote ends hung (65 of 130 seats); stocks roar back
(S&P +1.6%, Nasdaq +2.3%). Plus 12 small panels and 19 more stories,
a stats strip, a region bar, a fields bar, a UTC timeline, a world map
with pins, and a DATE CHECK.

## Licence

MIT -- see `LICENSE`.
