"""Save a service to JSON and load it back.

Extension 4 · Serialization of an object graph.

JSON only knows dicts, lists, strings, numbers, booleans, and null -- it has no
idea what a Plate or a HappyHourPricing is. So serialization is really two jobs:
  1. turn the object graph into plain JSON-friendly data (encode), and
  2. rebuild the objects from that data (decode).

Two design choices made here:
  * Keep the format in ONE module instead of scattering to_dict/from_dict across
    every class. The domain classes stay pristine; the wire format lives here.
  * Tag every polymorphic object with a "type" discriminator, because a dish
    could be a Nigiri/Roll/Dessert and a policy could be Standard/HappyHour/
    Loyalty. On the way back, a small factory reads the tag and rebuilds the
    right class. (Plain JSON can't remember the class for us.)

We persist VALUES, not object identity: after loading, a diner's plate and the
belt's plate are equal but separate objects. That's fine here because each
diner's CHARGES are stored explicitly, so the bill reconstructs exactly.
"""

import json

from sushi.menu import Nigiri, Roll, Dessert
from sushi.plate import Plate
from sushi.belt import Belt
from sushi.pricing import StandardPricing, HappyHourPricing, HappyHour
from sushi.loyalty import LoyaltyPricing
from sushi.restaurant import Restaurant, Diner

SCHEMA_VERSION = 1


# --- dishes (polymorphic: tag + factory) ----------------------------------
def _dish_to_dict(dish):
    if dish is None:
        return None
    if isinstance(dish, Nigiri):
        return {"type": "Nigiri", "fish": dish.fish}
    if isinstance(dish, Roll):
        return {"type": "Roll", "name": dish.name, "pieces": dish.pieces}
    if isinstance(dish, Dessert):
        return {"type": "Dessert", "name": dish.name}
    raise TypeError(f"Don't know how to serialize dish {dish!r}")

def _dish_from_dict(data):
    if data is None:
        return None
    kind = data["type"]
    if kind == "Nigiri":
        return Nigiri(data["fish"])
    if kind == "Roll":
        return Roll(data["name"], pieces=data["pieces"])
    if kind == "Dessert":
        return Dessert(data["name"])
    raise ValueError(f"Unknown dish type {kind!r}")


# --- plates ----------------------------------------------------------------
def _plate_to_dict(plate):
    return {
        "item": plate.item,
        "color": plate.color,           # public name; rebuilt via validated setter
        "extras": list(plate.extras),
        "dish": _dish_to_dict(plate.dish),
    }

def _plate_from_dict(data):
    dish = _dish_from_dict(data["dish"])
    # If there was a composed dish, pass it; otherwise fall back to the item name.
    plate = Plate(dish if dish is not None else data["item"], data["color"])
    for extra in data["extras"]:
        plate.add_extra(extra)
    return plate


# --- pricing policies (polymorphic + recursive for loyalty's base) ---------
def _pricing_to_dict(policy):
    if isinstance(policy, StandardPricing):
        return {"type": "StandardPricing"}
    if isinstance(policy, HappyHourPricing):
        hh = policy.happy_hour
        return {"type": "HappyHourPricing",
                "start_hour": hh.start_hour, "discount": hh.discount}
    if isinstance(policy, LoyaltyPricing):
        return {"type": "LoyaltyPricing", "tier": policy.tier,
                "base": _pricing_to_dict(policy.base)}   # recurse into the wrapped policy
    raise TypeError(f"Don't know how to serialize policy {policy!r}")

def _pricing_from_dict(data):
    kind = data["type"]
    if kind == "StandardPricing":
        return StandardPricing()
    if kind == "HappyHourPricing":
        return HappyHourPricing(HappyHour(data["start_hour"], data["discount"]))
    if kind == "LoyaltyPricing":
        return LoyaltyPricing(data["tier"], base=_pricing_from_dict(data["base"]))
    raise ValueError(f"Unknown policy type {kind!r}")


# --- the whole service -----------------------------------------------------
def service_to_dict(restaurant):
    return {
        "schema_version": SCHEMA_VERSION,
        "name": restaurant.name,
        "pricing": _pricing_to_dict(restaurant.pricing),
        "belt": [_plate_to_dict(p) for p in restaurant.belt],
        "diners": [
            {
                "name": d.name,
                "tray": [_plate_to_dict(p) for p in d.tray],
                "charges": list(d.charges),
            }
            for d in restaurant.diners
        ],
    }

def service_from_dict(data):
    version = data.get("schema_version")
    if version != SCHEMA_VERSION:
        raise ValueError(f"Unsupported schema version {version!r} (need {SCHEMA_VERSION})")
    belt = Belt([_plate_from_dict(p) for p in data["belt"]])
    restaurant = Restaurant(data["name"], belt=belt,
                            pricing=_pricing_from_dict(data["pricing"]))
    for d in data["diners"]:
        diner = Diner(d["name"])
        for plate_data, charge in zip(d["tray"], d["charges"]):
            diner.take(_plate_from_dict(plate_data), charge)
        restaurant.seat(diner)
    return restaurant


def save(restaurant, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(service_to_dict(restaurant), f, indent=2)

def load(path):
    with open(path, encoding="utf-8") as f:
        return service_from_dict(json.load(f))
