"""The plate -- now COMPOSES a menu item (has-a), instead of being subclassed.

Day 3 · Inheritance & Composition

A plate is not a *kind of* dish, and a gold plate is not a *kind of* plate that
deserves its own class. A plate HAS-A dish and HAS-A color. That's composition,
and it's why we don't end up with GoldNigiriPlate, RedRollPlate, and forty
other subclasses. Composition keeps the combinations in data, not in classes.
"""

from sushi.menu import MenuItem


class Plate:
    currency = "$"
    prices = {
        "red": 2.50, "blue": 3.50, "green": 4.50,
        "yellow": 5.50, "gold": 7.50,
    }

    def __init__(self, dish, color):
        # Composition: the plate HAS-A dish. Accept a MenuItem, or a plain
        # string for convenience (we wrap nothing -- just store the name).
        if isinstance(dish, MenuItem):
            self.dish = dish
            self.item = dish.name
        else:
            self.dish = None
            self.item = dish
        self.color = color
        self.price = type(self).prices[color]
        self.extras = []

    # --- alternate constructors that build the right composed dish --------
    @classmethod
    def nigiri(cls, fish, color="red"):
        from sushi.menu import Nigiri
        return cls(Nigiri(fish), color)

    @classmethod
    def roll(cls, name, color="blue", pieces=6):
        from sushi.menu import Roll
        return cls(Roll(name, pieces=pieces), color)

    @classmethod
    def from_order(cls, text):
        color, _, item = text.partition(":")
        return cls(item.strip(), color.strip())

    @staticmethod
    def format_money(amount, currency="$"):
        return f"{currency}{amount:.2f}"

    def add_extra(self, extra):
        self.extras.append(extra)
        return self

    # --- data model (from Day 2) ------------------------------------------
    def __repr__(self):
        extras = f" + {', '.join(self.extras)}" if self.extras else ""
        return (f"Plate(item={self.item!r}, color={self.color!r}, "
                f"price={self.currency}{self.price:.2f}{extras})")

    def __str__(self):
        extras = f" (+{', '.join(self.extras)})" if self.extras else ""
        return f"{self.item} on a {self.color} plate{extras} — {self.format_money(self.price)}"

    def __eq__(self, other):
        if not isinstance(other, Plate):
            return NotImplemented
        return (self.item, self.color) == (other.item, other.color)

    def __hash__(self):
        return hash((self.item, self.color))

    def __lt__(self, other):
        if not isinstance(other, Plate):
            return NotImplemented
        return self.price < other.price
