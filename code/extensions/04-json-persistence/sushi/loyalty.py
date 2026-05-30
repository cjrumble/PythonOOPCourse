"""Loyalty pricing -- added WITHOUT editing any existing code.

Extension 1 · Open/Closed Principle, in its purest form.

`pricing.py` is never opened. We add a brand-new `PricingPolicy` in a brand-new
module, and -- the interesting part -- it *composes* another policy rather than
replacing it. A LoyaltyPricing wraps a base policy (Standard, HappyHour, or even
another LoyaltyPricing) and applies a member discount on top. That's the
Decorator pattern: behavior layered by composition, the interface unchanged.
"""

from sushi.pricing import PricingPolicy, StandardPricing


class LoyaltyPricing(PricingPolicy):
    """Apply a membership-tier discount on top of a base pricing policy.

    The base defaults to StandardPricing, so LoyaltyPricing works alone; pass a
    HappyHourPricing as the base to STACK loyalty on top of happy hour.
    """

    TIERS = {"bronze": 0.05, "silver": 0.10, "gold": 0.15}

    def __init__(self, tier="bronze", base=None):
        if tier not in self.TIERS:
            known = ", ".join(self.TIERS)
            raise ValueError(f"Unknown loyalty tier {tier!r}. Known tiers: {known}")
        self.tier = tier
        self.base = base if base is not None else StandardPricing()

    @property
    def discount(self):
        return self.TIERS[self.tier]

    def price_for(self, plate, hour):
        # Delegate to the wrapped policy first (it may already discount),
        # then take the loyalty cut on top. Note: same signature as the ABC,
        # so nothing else in the system needs to change.
        base_price = self.base.price_for(plate, hour)
        return round(base_price * (1 - self.discount), 2)

    def __repr__(self):
        return f"LoyaltyPricing(tier={self.tier!r}, base={type(self.base).__name__})"
