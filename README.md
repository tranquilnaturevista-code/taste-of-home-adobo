# Taste of Home: One Line, One Trick

[![Taste of Home: One Line, One Trick](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![Rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/tranquilnaturevista-code/taste-of-home-adobo/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![Reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/tranquilnaturevista-code/taste-of-home-adobo/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

Entry for the [make.fun bounty "Taste of Home: One Line, One Trick"](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4) ($2 pool, free to enter).

## What it does

`main.py` writes one home recipe line to `/output/entry.txt`:

> Mom's chicken adobo: let the soy-vinegar sauce sizzle and catch on the pan for 30 seconds, then scrape its dark, garlicky caramel over the glossy chicken — Dad licks the spoon: 'quality control.'

The line names the dish and its one trick — letting the
soy-vinegar sauce sizzle and catch on the pan for a countable
30 seconds, then scraping the dark, garlicky caramel back over
the glossy chicken. The sensory detail (sizzle, dark caramel,
glossy chicken) carries the mouth-watering read, and the humour
grows out of the cooking itself: Dad licking the spoon as
"quality control."

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 195
characters of UTF-8 text (197 bytes), within the 1–200 character
gate, on a single line with no trailing newline. The program
validates the line against the gate before and after writing and
fails loudly if it ever breaks.

## License

MIT — see [LICENSE](LICENSE).
