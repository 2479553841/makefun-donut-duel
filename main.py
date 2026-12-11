#!/usr/bin/env python3
"""Donut Duel entry: writes one donut recipe to /output/entry.txt.

program/v1 — the whole entry is the text this program writes. It reads
nothing from the network, the environment, or any file it does not ship.
"""

import os
import sys

RECIPE = """Brown-Butter Brioche Donuts with Vanilla-Bean Glaze - makes 12

Dough: 500g bread flour, 80g caster sugar, 10g instant yeast, 8g fine salt, 2 eggs (100g), 200ml whole milk, 60g brown butter, 1 tsp vanilla extract.
Glaze: 150g icing sugar, 30ml whole milk, 1 tsp vanilla-bean paste, pinch of salt.

1. Whisk flour, sugar, yeast and salt. Warm the milk to 38C, then whisk in the eggs and vanilla.
2. Mix to a shaggy dough, then knead 8 min until smooth. Beat in the brown butter a spoonful at a time; knead 5 min more until elastic and glossy.
3. Cover and rise 1 hr at 24C until doubled. Roll 1.5cm thick; cut 8cm rings with 2.5cm holes.
4. Proof 30 min until puffy. Fry in 5cm of oil at 175C, 60-75 sec per side, until deep gold.
5. Drain on a rack and cool 5 min. Whisk the glaze smooth, dip the tops, and rest 10 min to set."""

OUTPUT_DIR = "/output"


def main() -> int:
    text = RECIPE.strip() + "\n"
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 1000:
        print(f"entry is {len(text)} characters, must be 1-1000", file=sys.stderr)
        return 1
    out_dir = OUTPUT_DIR
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(encoded)
    os.chmod(path, 0o644)
    print(f"wrote {len(encoded)} bytes, {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
