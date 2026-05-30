"""Pricing strategies -- SOLID in practice.

Day 4 · Properties, Dataclasses & SOLID

The Restaurant should not hard-code *how* a plate is priced. Instead it depends
on an ABSTRACTION -- ``PricingPolicy`` -- and we inject a concrete one. That's
the Dependency Inversion Principle. Adding a brand-new pricing scheme means
writing a NEW class, never editing the old ones -- the Open/Closed Principle.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class HappyHour:
    """Immutable config (frozen dataclass): once made, it can't be mutated."""
    start_hour: int = 16        # 4pm in 24h time
    discount: float = 0.20      # 20% off


class PricingPolicy(ABC):
    """The abstraction the Restaurant depends on (Dependency Inversion)."""

    @abstractmethod
    def price_for(self, plate, hour):
        """Return the amount to charge for `plate` at clock `hour` (0-23)."""
        ...


class StandardPricing(PricingPolicy):
    """Always the board price."""

    def price_for(self, plate, hour):
        return plate.price


class HappyHourPricing(PricingPolicy):
    """After happy hour starts, every non-gold plate gets the discount.

    New behavior added as a NEW class -- the Open/Closed Principle. We never
    touched StandardPricing to get here.
    """

    def __init__(self, happy_hour=None):
        self.happy_hour = happy_hour or HappyHour()

    def price_for(self, plate, hour):
        hh = self.happy_hour
        if hour >= hh.start_hour and plate.color != "gold":
            return round(plate.price * (1 - hh.discount), 2)
        return plate.price
