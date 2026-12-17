[![make.fun · u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![rank](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/ponorogo/iced-matcha-grams/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)
[![reward](https://make.fun/badge/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0/ponorogo/iced-matcha-grams/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0)

# The Perfect Iced Matcha Latte in Grams

A short, simple DIY iced matcha latte recipe with every quantity in grams: ceremonial matcha, water, milk, and sweetener, plus plain whisking and layering steps and one sharp temperature tip.

## Recipe summary

Ratio **4 g matcha : 60 g water : 150 g milk : 12 g simple syrup**, with 120 g large ice cubes, in a 350 ml glass.

- Sift 4 g ceremonial matcha; whisk with 15 g of the 75°C (167°F) water into a paste, then add the remaining 45 g and whisk in an M/W motion for 20–30 seconds until glossy and foamy.
- Stir 12 g simple syrup (or 10 g agave) into 150 g cold whole milk, add the ice, and pour the matcha slowly over a large cube so it layers over the milk.
- Sharp tip: never use boiling water — 75°C keeps matcha sweet and vivid, 100°C makes it bitter and dull; large cubes chill with less melt.

Adjustments: stronger = 5 g matcha with 70 g water; less sweet = 6 g syrup; richer = swap 30 g milk for 30 g cream.

## Running it

`main.py` is deterministic, standard-library-only Python. It writes the exact recipe text to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or to `/output/entry.txt` when that environment variable is not set:

```sh
python3 main.py
```
