"""Day 1 exercises -- starter file.

Work through these in order. Each builds on the last. Full solutions are in
the Appendix of the Day 1 lesson (Day-1-Classes-and-Instances.html) and in
exercises/solutions.py -- try hard before peeking!

Run this file with:  python exercises/day1_exercises.py
(Make sure you're in the code/day1 folder so the `sushi` package imports.)
"""

import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from sushi.plate import Plate


# ---------------------------------------------------------------------------
# Exercise 1 -- From scribbles to an instance  (warm-up)
# Create three plates of your choice using the Plate class and print each one.
# Confirm the price matches the color you gave it.
# ---------------------------------------------------------------------------
def exercise_1():
    ...  # TODO: replace with your code


# ---------------------------------------------------------------------------
# Exercise 2 -- A new class from scratch: Diner
# Define a class `Diner` with instance attributes `name` and an empty `tray`
# (a list that will hold Plate objects). Give it a useful __repr__ that shows
# the diner's name and how many plates are on their tray, e.g.:
#     Diner(name='Aiko', plates=2)
# Watch out for the mutable-class-attribute trap with `tray`!
# ---------------------------------------------------------------------------
class Diner:
    ...  # TODO: implement __init__ and __repr__


# ---------------------------------------------------------------------------
# Exercise 3 -- Behavior that belongs with the data
# Add a method `take(self, plate)` to Diner that appends a Plate to the tray.
# Then add a method (or plain function for now) that returns the diner's total
# bill by summing the price of every plate on the tray.
# ---------------------------------------------------------------------------
# (edit the Diner class above)


# ---------------------------------------------------------------------------
# Exercise 4 -- Class attribute vs instance attribute
# Give Diner a CLASS attribute `restaurant = "Belt & Road Sushi"` shared by all
# diners. Prove it is shared by reading it from two different Diner instances
# AND from the class itself. Then give one diner a *loyalty discount* as an
# INSTANCE attribute and show the other diner does not have it.
# ---------------------------------------------------------------------------
def exercise_4():
    ...  # TODO


# ---------------------------------------------------------------------------
# Exercise 5 -- Spot & fix the trap  (challenge)
# Open exercises/the_trap.py, run it, and explain in a comment WHY the tuna
# plate ends up with wasabi. Then fix BrokenPlate so each plate owns its extras.
# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# Exercise 6 -- dict or class?  (judgement, no single right answer)
# In a comment, decide whether each of these deserves a class or is fine as a
# dict, and say why in one line each:
#   (a) a single color->price mapping for the whole restaurant
#   (b) a customer's loyalty record with points, tier, and a join date
#   (c) the {"lat": .., "lng": ..} coordinates of the restaurant on a map
#   (d) a sushi item that has a name, allergens, and a `describe()` behavior
# ---------------------------------------------------------------------------


if __name__ == "__main__":
    exercise_1()
    # ... call the others as you complete them
