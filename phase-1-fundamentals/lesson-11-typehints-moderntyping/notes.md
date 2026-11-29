# Lesson 11: Type Hints and Modern Typing

## 1. Basic Type Hints

Type hints describe the expected types of parameters and return values.

```python
def calculate_total(price: float, quantity: int) -> float:
    return price * quantity
```

- `price: float` — expected parameter type.
- `quantity: int` — expected parameter type.
- `-> float` — expected return type.

Important: Python does not enforce type hints at runtime. Tools such as Pyright and mypy perform static type checking.

## 2. Collection Type Hints

Modern Python supports generic collection syntax.

```python
names: list[str] = ["Alex", "John"]
prices: dict[str, float] = {"Keyboard": 100.0}
coordinates: tuple[float, float] = (10.5, 20.5)
unique_ids: set[int] = {1, 2, 3}
```

Common collection types:

- `list[T]`
- `dict[K, V]`
- `tuple[T, ...]`
- `set[T]`

## 3. Optional and Union

Use `|` to indicate that a value can have multiple types.

```python
def find_product(product_id: int) -> str | None:
    ...
```

The function can return a string or None.

```python
def format_identifier(identifier: int | str) -> str:
    ...
```

The parameter can be an integer or string.

`Optional[str]` is another way to write `str | None`.

## 4. Any vs object

### Any

```python
from typing import Any

def process(value: Any):
    return value.upper()
```

- Allows almost any operation without static type checking.
- Useful when the type is genuinely unknown.
- Can hide type-related mistakes.

### object

```python
def process(value: object):
    if isinstance(value, str):
        return value.upper()
```

- Represents any Python object.
- Requires type narrowing before using type-specific operations.
- Safer than Any when accepting arbitrary values.

## 5. TypedDict

TypedDict describes the expected structure of a dictionary.

```python
from typing import TypedDict

class ProductData(TypedDict):
    id: int
    name: str
    price: float
```

It helps static type checkers verify dictionary keys and value types.

Important: TypedDict does not validate incoming data at runtime. Pydantic will be useful for runtime validation in our FastAPI lessons.

## 6. Generics and TypeVar

Generics allow reusable functions and classes to preserve type information.

```python
from typing import TypeVar

T = TypeVar("T")

def get_first(items: list[T]) -> T:
    return items[0]
```

Examples:

- `list[str]` produces a `str`.
- `list[int]` produces an `int`.

The type variable `T` preserves the relationship between input and output types.

Using `object` instead would lose that specific type relationship.

## 7. Practical Backend Relevance

Type hints improve:

- Code readability and maintainability.
- IDE autocomplete and navigation.
- Static error detection.
- API and service function contracts.
- Collaboration in larger projects.

In Java, the compiler enforces types. Python type hints provide useful static information, but Python itself does not enforce them at runtime.

## Key Takeaways

1. Type hints document expected types; they do not enforce them at runtime.
2. Use modern collection syntax such as `list[str]`.
3. Use `| None` for potentially missing values.
4. Prefer `object` over `Any` when accepting arbitrary values but still wanting type safety.
5. Use TypedDict to describe dictionary structures.
6. Use TypeVar when reusable code should preserve type relationships.
