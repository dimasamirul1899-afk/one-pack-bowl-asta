#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe (one pack) to
/output/entry.txt. Deterministic: no clock, no randomness, no network.
"""

import os

RECIPE = """SAMBAL-LIME CHICKEN NOODLE BOWL -- one pack, upgraded.
Broth boost: 1 tsp chicken bouillon powder + 1 tsp sambal oelek + 1 tsp kecap manis + 1 tsp lime juice, stirred into the seasoning.
Protein: 1 egg, soft-boiled 6 min; 60 g shredded roast chicken.
Veg: 40 g baby spinach + 3 sliced spring onions.
Toppings: 1 tsp fried shallots + 1 tsp chilli oil + 1 tsp toasted sesame seeds + 1 lime wedge.
Cook: boil 500 ml water on high; add noodles, cook 2 min. Add spinach, cook 1 min more. Drain, keeping 120 ml broth; stir in seasoning + boost. Top with chicken, halved egg, spring onions, shallots, chilli oil and sesame; squeeze the lime over.
Variations: (1) Peanut: swap kecap for 1 tbsp peanut butter + extra lime. (2) Veggie: swap chicken for 80 g fried tofu + mushrooms.
Tips: (1) Undercook noodles 30 sec -- they finish in the hot broth, never soggy. (2) Taste the broth before adding more salt. (3) Add lime and chilli oil last so acid and heat stay bright."""

OUTPUT = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
