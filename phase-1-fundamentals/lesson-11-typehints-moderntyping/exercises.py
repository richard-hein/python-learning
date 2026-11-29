
from typing import Any, TypeVar, TypedDict


# 1. Basic type hints

def calculate_total(price: float, quantity: int) -> float:
    return price * quantity


# 2. Collection type hints

def calculate_average(scores: list[float]) -> float:
    if not scores:
        raise ValueError("Scores cannot be empty")

    return sum(scores) / len(scores)


def get_product_price(
    products: dict[str, float],
    product_name: str
) -> float | None:
    return products.get(product_name)


# 3. Optional and Union

def find_product(product_id: int) -> str | None:
    products = {
        1: "Keyboard",
        2: "Mouse",
        3: "Monitor"
    }
    return products.get(product_id)


def format_identifier(identifier: int | str) -> str:
    return f"Searching for product: {identifier}"


# 4. Any vs object

def process_any(value: Any) -> str:
    # Any allows operations without static type checking.
    return value.upper()


def process_object(value: object) -> str:
    # Narrow the type before using string-specific methods.
    if isinstance(value, str):
        return value.upper()

    raise TypeError("Expected a string")


# 5. TypedDict

class ProductData(TypedDict):
    id: int
    name: str
    price: float
    quantity: int


def calculate_stock_value(product: ProductData) -> float:
    return product["price"] * product["quantity"]


# 6. Generics and TypeVar

T = TypeVar("T")


def get_first(items: list[T]) -> T:
    return items[0]


def get_last(items: list[T]) -> T:
    return items[-1]


if __name__ == "__main__":
    print(calculate_total(100.0, 3))
    print(calculate_average([80.0, 90.0, 100.0]))

    print(find_product(1))
    print(find_product(99))

    print(format_identifier(101))
    print(format_identifier("KEYBOARD-01"))

    print(process_any("keyboard"))
    print(process_object("mouse"))

    product: ProductData = {
        "id": 1,
        "name": "Keyboard",
        "price": 100.0,
        "quantity": 5
    }

    print(calculate_stock_value(product))

    print(get_first(["Keyboard", "Mouse"]))
    print(get_last([10, 20, 30]))
