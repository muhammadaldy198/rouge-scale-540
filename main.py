# SPDX-License-Identifier: MIT
"""Write the Baccarat Rouge 540 home recipe to /output/entry.txt."""

import os

TEXT = (
    "Scale-checked grams, 10g at 15%: buy from a perfumery supplier ambroxan 10% "
    "solution, cedarwood oil, fir balsam absolute, oakmoss absolute, sugar cane "
    "accord, amberwood oil, ambergris tincture, jasmine sambac absolute, saffron "
    "tincture, perfumer's alcohol. Stand a dark vial on a 0.01g scale, tare it, "
    "add each material and tare again between additions: ambroxan 0.45g, "
    "cedarwood 0.15g, fir balsam 0.12g, oakmoss 0.08g, sugar cane 0.15g; "
    "amberwood 0.30g, ambergris 0.15g; jasmine 0.03g, saffron tincture 0.07g "
    "last, tiny so it sparkles, not medicinal. Materials 1.50g in 8.50g alcohol "
    "= 10.00g at 15%; sealed bottle, rest dark 4 weeks at 18-22C, turn weekly. "
    "Weighing beats drop size: a standard pipette drop varies, a gram does not. "
    "Chill 4C 24h, coffee-filter into a dark spray bottle. Patch-test forearm "
    "24h; two sprays on pulse points, keep from eyes and flame; store capped "
    "dark upright; settled when clear and amberwood reads first on a blotter, "
    "saffron behind."
)


def main() -> None:
    path = "/output/entry.txt"
    # ponytail: the sandbox supplies /output; makedirs keeps a clean local run working too
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)  # no trailing newline: the recipe ends at its last instruction


if __name__ == "__main__":
    main()
