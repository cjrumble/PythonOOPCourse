"""Day 4 exercises -- worked solutions.  Run: python exercises/solutions.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from dataclasses import dataclass, field
from sushi.plate import Plate
from sushi.pricing import PricingPolicy, StandardPricing, HappyHourPricing, HappyHour


# --- Ex 1 & 2 ---
def ex1_2():
    p = Plate.nigiri("Salmon", "red")
    print("  price:", p.price)            # 2.5
    p.color = "gold"
    print("  after recolor:", p.price)    # 7.5  (computed property tracks color)
    try:
        p.price = 1.0                      # read-only -> AttributeError
    except AttributeError:
        print("  price read-only: OK")
    try:
        p.color = "rainbow"                # validated setter -> ValueError
    except ValueError:
        print("  bad color rejected: OK")


# --- Ex 3 ---  (shown as a subclass to avoid editing the shipped Plate)
class Plate3(Plate):
    @property
    def has_extras(self):
        return len(self.extras) > 0


# --- Ex 4: Open/Closed -- a NEW policy, no edits to the old ones ---
class LoyaltyPricing(PricingPolicy):
    def __init__(self, discount=0.10):
        self.discount = discount
    def price_for(self, plate, hour):
        return round(plate.price * (1 - self.discount), 2)


# --- Ex 5: dataclasses ---
@dataclass(frozen=True)
class Money:
    amount: float
    currency: str = "$"
    def __str__(self):
        return f"{self.currency}{self.amount:.2f}"

@dataclass
class Receipt:
    diner: str
    lines: list = field(default_factory=list)
    def total(self):
        return Money(sum(m.amount for m in self.lines))


# --- Ex 6 ---
# (a) Dependency Inversion   (b) Open/Closed
# (c) Liskov Substitution    (d) Interface Segregation


if __name__ == "__main__":
    print("Ex 1 & 2:"); ex1_2()
    p = Plate3.nigiri("Toro", "gold"); p.add_extra("wasabi")
    print("Ex 3 has_extras:", p.has_extras)
    print("Ex 4 LoyaltyPricing on $5.50 plate:",
          LoyaltyPricing().price_for(Plate.nigiri("Eel", "yellow"), hour=12))
    r = Receipt("Aiko", [Money(2.5), Money(7.5)])
    print("Ex 5 receipt total:", r.total())
