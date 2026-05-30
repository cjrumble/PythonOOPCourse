# 🍣 Object-Oriented Python — the Conveyor-Belt Course

A self-paced course that teaches object-oriented Python by building a working
*kaiten-zushi* (conveyor-belt sushi) restaurant simulator — one strain at a
time, meeting each concept only when the code asks for it.

A self-paced replica of Stephen Gruppetta's live workshop *"Object-Oriented
Python: Master OOP & Write More Pythonic Code"* (Real Python), rebuilt around an
original simulator. All credit for the original curriculum and pedagogy belongs
to Stephen Gruppetta and Real Python.

## Start here
Open **`index.html`** in a browser — it links all five lessons plus the bonus.

| Day | Lesson | File |
|-----|--------|------|
| 1 | Classes & Instances | `Day-1-Classes-and-Instances.html` |
| 2 | Methods & the Data Model | `Day-2-Methods-and-the-Data-Model.html` |
| 3 | Inheritance & Composition | `Day-3-Inheritance-and-Composition.html` |
| 4 | Properties, Dataclasses & SOLID | `Day-4-Properties-Dataclasses-SOLID.html` |
| 5 | Q&A and Recap | `Day-5-Recap-and-QA.html` |
| ★ | Bonus — Extending the Simulator | `Bonus-Extending-the-Simulator.html` |

## The code
Runs on **Python 3.12+**, no third-party packages.

```
code/
├── day1 … day5/          cumulative snapshots; day5 = the finished project
│   └── (run: cd code/day5 && python simulate.py)
└── extensions/
    ├── 01-loyalty-pricing/
    ├── 02-belt-cycling/
    ├── 03-kitchen/
    └── 04-json-persistence/   the full extended project + tests + sample JSON
```

```bash
cd code/day5            && python simulate.py        # the week's final service
cd code/extensions/04-json-persistence && python run_tests.py   # 20 tests, no deps
```

## Also included
- `code/day5/CHEATSHEET.md` — the whole week on one page
- `python-oop/SKILL.md` — a bonus skill so an AI assistant codes in this style

## License / attribution
Original course materials (prose, code, diagrams) for personal study. The
accompanying book is not reproduced here. Curriculum and pedagogy credit:
Stephen Gruppetta / Real Python.
