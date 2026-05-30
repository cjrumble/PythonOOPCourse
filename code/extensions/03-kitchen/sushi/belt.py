"""The conveyor belt -- a custom class that behaves like a native sequence.

Day 2 · Methods & the Data Model

A ``Belt`` holds many ``Plate`` objects. We *could* just use a list. But by
implementing a handful of dunder methods, our own class plugs straight into
Python's syntax: ``len(belt)``, ``belt[0]``, ``belt[1:3]``, ``for p in belt``,
``plate in belt``, ``sorted(belt)``, and ``belt + other_belt`` all just work.

This is the moment OOP 'clicks': you're not learning new syntax, you're
teaching YOUR objects the syntax Python already has.
"""

from sushi.plate import Plate


class Belt:
    def __init__(self, plates=None):
        # Defensive copy so the caller's list and ours don't get tangled.
        self.plates = list(plates) if plates is not None else []

    # --- ordinary instance methods ----------------------------------------
    def add(self, plate):
        self.plates.append(plate)
        return self

    def total(self):
        return sum(plate.price for plate in self.plates)

    # --- the sequence protocol --------------------------------------------
    def __len__(self):
        """Enables len(belt)."""
        return len(self.plates)

    def __getitem__(self, index):
        """Enables belt[0] AND belt[1:3] (slicing) -- and even iteration as a
        fallback. We return a Belt for slices so the result is still a Belt."""
        if isinstance(index, slice):
            return Belt(self.plates[index])
        return self.plates[index]

    def __iter__(self):
        """Enables 'for plate in belt'."""
        return iter(self.plates)

    # --- an INFINITE view: plates loop forever (Extension 2) --------------
    def cycle(self):
        """A generator that yields plates forever, looping back to the start.

        Kept SEPARATE from __iter__ on purpose. __iter__ must terminate so that
        len(), list(), sorted(), and 'for p in belt' still behave; cycle() is
        the opt-in infinite view. It reads self.plates fresh each lap, so plates
        added after cycling starts appear on the next lap (a live view, unlike
        itertools.cycle which snapshots).
        """
        if not self.plates:
            raise ValueError("Cannot cycle an empty belt")
        while True:
            for plate in self.plates:
                yield plate

    def __contains__(self, needle):
        """Enables 'x in belt'. Accepts a Plate OR an item name string."""
        if isinstance(needle, Plate):
            return needle in self.plates
        return any(plate.item == needle for plate in self.plates)

    def __add__(self, other):
        """Enables belt_a + belt_b -> a new combined Belt."""
        if not isinstance(other, Belt):
            return NotImplemented
        return Belt(self.plates + other.plates)

    # --- representations ---------------------------------------------------
    def __repr__(self):
        return f"Belt({self.plates!r})"

    def __str__(self):
        return f"Belt of {len(self)} plates — total {Plate.format_money(self.total())}"
