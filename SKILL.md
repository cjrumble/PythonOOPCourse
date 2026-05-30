---
name: python-oop
description: Write Pythonic object-oriented code with good judgement — knowing WHEN to use a class, dunder, property, dataclass, inheritance, composition, or SOLID principle, and just as importantly when NOT to. Use this skill whenever designing or refactoring Python classes, modeling a domain, deciding between a dict and a class, choosing inheritance vs composition, adding special/dunder methods, introducing properties or dataclasses, or applying SOLID. Encodes the "store data, do stuff; let the code ask for the class" approach from the Object-Oriented Python conveyor-belt course.
---

# Python OOP — with judgement

This skill is about restraint as much as technique. Good OOP reaches for the
right tool at the right moment and **not before**. Every pattern below is a
response to a concrete strain in the code; if you can't name the strain a
pattern would relieve, don't add it yet.

## The one idea underneath everything

> **You store data, and you do stuff with data.** OOP bundles both into one
> unit — the object. A *class* is the blueprint; an *instance* is the object.

When code stores some values and has functions that act on those same values,
those two halves want to live together. That bundling is the entire reason to
reach for a class.

## The first decision: class or not?

Before writing `class`, check whether the thing has:
1. **Identity** — this one vs that one, distinguishable instances.
2. **State that changes** over its lifetime.
3. **Behavior that belongs with that state** — "do stuff" tied to the data.

Reach for a **dict / tuple / NamedTuple** when it's pure data with no behavior,
a one-off bag of values, a config or lookup table, or a small disposable
script. Reach for a **class** when several of those three boxes are ticked,
when you'll create many of the same kind of thing, or when it will grow past
one file. **Do not** create a class reflexively — let the code ask for it.

## Building the class (introduce features only as needed)

Follow this rough order, adding each feature only when the code strains for it:

1. **`__init__` + instance attributes.** Set per-object state on `self`.
   - **Mutable-default trap:** never put a mutable default (`list`, `dict`,
     `set`) in the class body — `extras = []` is shared by every instance.
     Create it in `__init__`: `self.extras = []`. In a dataclass, use
     `field(default_factory=list)`.
2. **Class attributes** for data genuinely shared by all instances (constants,
   lookup tables, a currency symbol). Keep them immutable in spirit.
3. **A useful `__repr__`** — almost always worth it. Make it read like the code
   to recreate the object: `Plate(item='Salmon', color='red')`.
4. **Methods**, in three flavors — pick by what the method *needs*:
   - **instance method** (`self`) — acts on one object. The default.
   - **`@classmethod`** (`cls`) — usually an *alternate constructor*; return
     `cls(...)`, never the hard-coded class name (keeps subclasses working).
   - **`@staticmethod`** — needs neither `self` nor `cls`; a tidy related helper.
5. **Data-model (dunder) methods** when you want native syntax:
   - `__str__` (friendly, for users) vs `__repr__` (precise, for developers).
   - `__eq__` for value equality — and then **`__hash__` on the same fields**,
     or the class becomes unhashable. Return `NotImplemented` for unknown types.
   - `__lt__` to enable sorting / `min` / `max`.
   - Sequence protocol for collection-like classes: `__len__`, `__getitem__`
     (handles indexing, slicing, and a fallback iteration), `__iter__`,
     `__contains__`, `__add__`.

## Relationships: inheritance vs composition

Say the relationship out loud:
- **"X is-a Y"** → **inheritance**. Put shared data/behavior in a base class;
  call `super().__init__(...)`. Use **polymorphism**: one call, many subclasses
  answering their own way — no `if`-by-type.
- **"X has-a Y" / "X uses-a Y"** → **composition**. Hold the other object as an
  attribute. has-one = a single attribute; has-many = a list (built in
  `__init__`, mind the trap).

**Prefer composition when unsure.** It's more flexible and avoids brittle,
deep hierarchies.

**Over-inheritance smell:** class names that combine two independent traits
(`GoldNigiriPlate`, `RedRollPlate`) cause a combinatorial explosion. Those
traits are *data*, not subclasses — compose instead (one `Plate` with a `dish`
and a `color`).

**Abstract base classes** (`from abc import ABC, abstractmethod`): use when you
have a real family of interchangeable types and want the language to *enforce*
that each implements the agreed methods (a missing method then fails loudly at
instantiation). For two quick classes, an ABC is usually overkill — don't add
ceremony you don't need.

## Smart attributes and value holders

- **`@property`** — start with a plain attribute; promote it to a property only
  when it needs to be **computed** from other state, **validated** on
  assignment (add a setter), or **read-only** (getter, no setter). The public
  name doesn't change, so no caller breaks. This is why you don't pre-wrap
  everything in getters/setters.
- **`@dataclass`** — use for classes that mostly "hold these fields"; it
  generates `__init__`/`__repr__`/`__eq__`. Use `field(default_factory=...)`
  for mutable defaults and `frozen=True` for immutable, hashable value objects.
  Reach for a normal class when behavior dominates or construction is custom.

## SOLID — applied lightly

Five principles for keeping change cheap. Name the one in play; don't apply all
five ceremonially to small code.
- **S — Single Responsibility:** one reason to change per class.
- **O — Open/Closed:** add behavior via a *new* class, don't edit tested ones.
- **L — Liskov Substitution:** any subtype works wherever its base is expected.
- **I — Interface Segregation:** small, focused interfaces (an ABC with one
  method beats a fat one).
- **D — Dependency Inversion:** high-level code depends on an *abstraction*;
  inject the concrete implementation (e.g. a `PricingPolicy` passed into a
  `Restaurant`). DIP + Open/Closed together = new variants are new classes.

## Refactoring legacy code toward objects

1. Find a **clump of values that always travel together** (often a dict passed
   around, with functions that reach into the same keys).
2. Make it a class; move those functions in as methods; add `__repr__`.
3. Add `__eq__`/`__hash__` only when you compare/deduplicate; `__lt__` only when
   you sort; container dunders only when a bare list grows helpers around it.
4. Composition first; inheritance for genuine "is-a"; ABC when you want the
   contract enforced.
5. Properties when an attribute must compute or validate; dataclasses for value
   holders.
6. Inject an abstraction when a behavior has variants.

## Style conventions

- Class names in `CapWords`; method/attribute names in `snake_case`.
- Refer to attributes/methods with a leading dot in prose (`.color`,
  `.add_extra()`) — they're reached through an object.
- Use `type(self)` (not the hard-coded class name) when reading class
  attributes that subclasses might override.
- Always create per-instance mutable state in `__init__` (or `default_factory`).

## Anti-patterns to avoid

- A class that is only data with no behavior and no identity → use a dict /
  dataclass / NamedTuple.
- Getters/setters for every field "just in case" → use plain attributes,
  promote to properties later if needed.
- Deep inheritance trees, or subclasses encoding orthogonal traits → compose.
- Defining `__eq__` without `__hash__` (silently unhashable in sets/dicts).
- Reaching for an ABC, metaclass, or full SOLID treatment on a 50-line script.

## Litmus test before adding any pattern

Ask: *what strain in the current code does this relieve?* If you can answer in
one sentence, proceed. If you can't, leave it out — simplicity first, structure
when the code asks for it.
