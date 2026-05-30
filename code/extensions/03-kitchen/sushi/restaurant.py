"""Diners, orders, and the restaurant -- composition + injected pricing.

Day 4 · Properties, Dataclasses & SOLID
"""

from dataclasses import dataclass, field

from sushi.belt import Belt
from sushi.pricing import PricingPolicy, StandardPricing


@dataclass
class Order:
    """A dataclass: __init__/__repr__/__eq__ generated for free.

    ``field(default_factory=list)`` is exactly the Day 1 mutable-default trap --
    solved properly by the standard library. Each Order gets its own list.
    """
    diner: str
    plates: list = field(default_factory=list)

    def add(self, plate):
        self.plates.append(plate)
        return self


class Diner:
    """A customer. HAS-MANY plates, and a running tab."""

    def __init__(self, name):
        self.name = name
        self.tray = []
        self.charges = []          # what we actually charged for each plate

    def take(self, plate, charge=None):
        self.tray.append(plate)
        # default to the board price if no policy-adjusted charge is given
        self.charges.append(plate.price if charge is None else charge)
        return self

    def bill(self):
        return sum(self.charges)

    def __repr__(self):
        return f"Diner(name={self.name!r}, plates={len(self.tray)})"


class Restaurant:
    """HAS-A belt, HAS-MANY diners, and DEPENDS ON an abstract PricingPolicy."""

    def __init__(self, name, belt=None, pricing=None):
        self.name = name
        self.belt = belt if belt is not None else Belt()
        self.diners = []
        # Dependency Inversion: depend on the abstraction, inject the concrete.
        self.pricing = pricing if pricing is not None else StandardPricing()

    def seat(self, diner):
        self.diners.append(diner)
        return diner

    def charge(self, plate, hour):
        return self.pricing.price_for(plate, hour)

    def takings(self):
        return sum(diner.bill() for diner in self.diners)

    def __repr__(self):
        return (f"Restaurant(name={self.name!r}, diners={len(self.diners)}, "
                f"belt={len(self.belt)} plates, pricing={type(self.pricing).__name__})")
