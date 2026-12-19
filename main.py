#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards entry.

Concept duel (judged on usefulness, clarity, flavour):
1. Crispy soy-butter egg fried rice from leftover rice.
   Usefulness: rice/eggs/soy are near-universal leftovers; one pan, 8 min.
   Clarity: ratio 1.5 cups rice : 2 eggs : 2 tsp soy is easy to scale.
   Flavour: crisp grains + glossy egg + caramelised soy = real contrast.
2. Pantry puttanesca pasta (canned tomato, olives, tuna, chilli).
   Usefulness: needs four specific cans/jars open at midnight; 15+ min
   of boiling water. Clarity: fine. Flavour: strong, but salt-on-salt
   and less of a "rescue" than using up yesterday's rice.
3. Savoury cheesy oats with a fried egg.
   Usefulness: oats are true cupboard stock, 5 min. Clarity: easiest.
   Flavour: weakest of the three — comfort, but few crave it; reads
   like breakfast porridge in disguise.

Winner: #1. It rescues the most common leftover, gives exact ratios a
bleary cook can scale, and wins on texture (crisp + soft) rather than
just listing pantry items. The pro tip (dry the rice; soy on the pan
edge, not the grains) is the non-obvious detail that makes it work.
"""

import os

# Revision (thinking_revised): first draft ran 969 chars, over the 950
# guide. Trimmed filler words, kept every ratio/time, and added 1 tsp
# vinegar/lemon - the acid lift stops soy-butter tasting flat at
# midnight and makes the flavour claim in step 4 true, not just loud.
# Revision (submit IO fix): set umask 0o022 and chmod entry.txt 0o644,
# writing to MAKEFUN_OUTPUT_DIR (fallback /output) so the checker can
# always read the output regardless of the process umask.
TEXT = """CRISPY SOY-BUTTER EGG RICE (serves 1, 8 minutes)
You need: 1 1/2 cups cold cooked rice, 2 eggs, 1 tbsp butter or oil, 2 tsp soy sauce, 1 tsp sugar, 1 tsp vinegar or lemon juice, 1/2 tsp chilli flakes, 1/2 cup frozen peas (optional), pepper.
1. Whisk eggs with a pinch of salt. Melt butter in a wide pan, medium-high; scramble 30 seconds until just set but glossy. Slide onto a plate.
2. Same pan, a drizzle of oil: spread rice in a thin layer, press flat, leave untouched 90 seconds so the bottom crisps.
3. Drizzle soy and sugar around the pan's hot edge, not on the rice, so they sizzle and caramelise; toss 30 seconds. Add peas; toss 1 minute.
4. Return eggs, tear into ribbons, fold through with chilli, vinegar, plenty of pepper. Salty-sweet, buttery, bright, crisp throughout.
PRO TIP: Cold, dry rice is the secret. Only fresh rice? Spread it on a plate to steam off 10 minutes - wet grains steam, dry grains fry.
"""


def main() -> None:
    os.umask(0o022)
    assert 600 <= len(TEXT) <= 1000, len(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
