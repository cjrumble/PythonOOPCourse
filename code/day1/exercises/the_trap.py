"""The mutable-class-attribute trap -- run me with:  python the_trap.py

This file deliberately contains THE classic Day 1 bug. Run it, watch it
misbehave, then read the explanation at the bottom. This is the single most
common mistake new class-writers make, and you will hit it for real within a
week if you don't meet it here first.
"""


class BrokenPlate:
    currency = "$"

    # !!! THE BUG !!!
    # ``extras`` is defined in the CLASS BODY, so there is exactly ONE list,
    # shared by every BrokenPlate ever created. Adding wasabi to one plate
    # adds it to ALL of them.
    extras = []

    def __init__(self, item, color):
        self.item = item
        self.color = color

    def add_extra(self, extra):
        self.extras.append(extra)   # mutates the SHARED class list

    def __repr__(self):
        extras = f" + {', '.join(self.extras)}" if self.extras else ""
        return f"BrokenPlate(item={self.item!r}{extras})"


def show_the_bug():
    print("--- The BROKEN version ---")
    salmon = BrokenPlate("Salmon Nigiri", "red")
    tuna = BrokenPlate("Tuna Roll", "blue")

    salmon.add_extra("wasabi")          # we only touched the salmon plate...
    print(salmon)                       # ...salmon has wasabi (expected)
    print(tuna)                         # ...but so does the tuna! (the bug)
    print("Are the two lists the SAME object?", salmon.extras is tuna.extras)


# ---------------------------------------------------------------------------
# THE FIX (this is what sushi/plate.py actually does):
#
#     def __init__(self, item, color):
#         self.item = item
#         self.color = color
#         self.extras = []     # <- a NEW list per plate, created in __init__
#
# Rule of thumb: a mutable default (list, dict, set) that should differ per
# instance must be created inside __init__, never in the class body.
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    show_the_bug()
