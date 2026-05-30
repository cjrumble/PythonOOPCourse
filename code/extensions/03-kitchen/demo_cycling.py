"""Extension 2 demo -- run with:  python demo_cycling.py"""

from itertools import islice

from sushi.menu import Nigiri, Roll, Dessert
from sushi.plate import Plate
from sushi.belt import Belt


def main():
    belt = Belt([
        Plate(Nigiri("Salmon"), "red"),
        Plate(Roll("Tuna Roll"), "blue"),
        Plate(Dessert("Mochi"), "green"),
    ])

    print("=== __iter__ stays finite (still terminates) ============")
    print("  len(belt):", len(belt))
    print("  one pass :", [p.item for p in belt])      # ends after 3
    print("  sorted   :", [p.item for p in sorted(belt)])

    print("\n=== cycle() is infinite -- bound it with islice() =======")
    first_eight = list(islice(belt.cycle(), 8))         # loops past the end
    for i, plate in enumerate(first_eight, 1):
        print(f"  tick {i}: {plate.item}")

    print("\n=== a live view: add a plate mid-stream =================")
    stream = belt.cycle()
    print("  lap 1:", [next(stream).item for _ in range(3)])
    belt.add(Plate.nigiri("Eel", "yellow"))             # added after cycling began
    print("  lap 2 now includes Eel:", [next(stream).item for _ in range(4)])

    print("\n=== empty belt is guarded ===============================")
    try:
        next(Belt().cycle())
    except ValueError as e:
        print("  ", e)


if __name__ == "__main__":
    main()
