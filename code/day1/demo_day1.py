"""Day 1 demo -- run me with:  python demo_day1.py

A guided tour of everything you built today. Run it and watch the comments
line up with the output.
"""

from sushi.plate import Plate


def main():
    print("=== Building plates =====================================")
    # Two plates. Each call to Plate(...) builds a brand-new instance and runs
    # __init__ on it. The two plates are completely independent objects.
    salmon = Plate("Salmon Nigiri", "red")
    uni = Plate("Sea Urchin Gunkan", "gold")

    # Thanks to __repr__, printing a plate is actually informative.
    print(salmon)   # Plate(item='Salmon Nigiri', color='red', price=$2.50)
    print(uni)      # Plate(item='Sea Urchin Gunkan', color='gold', price=$7.50)

    print("\n=== Instance attributes are per-plate ===================")
    # Each plate has its OWN item, color and price.
    print(f"{salmon.item} costs {salmon.currency}{salmon.price:.2f}")
    print(f"{uni.item} costs {uni.currency}{uni.price:.2f}")

    print("\n=== Class attributes are shared =========================")
    # currency and the price board live on the class. Every plate sees the
    # same ones. We can reach them through any instance OR through the class.
    print(f"Currency (via instance): {salmon.currency}")
    print(f"Currency (via class):    {Plate.currency}")
    print(f"The shared price board:  {Plate.prices}")

    print("\n=== Extras stay on their own plate ======================")
    # Add wasabi to the salmon only. Because each plate got its own list in
    # __init__, the uni plate is untouched. (Run exercises/the_trap.py to see
    # what goes wrong if you forget this!)
    salmon.add_extra("extra wasabi")
    salmon.add_extra("ginger")
    print(salmon)   # ... + extra wasabi, ginger
    print(uni)      # ... no extras -- proof the lists are not shared

    print("\n=== A belt is just a list of plates (for now) ===========")
    belt = [
        Plate("Salmon Nigiri", "red"),
        Plate("Tuna Roll", "blue"),
        Plate("Tamago", "green"),
        Plate("Sea Urchin Gunkan", "gold"),
    ]
    total = 0.0
    for plate in belt:
        print(f"  {plate}")
        total += plate.price
    print(f"Bill for the whole belt: {Plate.currency}{total:.2f}")


if __name__ == "__main__":
    main()
