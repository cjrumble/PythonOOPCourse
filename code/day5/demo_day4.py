"""Day 4 demo -- run with:  python demo_day4.py"""

from sushi.plate import Plate
from sushi.pricing import StandardPricing, HappyHourPricing, HappyHour
from sushi.restaurant import Order


def main():
    print("=== Computed, read-only price property ==================")
    p = Plate.nigiri("Salmon", "red")
    print("  price now:", Plate.format_money(p.price))   # $2.50 from the board
    p.color = "gold"                                      # validated setter
    print("  recolored to gold, price auto-updates:", Plate.format_money(p.price))  # $7.50
    try:
        p.price = 0.99                                    # no setter -> read-only
    except AttributeError as e:
        print("  price is read-only:", type(e).__name__)

    print("\n=== Validated setter rejects nonsense ===================")
    try:
        Plate.nigiri("Squid", "rainbow")
    except ValueError as e:
        print("  rejected:", e)

    print("\n=== @dataclass: free __init__/__repr__/__eq__ ===========")
    o1 = Order("Aiko")            # plates defaults to a FRESH list (default_factory)
    o2 = Order("Ben")
    o1.add(Plate.nigiri("Toro", "gold"))
    print("  o1:", o1)
    print("  o2 has its own empty list:", o2.plates, "(no shared-state trap)")

    print("\n=== Open/Closed + DIP: swap the pricing policy ==========")
    plate = Plate.nigiri("Eel", "yellow")           # board $5.50
    for policy in (StandardPricing(), HappyHourPricing(HappyHour(16, 0.20))):
        before = policy.price_for(plate, hour=15)   # before 4pm
        after = policy.price_for(plate, hour=17)    # after 4pm
        print(f"  {type(policy).__name__:<18} 15:00 → {Plate.format_money(before)}"
              f" | 17:00 → {Plate.format_money(after)}")


if __name__ == "__main__":
    main()
