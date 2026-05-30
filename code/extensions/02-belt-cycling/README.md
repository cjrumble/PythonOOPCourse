# Extension 2 · Belt cycling generator

Adds `Belt.cycle()` — an **infinite generator** that loops the belt forever —
while leaving `__iter__` finite so normal iteration, `len()`, and `sorted()`
still terminate. Bound the infinite stream with `itertools.islice`.

```bash
python demo_cycling.py
```

See the bonus lesson "Extending the Simulator §2".
