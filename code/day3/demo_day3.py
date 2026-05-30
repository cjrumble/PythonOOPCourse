"""Day 3 demo -- run with:  python demo_day3.py"""

from sushi.menu import MenuItem, Nigiri, Roll, Dessert
from sushi.plate import Plate
from sushi.belt import Belt
from sushi.restaurant import Diner, Restaurant


def main():
    print("=== Inheritance: many items, one base (is-a) ============")
    menu = [Nigiri("Salmon"), Roll("Dragon Roll", pieces=8), Dessert("Mochi")]
    for item in menu:
        # Polymorphism: same call, each subclass answers in its own way.
        print(f"  {item.label():<46} prep {item.prep_seconds()}s")
    print("  total prep:", sum(i.prep_seconds() for i in menu), "seconds")

    print("\n=== An abstract class refuses to be built ===============")
    try:
        MenuItem("mystery")            # abstract -> TypeError
    except TypeError as exc:
        print("  TypeError:", str(exc).split(" with")[0], "...")

    print("\n=== Composition: a Plate HAS-A dish =====================")
    plate = Plate(Nigiri("Toro"), "gold")
    print("  plate:", plate)
    print("  the composed dish:", repr(plate.dish), "| prep", plate.dish.prep_seconds(), "s")
    print("  via convenience constructor:", Plate.nigiri("Eel", "yellow"))

    print("\n=== Composition in the large ============================")
    belt = Belt([Plate.nigiri("Salmon"), Plate.roll("Tuna Roll"), Plate(Dessert("Mochi"), "green")])
    sushi_bar = Restaurant("Belt & Road Sushi", belt=belt)     # HAS-A belt
    aiko = sushi_bar.seat(Diner("Aiko"))                        # HAS-MANY diners
    ben = sushi_bar.seat(Diner("Ben"))

    aiko.take(belt[0]).take(belt[2])     # Aiko HAS-MANY plates
    ben.take(belt[1])
    print(" ", sushi_bar)
    print(f"  {aiko!r} -> bill {Plate.format_money(aiko.bill())}")
    print(f"  {ben!r} -> bill {Plate.format_money(ben.bill())}")
    print("  total takings:", Plate.format_money(sushi_bar.takings()))


if __name__ == "__main__":
    main()
