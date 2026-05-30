# Extension 1 · LoyaltyPricing (Open/Closed)

Adds `sushi/loyalty.py` with a `LoyaltyPricing` policy — **without editing
`pricing.py`**. It composes (decorates) any base policy, so loyalty can stack
on top of happy hour.

```bash
python demo_loyalty.py
```

See the bonus lesson "Extending the Simulator §1" for the concepts, design
decisions, and step-by-step build.
