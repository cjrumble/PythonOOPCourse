"""Extension 1 demo -- run with:  python demo_loyalty.py"""

from sushi.plate import Plate
from sushi.pricing import StandardPricing, HappyHourPricing, HappyHour
from sushi.loyalty import LoyaltyPricing


def main():
    plate = Plate.nigiri("Eel", "yellow")     # board price $5.50
    print(f"Board price of {plate.item}: {Plate.format_money(plate.price)}\n")

    print("=== Loyalty alone (wraps StandardPricing by default) ====")
    for tier in ("bronze", "silver", "gold"):
        pol = LoyaltyPricing(tier)
        print(f"  {tier:<7} ({int(pol.discount*100)}%): "
              f"{Plate.format_money(pol.price_for(plate, hour=12))}")

    print("\n=== Loyalty STACKED on happy hour (composition) =========")
    happy = HappyHourPricing(HappyHour(start_hour=16, discount=0.20))
    gold_member = LoyaltyPricing("gold", base=happy)   # 20% off, THEN 15% off
    print("  before 4pm (no happy hour):",
          Plate.format_money(gold_member.price_for(plate, hour=15)))
    print("  after 4pm  (happy + loyalty):",
          Plate.format_money(gold_member.price_for(plate, hour=17)))
    print("  policy:", gold_member)

    print("\n=== Open/Closed check ===================================")
    print("  pricing.py was never edited; LoyaltyPricing lives in loyalty.py")


if __name__ == "__main__":
    main()
