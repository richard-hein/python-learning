# Lesson 10 — Special Methods, Properties & Dataclasses

## 1. Special Methods (Dunder Methods)

Special methods customize how Python objects interact with built-in operations.

They usually have double underscores before and after their names.

### Important methods

| Method     | Purpose                           |
| ---------- | --------------------------------- |
| `__init__` | Initializes an object             |
| `__str__`  | Human-readable representation     |
| `__repr__` | Developer-friendly representation |
| `__eq__`   | Defines equality (`==`)           |
| `__len__`  | Defines behavior of `len()`       |
| `__add__`  | Defines behavior of `+`           |

### **str** vs **repr**

- `__str__`: readable output for users.
- `__repr__`: useful representation for developers.
- `print(obj)` uses `__str__` when available, otherwise falls back to `__repr__`.

### Operator overloading

`__eq__` allows us to define what equality means for our objects.

Use `NotImplemented` when the other object has an unsupported type.

Equality should reflect the domain requirements, not necessarily compare every attribute.

## 2. Properties

Properties allow us to access methods using attribute syntax.

```python
@property
def price(self):
    return self._price

@price.setter
def price(self, new_price):
    if new_price < 0:
        raise ValueError("Price cannot be negative")
    self._price = new_price
```

Usage:

```python
product.price
product.price = 150
```

Important:

- `@property` defines a getter.
- `@price.setter` attaches a setter to the existing property.
- Properties are useful for validation and controlled attribute access.
- `_price` is a convention for an internal attribute, not strict privacy.

## 3. Dataclasses

Dataclasses reduce boilerplate in classes mainly used to store data.

```python
from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
    quantity: int
```

Python automatically generates:

- `__init__()`
- `__repr__()`
- `__eq__()` (by default)

Dataclasses do not automatically generate Java-style getters and setters.

### Mutable vs frozen dataclasses

By default, dataclasses are mutable.

```python
product.price = 150
```

Use `frozen=True` to prevent normal attribute reassignment:

```python
@dataclass(frozen=True)
class Product:
    name: str
    price: float
```

## 4. Java Comparison

| Python       | Java equivalent                 |
| ------------ | ------------------------------- |
| `self`       | `this`                          |
| `__init__`   | Constructor                     |
| `__str__`    | `toString()`                    |
| `__eq__`     | `equals()`                      |
| `@property`  | Getter/setter methods           |
| `@dataclass` | Similar purpose to Java records |

Important difference: Python dataclasses are mutable by default, while Java records are immutable.

## 5. Practical Backend Applications

- `__repr__`: useful when debugging objects.
- `__eq__`: useful when comparing domain objects or value objects.
- `@property`: useful for validation and controlled attribute access.
- `@dataclass`: useful for data-focused objects and internal data structures.

## Key Takeaway

Use regular classes when you need substantial behavior or custom object logic.

Use dataclasses when your main goal is to store and compare structured data.
