# Extensions — going beyond the five-day course

Four features added on top of the finished Day-5 project. The folders are
**cumulative**: each one contains everything before it, so
`04-json-persistence/` is the complete extended restaurant.

| # | Folder | Adds | Key idea |
|---|--------|------|----------|
| 1 | `01-loyalty-pricing` | `sushi/loyalty.py` | Open/Closed — a new policy, no edits to `pricing.py`; decorator/composition |
| 2 | `02-belt-cycling` | `Belt.cycle()` in `sushi/belt.py` | generators; infinite view kept separate from a finite `__iter__` |
| 3 | `03-kitchen` | `sushi/kitchen.py` | single responsibility; polymorphic `prep_seconds()`; list scheduling |
| 4 | `04-json-persistence` | `sushi/persistence.py` | serialization; type-tag + factory; schema versioning |

## Run the demos
```bash
cd 04-json-persistence          # the full extended project
python demo_loyalty.py
python demo_cycling.py
python demo_kitchen.py
python demo_persistence.py
python simulate.py              # original Day-4 service still runs
```

## Run the tests
No third-party packages required:
```bash
cd 04-json-persistence
python run_tests.py             # runs all 20 tests, no pytest needed
```
Or, if you have pytest installed:
```bash
pytest
```

## Sample data
`04-json-persistence/data/service.json` is a saved service you can `load()`.
Regenerate it with `python data/_build_sample.py`.

The full walk-through (concepts, design decisions, step-by-step) is in the
bonus lesson: **`Bonus-Extending-the-Simulator.html`**.
