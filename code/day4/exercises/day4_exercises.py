"""Day 4 exercises -- starter.  Run: python exercises/day4_exercises.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from sushi.plate import Plate
from sushi.pricing import PricingPolicy, StandardPricing, HappyHourPricing, HappyHour
from sushi.restaurant import Order

# Ex 1 (warm-up): Make a plate, read .price, change .color, read .price again.
#   Confirm the price tracks the color with no manual update.

# Ex 2 (core): Try to set .price directly and to set an unknown .color. Catch
#   and print both errors. Explain in a comment which property rule each shows.

# Ex 3 (core): Turn the Day-1 idea of "extras" into a computed property
#   `Plate.has_extras` that returns True/False. (Read-only property.)

# Ex 4 (core): Write a NEW PricingPolicy subclass `LoyaltyPricing` that gives a
#   flat 10% off everything, regardless of hour. DO NOT edit the other policies
#   (that's the Open/Closed Principle).

# Ex 5 (challenge): Make a @dataclass `Receipt` with fields: diner (str),
#   lines (list via default_factory) and a frozen=True companion `Money`
#   value object (amount, currency). Add a .total() to Receipt.

# Ex 6 (judgement): For each, name the SOLID principle most at play:
#   (a) Restaurant takes a PricingPolicy instead of hard-coding pricing
#   (b) adding LoyaltyPricing without touching StandardPricing
#   (c) Nigiri/Roll/Dessert all usable wherever a MenuItem is expected
#   (d) PricingPolicy exposing just price_for(), nothing else
