# Extension 4 · Persist a service to JSON and reload

Adds `sushi/persistence.py` — a centralized serializer with `save()` / `load()`
and `service_to_dict()` / `service_from_dict()`. It round-trips the whole object
graph (belt, diners, trays, charges, and a possibly-stacked pricing policy)
using a `"type"` discriminator + factory for the polymorphic parts.

```bash
python demo_persistence.py
```

See the bonus lesson "Extending the Simulator §4".
