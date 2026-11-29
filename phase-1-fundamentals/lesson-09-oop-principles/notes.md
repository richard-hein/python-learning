# Lesson 09 — OOP Principles

## 1. Encapsulation

Encapsulation means keeping data and the operations that work on that data together while controlling how that data is accessed or modified.

### Python example

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self._price = price

    def get_price(self):
        return self._price

    def set_price(self, new_price):
        if new_price < 0:
            raise ValueError("Price cannot be negative")

        self._price = new_price
```

### Important points

- `_price` indicates that an attribute is intended for internal use.
- A single underscore is a convention, not strict access control.
- `__price` triggers name mangling.
- Validation protects the object's state from invalid updates.
- Initial values should also be validated.

### Java comparison

Java uses access modifiers such as `private`, `protected`, and `public`.

Python relies more heavily on conventions and developer discipline.

---

## 2. Inheritance

Inheritance allows one class to reuse and extend the behavior of another class.

### Python example

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display(self):
        print(f"{self.name}: {self.price}")


class DigitalProduct(Product):
    def __init__(self, name, price, download_url):
        super().__init__(name, price)
        self.download_url = download_url

    def download(self):
        print(f"Download URL: {self.download_url}")
```

### Important points

- `class DigitalProduct(Product)` establishes inheritance.
- `super()` delegates to the next class in the Method Resolution Order (MRO).
- `super().__init__()` initializes inherited attributes.
- Child classes inherit parent methods unless they override them.
- MRO determines the order in which Python searches for methods.

### Java comparison

Python:

```python
class DigitalProduct(Product):
    ...
```

Java:

```java
class DigitalProduct extends Product {
    ...
}
```

---

## 3. Polymorphism

Polymorphism means different objects can respond differently to the same method call.

### Python example

```python
class Product:
    def display(self):
        print("General product")


class PhysicalProduct(Product):
    def display(self):
        print("Physical product")


class DigitalProduct(Product):
    def display(self):
        print("Digital product")


products = [
    PhysicalProduct(),
    DigitalProduct()
]

for product in products:
    product.display()
```

### Important points

- Method overriding allows child classes to provide their own implementation.
- The same method call can produce different behavior depending on the actual object.
- Python uses dynamic method dispatch.
- This is closely related to runtime polymorphism in Java.

### Duck typing

Python also supports duck typing.

The idea is:

"If an object behaves like what we need, we can use it."

```python
class PDFReport:
    def export(self):
        print("Exporting PDF")


class CSVReport:
    def export(self):
        print("Exporting CSV")


def generate_report(report):
    report.export()
```

`generate_report()` doesn't need to know the concrete class. It only needs an object that supports `export()`.

---

## 4. Composition

Composition means building a class using objects of other classes.

### Python example

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Order:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        return sum(
            product.price for product in self.products
        )
```

### Important points

- An `Order` contains `Product` objects.
- An `Order` is not a `Product`.
- Composition represents a has-a relationship.
- Objects collaborate without requiring inheritance.
- Composition often helps reduce coupling and makes systems easier to change.

### Inheritance vs Composition

| Inheritance                          | Composition                    |
| ------------------------------------ | ------------------------------ |
| Is-a relationship                    | Has-a relationship             |
| Reuses and extends class behavior    | Combines collaborating objects |
| Example: DigitalProduct is a Product | Example: Order has OrderItems  |

---

## 5. When Should We Use Each Principle?

| Principle     | Typical use                                                     |
| ------------- | --------------------------------------------------------------- |
| Encapsulation | Protecting object state and enforcing valid updates             |
| Inheritance   | Modeling genuine specialization                                 |
| Polymorphism  | Supporting different implementations through a common interface |
| Composition   | Building larger objects from smaller collaborating objects      |

No single principle is universally better. Choose based on the domain relationship and design requirements.

## Key Takeaways

1. Encapsulation protects object state.
2. Inheritance supports specialization and reuse.
3. Polymorphism allows different implementations behind a common method or interface.
4. Composition builds complex objects from collaborating objects.
5. Avoid inheritance solely to reuse a few lines of code.
6. Prefer clear relationships and maintainable designs over unnecessary complexity.

## Practice

Completed exercises:

- Product price validation using encapsulation.
- DigitalProduct and PhysicalProduct using inheritance.
- Method overriding using polymorphism.
- Order containing Product objects using composition.
