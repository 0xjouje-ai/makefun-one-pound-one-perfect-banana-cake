"""One Pound, One Perfect Banana Cake.

Writes the complete classic banana cake recipe (one pound each of
flour, butter, sugar, eggs and very ripe bananas, every amount in
pounds and grams) to /output/entry.txt. Pure standard library, no
network access, no input files: the recipe is embedded below.

The recipe is built from named sections rather than one bare string
literal, so each part can be revised on its own: the steps carry the
method (times, temperatures, pan, doneness signs), VARIATIONS holds
the two variation ideas, and TIPS holds the three fail-proof tips
(moist crumb, even rise, banana flavour). The joined text must stay
at or under 1000 characters, the gate's cap.
"""

import os

TITLE = "ONE POUND, ONE PERFECT BANANA CAKE"

# Method, in the order a first-time baker follows it. Every amount is
# given in pounds and grams; every step names its time or temperature.
STEPS = [
    "Heat oven to 175C (350F). Butter and flour a 23cm tin; line the base.",
    "Mash 1 lb (454g) very ripe bananas, skins almost black; keep a few lumps.",
    "Cream 1 lb (454g) butter with 1 lb (454g) sugar 4-5 min until pale and fluffy.",
    "Beat in 1 lb (454g) eggs (about 8 large), one at a time, then stir in the bananas and 2 tsp vanilla.",
    "Fold in 1 lb (454g) self-raising flour and 1 tsp salt in two batches; stop when no flour shows.",
    "Bake 55-65 min until deep golden, springy, and a skewer comes out clean; foil if it browns early.",
    "Cool 15 min, then serve warm: tender golden crumb, deep banana aroma.",
]

# Two variations that stay on the five-pound cake but change it
# genuinely: chocolate chunks, and a spiced crumb instead of vanilla.
VARIATIONS = (
    "VARIATIONS: fold in 100g dark chocolate chunks. "
    "Or swap vanilla for 1 tsp cinnamon and a pinch of nutmeg."
)

# Three fail-proof tips, one per risk: black-skinned bananas for a
# moist crumb and flavour that comes through, full creaming for an
# even rise, gentle folding so the crumb never turns tough.
TIPS = (
    "TIPS: Use black-skinned bananas: their moisture keeps the crumb "
    "soft and their flavour comes through - pale bananas bake dry and "
    "bland. Cream butter and sugar fully; the trapped air gives an "
    "even rise. Fold gently and never overmix, or the crumb turns tough."
)

ENTRY = TITLE + "\n\n" + "\n".join(STEPS) + "\n\n" + VARIATIONS + "\n" + TIPS

assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, over the 1000 cap"


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
