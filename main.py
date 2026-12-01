"""Midnight Honey-Chilli Toast — entry for The Midnight Toast Recipe Contest.

Writes one short toast recipe (one slice of bread, four pantry
ingredients) to /output/entry.txt.
"""

import hashlib
import os

RECIPE = """Midnight Honey-Chilli Toast

Toast 1 thick slice of white bread until deeply golden and crisp at the edges. While it is still hot, spread 1 tbsp salted butter over the top and let it melt into every crumb. Drizzle 1 tbsp runny honey in slow ribbons, then scatter a pinch of chilli flakes and a pinch of flaky sea salt. The butter turns silky, the honey goes warm and sticky, and the chilli adds a gentle late-night heat. Eat it straight off the board, while the edges are still crackling."""

# Ingredients (4 pantry staples, bread is the base slice):
#   1. salted butter  2. honey  3. chilli flakes  4. flaky sea salt


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
