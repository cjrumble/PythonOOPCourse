"""Day 2 exercises -- starter file.  Run:  python exercises/day2_exercises.py"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from sushi.plate import Plate
from sushi.belt import Belt


# Ex 1 (warm-up): Build the same plate three different ways (constructor,
#   Plate.nigiri, Plate.from_order) and confirm all three are == equal.

# Ex 2 (core): Add a @classmethod `Plate.dessert(name)` that always uses the
#   "green" plate. Add a @staticmethod `Plate.is_known_color(color)` returning
#   True/False. Explain in a comment why one is a classmethod and one static.

# Ex 3 (core): Give Belt a `__bool__` so an empty belt is falsy:
#   `if belt:` should be False when there are no plates.

# Ex 4 (core): Implement `Belt.cheapest()` and `Belt.dearest()` using the fact
#   that plates already sort by price (min()/max() work on iterables of plates).

# Ex 5 (challenge): Make Belt support `belt += plate` by adding `__iadd__`
#   (or rely on __add__). Decide what the right-hand side should accept.

# Ex 6 (judgement): We defined __eq__ on Plate, so Python made instances
#   unhashable until we added __hash__. In one comment, explain when you would
#   deliberately leave a class unhashable.
