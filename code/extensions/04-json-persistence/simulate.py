"""Day 4 capstone -- a full service, with happy hour flipping at 4pm.

Run with:  python simulate.py

The belt cycles plates past seated diners. Each tick advances the clock by 20
minutes. We start at 15:20; at 16:00 the HappyHourPricing kicks in and every
non-gold plate is discounted 20% -- decided entirely by the injected policy,
with no `if` statements in the simulation loop about pricing.
"""

from itertools import cycle

from sushi.menu import Nigiri, Roll, Dessert
from sushi.plate import Plate
from sushi.belt import Belt
from sushi.pricing import HappyHourPricing, HappyHour
from sushi.restaurant import Restaurant, Diner


def fmt_clock(minutes_from_midnight):
    h, m = divmod(minutes_from_midnight, 60)
    return f"{h:02d}:{m:02d}"


def main():
    belt = Belt([
        Plate(Nigiri("Salmon"), "red"),
        Plate(Roll("Tuna Roll", pieces=6), "blue"),
        Plate(Nigiri("Eel"), "yellow"),
        Plate(Dessert("Mochi"), "green"),
        Plate(Nigiri("Toro"), "gold"),      # gold never discounts
    ])

    # Dependency Inversion: inject the policy. Swap this one line for
    # StandardPricing() and the whole service reprices -- nothing else changes.
    restaurant = Restaurant("Belt & Road Sushi", belt=belt,
                            pricing=HappyHourPricing(HappyHour(start_hour=16, discount=0.20)))
    aiko = restaurant.seat(Diner("Aiko"))
    ben = restaurant.seat(Diner("Ben"))
    diners = cycle([aiko, ben])

    print(f"=== {restaurant.name} — service begins ===")
    print(restaurant, "\n")

    plates = cycle(belt)                 # the belt loops forever
    clock = 15 * 60 + 20                 # 15:20
    happy_announced = False

    for tick in range(8):                # 8 plates taken over the service
        if clock >= 16 * 60 and not happy_announced:
            print("  🌆 16:00 — HAPPY HOUR begins: 20% off all non-gold plates!\n")
            happy_announced = True

        plate = next(plates)
        diner = next(diners)
        hour = clock // 60
        charge = restaurant.charge(plate, hour)
        diner.take(plate, charge)

        saved = plate.price - charge
        note = f"  (–{Plate.format_money(saved)})" if saved > 0 else ""
        print(f"  {fmt_clock(clock)}  {diner.name:<5} takes {plate.item:<18}"
              f" board {Plate.format_money(plate.price)} → pays {Plate.format_money(charge)}{note}")
        clock += 20

    print("\n=== Checks ===")
    for diner in restaurant.diners:
        print(f"  {diner.name}: {len(diner.tray)} plates → {Plate.format_money(diner.bill())}")
    print(f"  Total takings: {Plate.format_money(restaurant.takings())}")


if __name__ == "__main__":
    main()
