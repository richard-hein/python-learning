
from dataclasses import dataclass


# 1. __str__ and __repr__

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f"{self.name} - ${self.price} ({self.quantity} pcs)"

    def __repr__(self):
        return (
            f"Product(name={self.name!r}, "
            f"price={self.price!r}, quantity={self.quantity!r})"
        )


product = Product("Keyboard", 100, 5)

print(str(product))
print(repr(product))


# 2. Operator overloading: __eq__

class ComparableProduct:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __eq__(self, other):
        if not isinstance(other, ComparableProduct):
            return NotImplemented

        return self.name == other.name and self.price == other.price


p1 = ComparableProduct("Keyboard", 100)
p2 = ComparableProduct("Keyboard", 100)

print(p1 == p2)  # True


# 3. Properties

class ValidatedProduct:
    def __init__(self, price):
        self._price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, new_price):
        if new_price < 0:
            raise ValueError("Price cannot be negative")

        self._price = new_price


product = ValidatedProduct(100)
product.price = 150
print(product.price)


# 4. Dataclasses

@dataclass
class DataProduct:
    name: str
    price: float
    quantity: int


p1 = DataProduct("Keyboard", 100.0, 5)
p2 = DataProduct("Keyboard", 100.0, 5)

print(p1)
print(p1 == p2)  # True

p1.price = 150.0
print(p1)
print(p1 == p2)  # False


# 5. Frozen dataclass

@dataclass(frozen=True)
class ImmutableProduct:
    name: str
    price: float


immutable_product = ImmutableProduct("Mouse", 50.0)

# This would raise FrozenInstanceError:
# immutable_product.price = 60.0
