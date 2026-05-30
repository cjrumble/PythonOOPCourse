"""Tests for Extension 1 -- LoyaltyPricing. Run: python tests/test_loyalty.py  (or pytest)"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

try:
    import pytest
except ImportError:                      # works without pytest installed
    import types, contextlib
    pytest = types.ModuleType("pytest")
    @contextlib.contextmanager
    def _raises(exc):
        try:
            yield
        except exc:
            return
        raise AssertionError(f"expected {exc.__name__}")
    pytest.raises = _raises
from sushi.plate import Plate
from sushi.pricing import StandardPricing, HappyHourPricing, HappyHour
from sushi.loyalty import LoyaltyPricing


def test_tier_discounts_apply():
    plate = Plate.nigiri("Eel", "yellow")          # board $5.50
    assert LoyaltyPricing("bronze").price_for(plate, 12) == 5.22
    assert LoyaltyPricing("silver").price_for(plate, 12) == 4.95
    assert LoyaltyPricing("gold").price_for(plate, 12) == 4.67


def test_defaults_to_standard_base():
    plate = Plate.nigiri("Salmon", "red")          # board $2.50
    # bronze 5% off standard -> 2.375 -> rounds to 2.38
    assert LoyaltyPricing("bronze").price_for(plate, 9) == 2.38


def test_stacks_on_happy_hour():
    plate = Plate.nigiri("Eel", "yellow")          # board $5.50
    stacked = LoyaltyPricing("gold", base=HappyHourPricing(HappyHour(16, 0.20)))
    assert stacked.price_for(plate, 15) == 4.67     # before 4pm: only loyalty
    assert stacked.price_for(plate, 17) == 3.74     # after: 20% then 15%


def test_unknown_tier_rejected():
    with pytest.raises(ValueError):
        LoyaltyPricing("platinum")


def test_is_a_pricing_policy():
    # Liskov: usable anywhere a PricingPolicy is expected
    from sushi.pricing import PricingPolicy
    assert isinstance(LoyaltyPricing("gold"), PricingPolicy)


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn(); print("PASS", fn.__name__)
    print(f"\n{len(fns)} passed")
