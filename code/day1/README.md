# 🍣 Sushi-Conveyor Restaurant Simulator — Day 1 codebase

This is the state of the project at the **end of Day 1 · Classes & Instances**.
It grows one day at a time, exactly as the lesson does.

## Requirements
- Python **3.12+** (no third-party packages needed)

## Layout
```
day1/
├── sushi/
│   ├── __init__.py        # makes `sushi` a package; re-exports Plate
│   └── plate.py           # ⭐ the Plate class — today's star
├── demo_day1.py           # guided tour of everything you built today
├── exercises/
│   ├── day1_exercises.py  # starter file with TODOs
│   ├── solutions.py       # worked solutions (peek only after trying!)
│   └── the_trap.py        # runnable demo of the mutable-class-attribute bug
└── README.md
```

## Run it
From **inside the `day1/` folder**:

```bash
python demo_day1.py            # the main tour
python exercises/the_trap.py   # watch the classic bug happen
python exercises/solutions.py  # the exercise solutions in action
```

## What today's code demonstrates
- Defining a class with `__init__` and `self`
- **Instance attributes** (`self.item`, `self.color`, `self.price`, `self.extras`) vs
  **class attributes** (`Plate.currency`, `Plate.prices`)
- The **mutable-class-attribute trap** — and the one-line fix (`self.extras = []` in `__init__`)
- A useful `__repr__` so plates describe themselves

## Where we're heading
- **Day 2** — methods (instance / class / static) and the data model, so a
  `Belt` of plates becomes iterable, indexable, sortable and printable like a
  native Python sequence.
- **Day 3** — object creation, inheritance vs composition.
- **Day 4** — `@property`, `@dataclass`, and SOLID.

---
*Course materials inspired by Stephen Gruppetta's “Object-Oriented Python” workshop
(Real Python) and his writing at The Python Coding Stack. Self-paced replica.*
