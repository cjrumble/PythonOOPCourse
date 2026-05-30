# 🍣 OOP in Python — one-page cheat sheet (the whole week)

## Day 1 · Classes & Instances
```python
class Plate:
    currency = "$"                 # CLASS attribute — shared by all instances
    prices = {"red": 2.50, ...}    # shared lookup
    def __init__(self, item, color):
        self.item = item           # INSTANCE attribute — one per object
        self.extras = []           # mutable default goes in __init__, NOT the class body
    def __repr__(self):            # an object that describes itself
        return f"Plate(item={self.item!r})"
```
- A **class** is a blueprint; an **instance** is the object. `Plate()` builds one.
- `__init__(self, ...)` sets up each instance; Python passes the object as `self`.
- **Mutable-class-attribute trap:** never `extras = []` in the class body → all share one list.

## Day 2 · Methods & the Data Model
```python
def add_extra(self, x): ...               # INSTANCE method (self)
@classmethod
def from_order(cls, text): return cls(..) # CLASS method — alternate constructor (cls)
@staticmethod
def format_money(a): return f"${a:.2f}"   # STATIC — no self, no cls
```
- Dunders are hooks: `__str__` (friendly) vs `__repr__` (precise), `__eq__`+`__hash__` (together!), `__lt__` (sorting).
- Sequence protocol: `__len__`, `__getitem__` (index + slice), `__iter__`, `__contains__`, `__add__`.

## Day 3 · Inheritance & Composition
```python
class MenuItem(ABC):
    @abstractmethod
    def prep_seconds(self): ...     # contract: subclasses MUST implement
class Nigiri(MenuItem):
    def __init__(self, fish):
        super().__init__(f"{fish} Nigiri")
    def prep_seconds(self): return 40
```
- **Inheritance = is-a** (Nigiri is-a MenuItem). **Composition = has-a** (Plate has-a dish).
- Over-inheritance smell: `GoldNigiriPlate` → two traits in a class name. Compose instead.
- Prefer composition when unsure. has-one = attribute; has-many = list.

## Day 4 · Properties, Dataclasses & SOLID
```python
@property
def price(self):                    # computed, read-only (no setter)
    return type(self).prices[self._color]
@color.setter
def color(self, v):                 # validated on assignment
    if v not in self.prices: raise ValueError(v)
    self._color = v

@dataclass(frozen=True)             # immutable + hashable value object
class Money: amount: float; currency: str = "$"
@dataclass
class Order:
    plates: list = field(default_factory=list)   # fresh list per instance
```
- **SOLID:** Single Responsibility · Open/Closed · Liskov Substitution · Interface Segregation · Dependency Inversion.
- Inject an abstraction (`PricingPolicy`) → new behavior = new class, no edits.

## The decision that matters most
| Reach for a **dict / tuple**         | Reach for a **class**                         |
|--------------------------------------|-----------------------------------------------|
| pure data, no behavior               | data **and** behavior belong together         |
| one-off, small, disposable           | many of them; it will grow                    |
| config / lookup table                | has identity + changing state                 |

> Let the code ask for the class. Add each feature only when it strains for it.
