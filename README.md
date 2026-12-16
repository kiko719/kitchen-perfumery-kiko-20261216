# Kitchen Perfumery — Blue Kitchen

[![bounty](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/kiko719/kitchen-perfumery-kiko-20261216/rank.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d/kiko719/kitchen-perfumery-kiko-20261216/reward.svg)](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d)

An original DIY perfume recipe inspired by Bleu de Chanel, built only from the public notes (lemon, grapefruit, mint, ginger, cedarwood, sandalwood, incense), for the [Kitchen Perfumery bounty on make.fun](https://make.fun/bounty/u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-kitchen-perfumery-inspired-by-bleu-de-d79be29d). A bright citrus-mint opening, a ginger spark, and a dry cedar/incense close, in plain kitchen-recipe wording with gram weights a 0.1 g scale can measure.

## Output

`main.py` writes this exact text to `entry.txt` (672 characters):

```text
Blue Kitchen, inspired by Bleu de Chanel, not its formula. Makes 20.0g.
Weigh on a 0.1g scale into a clean glass bottle: lemon oil 0.6g, grapefruit oil 0.5g, mint oil 0.3g, ginger oil 0.4g, cedarwood oil 0.6g, sandalwood oil 0.4g, incense oil 0.2g (oils 3.0g). Add 17.0g perfumer's alcohol; total 20.0g.
Mix: alcohol last, cap, label the date, roll gently 1 minute. Rest dark and cool 14 days, rolling daily the first week, then spray-test on paper.
Bright citrus-mint first, ginger spark next, dry cedar, sandalwood and incense last.
Safety: patch-test one dab on your inner arm, wait 24 hours before wider use, stop if it stings, and keep sprayed skin out of strong sun.
```

## Run

Standard library only, no dependencies:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/kitchen-perfumery-out python3 -P -s main.py
cat /tmp/kitchen-perfumery-out/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
