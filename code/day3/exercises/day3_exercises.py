"""Day 3 exercises -- starter.  Run: python exercises/day3_exercises.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from sushi.menu import MenuItem, Nigiri, Roll, Dessert
from sushi.plate import Plate
from sushi.restaurant import Diner, Restaurant

# Ex 1 (warm-up): Make a list of three different MenuItem subclasses and print
#   each one's .label() and .prep_seconds(). Notice you call the SAME methods
#   on different types (polymorphism).

# Ex 2 (core): Add a new MenuItem subclass `Sashimi` (no rice). Give it
#   allergens=["fish"] and prep_seconds() of 25. Drop it into the same list and
#   confirm nothing else changes -- that's the Open/Closed feeling.

# Ex 3 (core): Try to instantiate MenuItem directly and catch the TypeError.
#   Then try a subclass that FORGETS to implement prep_seconds() -- what happens?

# Ex 4 (core): Spot the over-inheritance trap. Why is `class GoldNigiriPlate`
#   a bad idea? Rewrite the intent using composition (a Plate with a Nigiri dish
#   and color="gold"). Answer in a comment + code.

# Ex 5 (challenge): Give Restaurant a `busiest_diner()` that returns the Diner
#   with the most plates. Use max() with a key.

# Ex 6 (judgement): For each pair decide inheritance (is-a) or composition
#   (has-a): (a) Dessert / MenuItem  (b) Restaurant / Belt  (c) Diner / Plate
#   (d) Roll / MenuItem. One line each.
