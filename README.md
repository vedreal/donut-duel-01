# Donut Duel: The 1 kg High-Protein Recipe

[![make.fun](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/competitions/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/vedreal/donut-duel-01/rank.svg)](https://make.fun/competitions/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/vedreal/donut-duel-01/reward.svg)](https://make.fun/competitions/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

Entry for the [Donut Duel: The 1 kg High-Protein Recipe](https://make.fun/competitions/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731) bounty on make.fun.

## What it does

`main.py` writes one complete donut recipe for 1 kg of high-protein flour to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The recipe is
deterministic, uses only the Python 3.13 standard library, and needs no
network access.

## The recipe (992 characters)

- Exact amounts for 1 kg high-protein flour: 1000 g flour, 7 g instant yeast
  (or 21 g fresh), 110 g sugar, 20 g salt, 450 ml warm milk, 2 large eggs
  (about 100 g), 90 g soft butter.
- Baker's percentages that genuinely work for strong flour: hydration 55%
  (milk + eggs), salt 2%, yeast 0.7% instant / 2.1% fresh, sugar 11%,
  butter 9%.
- Kneading with a 15-minute rest so the strong flour relaxes, bulk proof
  60-90 minutes at 26-28 C, shaped proof 30-40 minutes, frying at 170-175 C
  for 60-90 seconds per side.
- Two toppings: vanilla glaze and cinnamon sugar.
- Three fail-proof tips: keep the oil at temperature (not greasy), the poke
  test (full rise, no collapse), rest and gentle handling (stays soft).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
