# 🍣 Sushi-Conveyor Restaurant Simulator — the complete project

This is the finished codebase after all five days. It's yours to keep and
extend. Everything runs on **Python 3.12+** with no third-party packages.

## Run it
```bash
cd code/day5
python simulate.py      # full evening service, happy hour flips at 4pm
python demo_day4.py     # properties, dataclasses, Open/Closed + DIP tour
```

## Architecture (and where each day shows up)
```
sushi/
├── menu.py        Day 3 · MenuItem (ABC) + Nigiri / Roll / Dessert   (inheritance, ABCs)
├── plate.py       Day 1 · classes & instances · the mutable-attr trap
│                  Day 2 · __repr__/__str__/__eq__/__hash__/__lt__, classmethods, staticmethod
│                  Day 3 · composes a MenuItem (has-a)
│                  Day 4 · computed read-only `price` property + validated `color` setter
├── belt.py        Day 2 · a custom sequence (__len__/__getitem__/__iter__/__contains__/__add__)
├── pricing.py     Day 4 · PricingPolicy (ABC) + Standard/HappyHour · frozen dataclass config (SOLID)
└── restaurant.py  Day 3 · Diner (has-many), Restaurant (has-a belt, has-many diners)
                   Day 4 · @dataclass Order, injected PricingPolicy (Dependency Inversion)
simulate.py        Day 4 · the full service loop
```

## The mindset that built it
> **You store data, and you do stuff with data.** OOP bundles both into one
> unit — the object. Every concept above arrived only when the code strained
> for it, never before.

## Where to take it next
- Add a `LoyaltyPricing` policy (Open/Closed — no edits to existing code).
- Give `Belt` a real cycling generator so plates loop forever.
- Add a `Kitchen` that uses each item's `prep_seconds()` to schedule cooking.
- Persist a service to JSON and reload it.

---
*Self-paced replica of Stephen Gruppetta's "Object-Oriented Python" workshop (Real Python).*
