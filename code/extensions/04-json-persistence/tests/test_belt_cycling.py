"""Tests for Extension 2 -- Belt.cycle(). Run: python tests/test_belt_cycling.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from itertools import islice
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
from sushi.belt import Belt


def _belt():
    return Belt([Plate.nigiri("Salmon", "red"),
                 Plate.roll("Tuna Roll", "blue"),
                 Plate(Plate.nigiri("Eel", "yellow").dish, "green")])


def test_iter_is_finite():
    belt = _belt()
    assert len(list(belt)) == len(belt) == 3        # terminates


def test_cycle_loops():
    belt = _belt()
    names = [p.item for p in islice(belt.cycle(), 7)]
    assert names[:3] == names[3:6]                  # pattern repeats
    assert len(names) == 7                          # and keeps going


def test_cycle_is_live_view():
    belt = _belt()
    stream = belt.cycle()
    [next(stream) for _ in range(3)]                # consume lap 1
    belt.add(Plate.nigiri("Toro", "gold"))
    lap2 = [next(stream).item for _ in range(4)]
    assert "Toro Nigiri" in lap2                    # added plate appears


def test_empty_belt_cannot_cycle():
    with pytest.raises(ValueError):
        next(Belt().cycle())


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn(); print("PASS", fn.__name__)
    print(f"\n{len(fns)} passed")
