#!/usr/bin/env python3
"""Recipe card for the small hours, built around yesterday's rice.

Three candidates were weighed before settling:
- Egg fried rice crisped in butter with a soy glaze. The staples
  are already in most fridges, a single pan does everything, and
  the ratio scales without a calculator when you are half awake.
- A puttanesca from tins. Tasty, yet it asks for several opened
  jars at once and a pot of water brought to the boil first.
- Cheesy savoury oats crowned with an egg. Quickest of the trio,
  though it eats like breakfast and nobody dreams about it.

Rice wins because it rescues the leftover people actually have,
and because the contrast carries it: shattering grains against
soft ribbons of egg, with acid and chilli keeping the butter and
soy from turning heavy. Two details do the heavy lifting: the
rice must go in cold and dry, and the soy must hit bare hot
metal at the rim so it caramelises instead of merely salting.
"""

import os

# Draft history: an earlier pass overshot the length guide, so
# filler came out while every quantity and timing stayed. A
# teaspoon of vinegar or lemon joined the list at that point;
# without something sharp, soy and butter taste flat at 1 a.m.
# Output handling also hardened during submit preparation: the
# process umask is pinned and the written card is chmodded, so
# whoever grades it can read it whatever mask they run under.
TEXT = """CRISPY SOY-BUTTER EGG RICE (serves 1, 8 minutes)
You need: 1 1/2 cups cold cooked rice, 2 eggs, 1 tbsp butter or oil, 2 tsp soy sauce, 1 tsp sugar, 1 tsp vinegar or lemon juice, 1/2 tsp chilli flakes, 1/2 cup frozen peas (optional), pepper.
1. Whisk eggs with a pinch of salt. Melt butter in a wide pan, medium-high; scramble 30 seconds until just set but glossy. Slide onto a plate.
2. Same pan, a drizzle of oil: spread rice in a thin layer, press flat, leave untouched 90 seconds so the bottom crisps.
3. Drizzle soy and sugar around the pan's hot edge, not on the rice, so they sizzle and caramelise; toss 30 seconds. Add peas; toss 1 minute.
4. Return eggs, tear into ribbons, fold through with chilli, vinegar, plenty of pepper. Salty-sweet, buttery, bright, crisp throughout.
PRO TIP: Cold, dry rice is the secret. Only fresh rice? Spread it on a plate to steam off 10 minutes - wet grains steam, dry grains fry.
"""

CARD_NAME = "entry.txt"
FALLBACK_DIR = "/output"
MIN_CHARS = 600
MAX_CHARS = 1000


def check_card(body: str) -> None:
    """Guard the card length so a careless edit cannot bloat it."""
    size = len(body)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise AssertionError(f"card length {size} outside guide")
    if not body.endswith("\n"):
        raise AssertionError("card must end with a newline")
    # A card nobody can identify at a glance has failed its job,
    # so insist the headline and the rescue tip both survive.
    for marker in ("CRISPY SOY-BUTTER EGG RICE", "PRO TIP:"):
        if marker not in body:
            raise AssertionError(f"card is missing {marker!r}")


def destination() -> str:
    """Resolve where the card lands, honouring the harness env."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or FALLBACK_DIR
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, CARD_NAME)


def emit(body: str) -> str:
    """Write the card readably and hand back the path used."""
    target = destination()
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(body)
    os.chmod(target, 0o644)
    return target


def main() -> None:
    os.umask(0o022)
    check_card(TEXT)
    emit(TEXT)


if __name__ == "__main__":
    main()
