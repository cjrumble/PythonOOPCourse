"""Menu items -- an inheritance hierarchy with an abstract base class.

Day 3 · Inheritance & Composition

A Nigiri IS-A MenuItem. A Roll IS-A MenuItem. That "is-a" relationship is what
inheritance is for. We make MenuItem *abstract*: it defines what every menu
item must be able to do (here, report its prep time) but refuses to be built
on its own. Subclasses fill in the blank.
"""

from abc import ABC, abstractmethod


class MenuItem(ABC):
    """Anything a chef can put on a plate. Abstract: cannot be instantiated."""

    def __init__(self, name, allergens=None):
        self.name = name
        self.allergens = list(allergens) if allergens else []

    @abstractmethod
    def prep_seconds(self):
        """How long the chef needs to make it. Each subclass answers its own way.

        Marked @abstractmethod: a subclass MUST override this, or it too stays
        abstract and can't be instantiated.
        """
        ...

    # A concrete method, shared by every subclass, built on top of the
    # abstract one. This is the payoff of inheritance: write shared behavior
    # once, in the base.
    def label(self):
        warn = f"  [allergens: {', '.join(self.allergens)}]" if self.allergens else ""
        return f"{self.name} · {type(self).__name__}{warn}"

    def __repr__(self):
        return f"{type(self).__name__}(name={self.name!r})"


class Nigiri(MenuItem):
    def __init__(self, fish, allergens=None):
        super().__init__(f"{fish} Nigiri", allergens or ["fish"])
        self.fish = fish

    def prep_seconds(self):
        return 40


class Roll(MenuItem):
    def __init__(self, name, pieces=6, allergens=None):
        super().__init__(name, allergens)
        self.pieces = pieces

    def prep_seconds(self):
        return 30 + 5 * self.pieces      # bigger rolls take longer


class Dessert(MenuItem):
    def prep_seconds(self):
        return 15
