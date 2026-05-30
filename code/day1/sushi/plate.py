"""Core data for the sushi-conveyor restaurant simulator.

Day 1 · Classes & Instances
===========================

On a *kaiten-zushi* (conveyor-belt sushi) belt, plates of food trundle past
the diners on a loop. The clever bit is the pricing: the *color* of the plate
tells you how much it costs. A red plate is the cheap everyday stuff; a gold
plate is the chef showing off. At the end of the meal, the staff count your
stack of empty plates by color and add up the bill.

That single sentence -- "a plate has an item, a color, and a price" -- is the
seed of our whole simulator. This module turns that idea into a real Python
class instead of a fragile dictionary.

Concepts introduced here (and nowhere earlier than they're needed):
    * ``class`` and ``__init__``            -> defining a class, building instances
    * ``self``                              -> the instance talking about itself
    * instance attributes vs class attrs    -> per-plate data vs shared data
    * the mutable-class-attribute trap       -> why ``self.extras = []`` lives in __init__
    * ``__repr__``                           -> an object that describes itself usefully
"""


class Plate:
    """A single color-coded plate traveling on the conveyor belt.

    The color decides the price, so once you know the color you know what
    the plate costs. Each plate also carries one sushi item and an (initially
    empty) list of extras such as wasabi or pickled ginger.
    """

    # --- Class attributes --------------------------------------------------
    # These are shared by EVERY plate. There is one currency for the whole
    # restaurant, and one color->price board on the wall that every plate
    # reads from. So they belong to the class, not to each individual plate.
    currency = "$"
    prices = {
        "red": 2.50,
        "blue": 3.50,
        "green": 4.50,
        "yellow": 5.50,
        "gold": 7.50,
    }

    # --- Instance setup ----------------------------------------------------
    def __init__(self, item, color):
        # ``self`` IS the new plate. Everything we attach to ``self`` becomes
        # that plate's own private data -- its instance attributes.
        self.item = item
        self.color = color
        # We read the shared price board (a class attribute) to work out THIS
        # plate's price, then store it on the instance.
        self.price = type(self).prices[color]
        # CRUCIAL: each plate gets its OWN fresh, empty list. If this lived up
        # in the class body as ``extras = []`` instead, every plate in the
        # restaurant would secretly share ONE list. See exercises/the_trap.py.
        self.extras = []

    def add_extra(self, extra):
        """Add a topping such as ``"wasabi"`` to this plate.

        A tiny taste of a method -- behavior living right next to the data it
        works on. We go deep on methods on Day 2; for now just notice that the
        method reaches into ``self`` to change this plate and no other.
        """
        self.extras.append(extra)

    # --- Making the plate describe itself ---------------------------------
    def __repr__(self):
        """Return a useful, unambiguous representation of the plate.

        Without this, printing a plate shows something like
        ``<sushi.plate.Plate object at 0x10f3a9d90>`` -- technically true,
        utterly useless. With it, you can ``print(plate)`` and actually see
        what's on the belt.
        """
        extras = f" + {', '.join(self.extras)}" if self.extras else ""
        return (
            f"Plate(item={self.item!r}, color={self.color!r}, "
            f"price={self.currency}{self.price:.2f}{extras})"
        )
