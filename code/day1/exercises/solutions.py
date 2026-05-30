"""Day 1 exercises -- worked solutions.

These are *a* set of correct answers, not the only ones. OOP design has many
valid shapes; what matters is the reasoning. Compare yours to these.

Run with:  python exercises/solutions.py   (from the code/day1 folder)
"""

import sys
import pathlib

# Let this script find the `sushi` package whether you run it as
# `python exercises/solutions.py` or `python -m exercises.solutions`.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from sushi.plate import Plate


# --- Exercise 1 ------------------------------------------------------------
def exercise_1():
    plates = [
        Plate("Salmon Nigiri", "red"),
        Plate("Eel Nigiri", "yellow"),
        Plate("Sea Urchin Gunkan", "gold"),
    ]
    for plate in plates:
        print(plate)
    # red -> $2.50, yellow -> $5.50, gold -> $7.50, all read off Plate.prices.


# --- Exercises 2, 3 & 4 ----------------------------------------------------
class Diner:
    # Exercise 4: a class attribute -- one restaurant shared by all diners.
    restaurant = "Belt & Road Sushi"

    def __init__(self, name):
        self.name = name
        self.tray = []          # own list per diner -> dodges the trap

    def take(self, plate):      # Exercise 3
        self.tray.append(plate)

    def bill(self):             # Exercise 3
        return sum(plate.price for plate in self.tray)

    def __repr__(self):         # Exercise 2
        return f"Diner(name={self.name!r}, plates={len(self.tray)})"


def exercise_4():
    aiko = Diner("Aiko")
    ben = Diner("Ben")

    # Shared class attribute, reachable three ways:
    print(aiko.restaurant, ben.restaurant, Diner.restaurant)

    # An instance attribute on ONE diner only:
    aiko.loyalty_discount = 0.10
    print("Aiko discount:", aiko.loyalty_discount)
    print("Ben has a discount attribute?", hasattr(ben, "loyalty_discount"))


# --- Exercise 5 ------------------------------------------------------------
# WHY the bug happens: `extras = []` in the class body creates ONE list shared
# by every instance, because class attributes are looked up on the class when
# they're not found on the instance, and `.append()` mutates that one shared
# object in place. THE FIX is to assign `self.extras = []` inside __init__ so
# each plate gets a brand-new list. (See sushi/plate.py for the fixed version.)


# --- Exercise 6 ------------------------------------------------------------
# (a) dict  -- pure lookup, no behavior, no per-instance identity.
# (b) class -- it has identity + behavior (earn points, promote tier) and will
#              grow; a Customer class earns its keep.
# (c) dict  -- two related numbers with no behavior; a tuple/dict is plenty.
# (d) class -- name + allergens are state, and describe() is behavior that
#              belongs with that state: classic "store data, do stuff" case.


if __name__ == "__main__":
    print("Exercise 1:")
    exercise_1()

    print("\nExercises 2 & 3:")
    aiko = Diner("Aiko")
    aiko.take(Plate("Salmon Nigiri", "red"))
    aiko.take(Plate("Sea Urchin Gunkan", "gold"))
    print(aiko, "-> bill", f"{Plate.currency}{aiko.bill():.2f}")

    print("\nExercise 4:")
    exercise_4()
