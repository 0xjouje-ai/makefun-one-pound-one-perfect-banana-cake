"""One Pound, One Perfect Banana Cake.

Writes the complete classic banana cake recipe (one pound each of
flour, butter, sugar, eggs and very ripe bananas, every amount in
pounds and grams) to /output/entry.txt. Pure standard library, no
network access, no input files: the recipe is embedded below.
"""

import os

ENTRY = """ONE POUND, ONE PERFECT BANANA CAKE

Heat oven to 175C (350F). Butter and flour a 23cm round tin; line the base.
Mash 1 lb (454g) very ripe bananas, skins almost black.
Cream 1 lb (454g) butter with 1 lb (454g) sugar 4-5 min until pale and fluffy.
Beat in 1 lb (454g) eggs (about 8), one at a time, then stir in the bananas and 2 tsp vanilla.
Fold in 1 lb (454g) self-raising flour and 1 tsp salt in two batches; stop when no flour shows.
Bake 55-65 min until deep golden and a skewer comes out clean; foil it if it browns early.
Cool 15 min in the tin, then turn out. Serve warm: tender golden crumb, buttery edges, deep banana aroma.

VARIATIONS: add 100g dark chocolate chunks. Or swap vanilla for 1 tsp cinnamon and a pinch of nutmeg.
TIPS: Use black-skinned bananas: their moisture keeps the crumb soft and their flavour comes through - pale bananas bake dry and bland. Cream butter and sugar fully; the trapped air gives an even rise. Fold gently and never overmix, or the crumb turns tough."""


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
