"""Day 2 exercises -- worked solutions.  Run:  python exercises/solutions.py"""

import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from sushi.plate import Plate
from sushi.belt import Belt


# --- Ex 1 ---
def ex1():
    one = Plate("Salmon Nigiri", "red")
    two = Plate.nigiri("Salmon", color="red")
    three = Plate.from_order("red: Salmon Nigiri")
    print("all equal?", one == two == three)   # True


# --- Ex 2 ---  (added to a small subclass-free demo)
def is_known_color(color):
    return color in Plate.prices

# dessert is a classmethod because it BUILDS a Plate (needs cls);
# is_known_color is static because it needs neither the instance nor the class
# state beyond a lookup -- it's a pure question about a value.


# --- Ex 3 & 4 --- shown via a tiny extended Belt
class Belt2(Belt):
    def __bool__(self):                 # Ex 3
        return len(self.plates) > 0

    def cheapest(self):                 # Ex 4
        return min(self.plates)         # works because Plate has __lt__

    def dearest(self):                  # Ex 4
        return max(self.plates)


def ex34():
    empty = Belt2()
    print("empty belt truthy?", bool(empty))     # False
    belt = Belt2([Plate.nigiri("Tuna", "blue"), Plate.from_order("gold: Toro")])
    print("truthy now?", bool(belt))              # True
    print("cheapest:", belt.cheapest().item, "/ dearest:", belt.dearest().item)


# --- Ex 6 ---
# Leave a class unhashable when instances are MUTABLE in the fields used for
# equality. If a plate's identity could change after being put in a set, its
# hash would go stale and you'd 'lose' it in the set. Our Plate is effectively
# stable in (item, color), so hashing is safe here.


if __name__ == "__main__":
    ex1()
    ex34()
    print("is_known_color('gold'):", is_known_color("gold"))
    print("is_known_color('teal'):", is_known_color("teal"))
