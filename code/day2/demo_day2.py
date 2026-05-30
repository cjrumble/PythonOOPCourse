"""Day 2 demo -- run with:  python demo_day2.py

Watch our own classes behave exactly like Python's built-in types.
"""

from sushi.plate import Plate
from sushi.belt import Belt


def main():
    print("=== Three ways to build a plate (method flavors) ========")
    a = Plate("Salmon Nigiri", "red")              # the normal constructor
    b = Plate.nigiri("Tuna", color="blue")          # classmethod convenience
    c = Plate.from_order("gold: Sea Urchin Gunkan") # classmethod from a ticket
    for plate in (a, b, c):
        print(" ", repr(plate))
    print("  staticmethod helper:", Plate.format_money(12.5))

    print("\n=== __str__ vs __repr__ =================================")
    a.add_extra("wasabi")
    print("  str :", str(a))     # friendly, for humans
    print("  repr:", repr(a))    # precise, for debugging

    print("\n=== Equality & hashing ==================================")
    x = Plate("Tamago", "green")
    y = Plate("Tamago", "green")
    print("  x == y ?", x == y)             # True: same item+color
    print("  x is y ?", x is y)             # False: different objects
    print("  set dedupes:", len({x, y}))    # 1: __hash__ + __eq__ agree

    print("\n=== A Belt behaves like a native sequence ===============")
    belt = Belt([a, b, c, x])
    print("  len(belt)      ->", len(belt))
    print("  belt[0]        ->", belt[0].item)
    print("  belt[1:3]      ->", repr(belt[1:3]))     # a slice returns a Belt
    print("  'Tamago' in belt ->", "Tamago" in belt)
    print("  iterate:")
    for plate in belt:
        print("     ", plate)

    print("\n=== Sorting by price (because Plate has __lt__) =========")
    for plate in sorted(belt):
        print("     ", Plate.format_money(plate.price), plate.item)

    print("\n=== Combining belts with + ==============================")
    more = Belt([Plate.nigiri("Eel", "yellow")])
    combined = belt + more
    print(" ", combined)


if __name__ == "__main__":
    main()
