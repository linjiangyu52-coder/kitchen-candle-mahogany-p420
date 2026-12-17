"""Kitchen candle recipe card: an original inspired-by Mahogany Teakwood blend.

Writes the recipe text to /output/entry.txt for the make.fun harness.
The amounts are whole grams a kitchen scale can weigh, and the program
checks the card against the 1000-character cap before writing it.
"""
import os

# One 200 g candle: 185 g wax + 15 g fragrance = 200 g fill, about 8% load.
WAX_G = 185
FRAGRANCE_G = {"mahogany": 6, "black teakwood": 4, "dark oak": 3,
               "frosted lavender": 2}

RECIPE = """Pantry-Scale Mahogany Teakwood Candle (original inspired-by blend)

One 200 g candle, 70 mm jar, from the public notes only: rich mahogany,
black teakwood, dark oak, frosted lavender. My blend, not the brand's
formula: woods carry it, lavender frosts it.

Weigh: 185 g soy-coconut wax; 15 g fragrance (8% load): 6 g mahogany,
4 g black teakwood, 3 g dark oak, 2 g frosted lavender; one CD-10 wick
on a sticker, dead centre.

1. Melt wax in a jug in simmering water to 75 C, stirring occasionally;
   never over direct flame.
2. Off heat, cool to 65 C, add all fragrance, stir slowly 2 minutes so
   the lavender binds instead of flashing off.
3. At 55-60 C pour in a thin stream, tap jar to pop bubbles, centre wick
   with chopsticks across the rim.
4. Cool 24 hours undisturbed, trim wick to 5 mm, lid on, cure 10 days
   before lighting; soy needs it for full throw.

Burn safely: first burn 2-3 hours till the melt pool reaches the glass,
never over 4 hours, snuff - never blow out - the flame.
"""


def check(text: str) -> None:
    """Fail loudly if the card breaks the gate or the amounts stop adding up."""
    assert sum(FRAGRANCE_G.values()) == 15
    assert WAX_G + sum(FRAGRANCE_G.values()) == 200
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, cap is 1000"
    for note in FRAGRANCE_G:
        assert note in text, f"missing public note: {note}"


def main() -> None:
    text = RECIPE.strip() + "\n"
    check(text)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} chars, "
          f"{WAX_G} g wax + {sum(FRAGRANCE_G.values())} g fragrance")


if __name__ == "__main__":
    main()
