"""Tests for Extension 4 -- JSON persistence. Run: python tests/test_persistence.py"""
import sys, pathlib, os, tempfile, json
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
from sushi.menu import Nigiri, Roll, Dessert
from sushi.plate import Plate
from sushi.belt import Belt
from sushi.pricing import HappyHourPricing, HappyHour
from sushi.loyalty import LoyaltyPricing
from sushi.restaurant import Restaurant, Diner
from sushi import persistence


def _service():
    belt = Belt([Plate(Nigiri("Salmon"), "red"),
                 Plate(Roll("Tuna Roll", pieces=6), "blue"),
                 Plate(Dessert("Mochi"), "green"),
                 Plate(Nigiri("Toro"), "gold")])
    pricing = LoyaltyPricing("gold", base=HappyHourPricing(HappyHour(16, 0.20)))
    r = Restaurant("Belt & Road Sushi", belt=belt, pricing=pricing)
    a = r.seat(Diner("Aiko"))
    b = r.seat(Diner("Ben"))
    a.take(belt[0], r.charge(belt[0], 17))
    a.tray[0].add_extra("wasabi")
    b.take(belt[3], r.charge(belt[3], 17))
    b.take(belt[1], r.charge(belt[1], 17))
    return r


def test_round_trip_preserves_takings():
    original = _service()
    restored = persistence.service_from_dict(persistence.service_to_dict(original))
    assert restored.takings() == original.takings()


def test_polymorphic_pricing_rebuilt():
    restored = persistence.service_from_dict(persistence.service_to_dict(_service()))
    assert isinstance(restored.pricing, LoyaltyPricing)
    assert isinstance(restored.pricing.base, HappyHourPricing)
    assert restored.pricing.tier == "gold"
    assert restored.pricing.base.happy_hour.start_hour == 16


def test_plate_details_preserved():
    restored = persistence.service_from_dict(persistence.service_to_dict(_service()))
    assert restored.diners[0].tray[0].extras == ["wasabi"]
    gold = restored.diners[1].tray[0]
    assert (gold.item, gold.color) == ("Toro Nigiri", "gold")
    assert isinstance(gold.dish, Nigiri)


def test_save_and_load_file(tmp_path=None):
    path = os.path.join(tempfile.gettempdir(), "test_service.json")
    original = _service()
    persistence.save(original, path)
    assert os.path.exists(path)
    restored = persistence.load(path)
    assert restored.takings() == original.takings()
    os.remove(path)


def test_schema_version_checked():
    data = persistence.service_to_dict(_service())
    data["schema_version"] = 999
    with pytest.raises(ValueError):
        persistence.service_from_dict(data)


def test_output_is_valid_json():
    text = json.dumps(persistence.service_to_dict(_service()))
    assert json.loads(text)["name"] == "Belt & Road Sushi"


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn(); print("PASS", fn.__name__)
    print(f"\n{len(fns)} passed")
