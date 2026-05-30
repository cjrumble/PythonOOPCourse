"""Day 3 exercises -- worked solutions.  Run: python exercises/solutions.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from sushi.menu import MenuItem, Nigiri, Roll, Dessert
from sushi.plate import Plate
from sushi.restaurant import Diner, Restaurant


# --- Ex 2: extend the hierarchy without touching existing code ---
class Sashimi(MenuItem):
    def __init__(self, fish):
        super().__init__(f"{fish} Sashimi", allergens=["fish"])
        self.fish = fish
    def prep_seconds(self):
        return 25


def ex1_2():
    menu = [Nigiri("Salmon"), Roll("Dragon Roll", pieces=8), Dessert("Mochi"), Sashimi("Tuna")]
    for item in menu:
        print(f"  {item.label():<46} {item.prep_seconds()}s")


# --- Ex 3 ---
def ex3():
    try:
        MenuItem("mystery")
    except TypeError as e:
        print("  abstract base:", type(e).__name__)
    # A subclass that forgets prep_seconds() is ALSO abstract -> same TypeError
    class BadItem(MenuItem):
        pass
    try:
        BadItem("oops")
    except TypeError as e:
        print("  incomplete subclass:", type(e).__name__)


# --- Ex 4: over-inheritance trap ---
# WRONG: class GoldNigiriPlate(Plate): ...  ->  you'd also need RedNigiriPlate,
# GoldRollPlate, ... a class for every (dish x color) combo: an explosion.
# RIGHT: compose. One Plate class; the dish and color are DATA:
def ex4():
    good = Plate(Nigiri("Toro"), "gold")
    print("  composed instead of subclassed:", good)


# --- Ex 5 ---
def ex5():
    r = Restaurant("Belt & Road Sushi")
    a, b = r.seat(Diner("Aiko")), r.seat(Diner("Ben"))
    a.take(Plate.nigiri("Salmon")).take(Plate.roll("Tuna Roll"))
    b.take(Plate.nigiri("Eel"))
    busiest = max(r.diners, key=lambda d: len(d.tray))
    print("  busiest:", busiest.name)


# --- Ex 6 ---
# (a) Dessert / MenuItem  -> inheritance (a dessert IS-A menu item)
# (b) Restaurant / Belt   -> composition (a restaurant HAS-A belt)
# (c) Diner / Plate       -> composition (a diner HAS plates)
# (d) Roll / MenuItem     -> inheritance (a roll IS-A menu item)


if __name__ == "__main__":
    print("Ex 1 & 2:"); ex1_2()
    print("Ex 3:");      ex3()
    print("Ex 4:");      ex4()
    print("Ex 5:");      ex5()
