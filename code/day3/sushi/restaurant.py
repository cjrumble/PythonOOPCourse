"""Composition in the large -- objects made of other objects.

Day 3 · Inheritance & Composition

  * A Diner HAS-MANY plates (a tray).
  * A Restaurant HAS-A belt (has-one) and HAS-MANY diners (has-many).

None of these are *kinds of* each other, so none inherit. They're assembled
from parts. That is composition: the quiet workhorse of real OOP design.
"""

from sushi.belt import Belt


class Diner:
    """A customer. HAS-MANY plates on their tray."""

    def __init__(self, name):
        self.name = name
        self.tray = []                # own list per diner (no shared-state trap)

    def take(self, plate):
        self.tray.append(plate)
        return self

    def bill(self):
        return sum(plate.price for plate in self.tray)

    def __repr__(self):
        return f"Diner(name={self.name!r}, plates={len(self.tray)})"


class Restaurant:
    """HAS-A belt (one) and HAS-MANY diners."""

    def __init__(self, name, belt=None):
        self.name = name
        self.belt = belt if belt is not None else Belt()   # has-one
        self.diners = []                                    # has-many

    def seat(self, diner):
        self.diners.append(diner)
        return diner

    def takings(self):
        return sum(diner.bill() for diner in self.diners)

    def __repr__(self):
        return (f"Restaurant(name={self.name!r}, "
                f"diners={len(self.diners)}, belt={len(self.belt)} plates)")
