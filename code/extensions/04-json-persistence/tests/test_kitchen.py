"""Tests for Extension 3 -- Kitchen. Run: python tests/test_kitchen.py"""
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
from sushi.menu import Nigiri, Roll, Dessert
from sushi.kitchen import Kitchen, CookTask


def _order():
    return [Nigiri("Salmon"), Roll("Dragon Roll", pieces=8), Dessert("Mochi"), Nigiri("Toro")]
    # prep: 40, 70, 15, 40  -> sum 165


def test_serial_makespan_is_sum():
    assert Kitchen(stations=1).makespan(_order()) == 165


def test_parallel_is_faster():
    assert Kitchen(stations=2).makespan(_order()) == 95
    assert Kitchen(2).makespan(_order()) < Kitchen(1).makespan(_order())


def test_tasks_are_contiguous_per_station():
    tasks = Kitchen(stations=1).schedule(_order())
    for a, b in zip(tasks, tasks[1:]):
        assert b.start == a.end                     # no gaps on one station
    assert all(isinstance(t, CookTask) for t in tasks)


def test_earliest_free_station_chosen():
    tasks = Kitchen(stations=2).schedule(_order())
    # first two dishes start at 0 on the two stations
    assert {tasks[0].station, tasks[1].station} == {0, 1}
    assert tasks[0].start == tasks[1].start == 0


def test_needs_at_least_one_station():
    with pytest.raises(ValueError):
        Kitchen(stations=0)


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn(); print("PASS", fn.__name__)
    print(f"\n{len(fns)} passed")
