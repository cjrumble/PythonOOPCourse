"""The plate -- now with computed & validated attributes via @property.

Day 4 · Properties, Dataclasses & SOLID

In Day 1 we stored ``self.price`` once, in __init__. But a price that's copied
into the object can go stale if the color ever changes. Today ``price`` becomes
a *computed* read-only property -- always derived from the color, never stale --
and ``color`` gets a *validated* setter that rejects unknown colors.
"""

from sushi.menu import MenuItem


class Plate:
    currency = "$"
    prices = {
        "red": 2.50, "blue": 3.50, "green": 4.50,
        "yellow": 5.50, "gold": 7.50,
    }

    def __init__(self, dish, color):
        if isinstance(dish, MenuItem):
            self.dish = dish
            self.item = dish.name
        else:
            self.dish = None
            self.item = dish
        self.color = color          # goes through the validated setter below
        self.extras = []

    # --- a VALIDATED setter: color must be on the price board -------------
    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, value):
        if value not in type(self).prices:
            known = ", ".join(type(self).prices)
            raise ValueError(f"Unknown plate color {value!r}. Known colors: {known}")
        self._color = value

    # --- a COMPUTED, read-only property: never stale ----------------------
    @property
    def price(self):
        """Always reflects the current color. No setter -> read-only."""
        return type(self).prices[self._color]

    # --- constructors / helpers (Day 2-3) ---------------------------------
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

    # --- data model -------------------------------------------------------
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
