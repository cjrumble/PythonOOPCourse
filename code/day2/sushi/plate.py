"""Core data for the sushi-conveyor restaurant simulator.

Day 2 · Methods & the Data Model
================================

Day 1 gave us a ``Plate`` that stores data. Today we make it *do stuff* and,
more importantly, we wire it into Python itself so plates behave like native
values: they print nicely, compare as equal, sort by price, and can be dropped
into sets and dicts.

New today:
    * three flavors of method      -> instance / classmethod / staticmethod
    * alternate constructors        -> ``Plate.nigiri(...)``, ``Plate.from_order(...)``
    * data-model (dunder) methods   -> __str__, __eq__, __hash__, __lt__
"""


class Plate:
    """A single color-coded plate traveling on the conveyor belt."""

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
        self.item = item
        self.color = color
        self.price = type(self).prices[color]
        self.extras = []

    # --- 1) INSTANCE methods: act on one plate (need self) -----------------
    def add_extra(self, extra):
        """Add a topping such as ``"wasabi"`` to THIS plate."""
        self.extras.append(extra)
        return self  # returning self lets you chain: plate.add_extra(..).add_extra(..)

    # --- 2) CLASS methods: alternate constructors (need the class, cls) ----
    @classmethod
    def from_order(cls, text):
        """Build a plate from a ticket like ``"gold: Sea Urchin Gunkan"``.

        A classmethod receives the class as ``cls`` and returns a new instance.
        It's the Pythonic way to offer *more than one way* to build an object.
        """
        color, _, item = text.partition(":")
        return cls(item.strip(), color.strip())

    @classmethod
    def nigiri(cls, fish, color="red"):
        """Convenience constructor: ``Plate.nigiri("Salmon")``."""
        return cls(f"{fish} Nigiri", color)

    # --- 3) STATIC methods: a utility that needs neither self nor cls ------
    @staticmethod
    def format_money(amount, currency="$"):
        """Pure helper. Lives on the class because it belongs here logically,
        but it touches no instance and no class state."""
        return f"{currency}{amount:.2f}"

    # --- Data model: make a Plate a well-behaved Python value -------------
    def __repr__(self):
        extras = f" + {', '.join(self.extras)}" if self.extras else ""
        return (
            f"Plate(item={self.item!r}, color={self.color!r}, "
            f"price={self.currency}{self.price:.2f}{extras})"
        )

    def __str__(self):
        """Friendly, human-facing text -- what print() shows to a diner."""
        extras = f" (+{', '.join(self.extras)})" if self.extras else ""
        return f"{self.item} on a {self.color} plate{extras} — {self.format_money(self.price, self.currency)}"

    def __eq__(self, other):
        """Two plates are 'the same' if they carry the same item and color."""
        if not isinstance(other, Plate):
            return NotImplemented
        return (self.item, self.color) == (other.item, other.color)

    def __hash__(self):
        """Because we defined __eq__, we must define __hash__ to stay usable
        in sets and as dict keys. Hash the same fields equality uses."""
        return hash((self.item, self.color))

    def __lt__(self, other):
        """'Less than' means cheaper, so sorting a belt sorts by price."""
        if not isinstance(other, Plate):
            return NotImplemented
        return self.price < other.price
