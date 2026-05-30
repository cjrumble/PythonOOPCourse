# Extension 3 · Kitchen scheduler

Adds `sushi/kitchen.py` — a `Kitchen` that schedules cooking from each dish's
`prep_seconds()` across one or more parallel stations (greedy list scheduling),
plus a `CookTask` dataclass and a `makespan()`.

```bash
python demo_kitchen.py
```

See the bonus lesson "Extending the Simulator §3".
