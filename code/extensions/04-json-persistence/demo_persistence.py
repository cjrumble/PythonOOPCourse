"""Extension 4 demo -- run with:  python demo_persistence.py"""

import json
import tempfile
import os

from sushi.menu import Nigiri, Roll, Dessert
from sushi.plate import Plate
from sushi.belt import Belt
from sushi.pricing import HappyHourPricing, HappyHour
from sushi.loyalty import LoyaltyPricing
from sushi.restaurant import Restaurant, Diner
from sushi import persistence


def build_service():
    belt = Belt([
        Plate(Nigiri("Salmon"), "red"),
        Plate(Roll("Tuna Roll", pieces=6), "blue"),
        Plate(Dessert("Mochi"), "green"),
        Plate(Nigiri("Toro"), "gold"),
    ])
    # A stacked policy -- loyalty on top of happy hour -- to prove the
    # recursive round-trip works.
    pricing = LoyaltyPricing("gold", base=HappyHourPricing(HappyHour(16, 0.20)))
    r = Restaurant("Belt & Road Sushi", belt=belt, pricing=pricing)
    aiko = r.seat(Diner("Aiko"))
    ben = r.seat(Diner("Ben"))
    aiko.take(belt[0], r.charge(belt[0], hour=17))      # plate with one extra
    aiko.tray[0].add_extra("wasabi")
    ben.take(belt[3], r.charge(belt[3], hour=17))       # gold plate
    ben.take(belt[1], r.charge(belt[1], hour=17))
    return r


def main():
    original = build_service()
    print("=== Original service ====================================")
    print(" ", original)
    print("  takings:", Plate.format_money(original.takings()))

    path = os.path.join(tempfile.gettempdir(), "service.json")
    persistence.save(original, path)
    print("\n=== Saved to JSON (excerpt) =============================")
    text = open(path, encoding="utf-8").read()
    print("\n".join(text.splitlines()[:18]))
    print("  ... (%d bytes total)" % len(text))

    restored = persistence.load(path)
    print("\n=== Reloaded service ====================================")
    print(" ", restored)
    print("  takings:", Plate.format_money(restored.takings()))

    print("\n=== Round-trip checks ===================================")
    print("  takings match     :", original.takings() == restored.takings())
    print("  pricing rebuilt    :", type(restored.pricing).__name__,
          "wrapping", type(restored.pricing.base).__name__)
    print("  diner count match  :", len(original.diners) == len(restored.diners))
    print("  extras preserved   :", restored.diners[0].tray[0].extras)
    print("  gold plate intact  :", restored.diners[1].tray[0].item,
          "/", restored.diners[1].tray[0].color)

    os.remove(path)


if __name__ == "__main__":
    main()
