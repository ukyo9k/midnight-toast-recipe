"""Midnight Honey-Chilli Toast — assemble the recipe from named parts.

Each step of the recipe is kept as its own named string so the text can
be read, checked and rearranged without touching the wording itself.
The assembled entry is written to /output/entry.txt with no trailing
newline, exactly as the contest expects it.
"""

from pathlib import Path


TITLE = "Midnight Honey-Chilli Toast"

BREAD_STEP = (
    "Toast 1 thick slice of white bread until deeply golden "
    "and crisp at the edges."
)

SPREAD_STEP = (
    "While it is still hot, spread 1 tbsp salted butter over "
    "the top and let it melt into every crumb."
)

DRIZZLE_STEP = (
    "Drizzle 1 tbsp runny honey in slow ribbons, then scatter "
    "a pinch of chilli flakes and a pinch of flaky sea salt."
)

FINISH_STEP = (
    "The butter turns silky, the honey goes warm and sticky, "
    "and the chilli adds a gentle late-night heat. "
    "Eat it straight off the board, while the edges are still crackling."
)


def build_entry() -> str:
    """Join the title and the four recipe steps into the final text."""
    body = " ".join([BREAD_STEP, SPREAD_STEP, DRIZZLE_STEP, FINISH_STEP])
    text = TITLE + "\n\n" + body
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of range"
    return text


def main() -> None:
    entry = build_entry()
    # Guard: never write an over-long entry — refuse instead of truncating.
    if len(entry) > 600:
        raise ValueError(f"refusing to write entry of {len(entry)} chars (> 600)")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(entry, encoding="utf-8")
    print(f"Wrote {len(entry)} characters to {output_path}")


if __name__ == "__main__":
    main()
