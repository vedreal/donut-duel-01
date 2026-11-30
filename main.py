#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).

Deterministic, stdlib only, no network, no randomness.
"""

import os

RECIPE = """Fluffy High-Protein Donuts (24 donuts)
Mix 1000 g high-protein flour, 7 g instant yeast (or 21 g fresh), 110 g sugar and 20 g salt. Add 450 ml warm milk (35 C) and 2 large eggs (about 100 g). Knead 8 minutes, rest 15 minutes so strong flour relaxes, then knead in 90 g soft butter for 8-10 minutes until smooth. Cover, proof 60-90 minutes at 26-28 C until doubled. Roll 1.5 cm thick, cut rings, and proof 30-40 minutes until puffy. Fry in oil at 170-175 C, 60-90 seconds per side, until deep golden. Drain on a wire rack.
Toppings: 1) Vanilla glaze: 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla, whisked silky-smooth. 2) Cinnamon sugar: toss warm donuts in 100 g sugar + 2 tsp cinnamon.
Fail-proof tips: 1) Keep the oil at 170-175 C with a thermometer; cool oil soaks in and makes greasy donuts. 2) Poke test before frying: the dough springs back slowly when ready; over-proofed donuts collapse. 3) Rest the dough and handle it gently after kneading, so the donuts stay pillowy, never tough."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
