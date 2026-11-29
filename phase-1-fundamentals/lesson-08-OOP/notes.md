# Lesson 08 — Python OOP Basics

## 1. What is OOP?

Object-Oriented Programming (OOP) is a programming paradigm that organizes code around objects.

An object combines:

- **Attributes:** Data or state belonging to an object.
- **Methods:** Functions that define the object's behavior.

## 2. Classes and Objects

- A **class** is a blueprint for creating objects.
- An **object** is an instance of a class.
- Multiple objects can be created from the same class.
- Each object maintains its own instance attributes.

Example:

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

product1 = Product("Keyboard", 100)
product2 = Product("Mouse", 50)
```

`product1` and `product2` are separate objects with independent state.

## 3. The `__init__()` Method

`__init__()` initializes an object's attributes when an instance is created.

```python
def __init__(self, name, price):
    self.name = name
    self.price = price
```

Important:

- `__init__()` is an initializer, not technically the method that creates the object.
- `__new__()` is responsible for creating the instance.
- `__init__()` initializes the created instance.

## 4. Understanding `self`

`self` refers to the current instance of the class.

```python
class Product:
    def display(self):
        print(self.name)
```

Important points:

- Python explicitly declares `self` as the first parameter of an instance method.
- Python automatically passes the correct instance when an instance method is called.
- `self` is a convention, not a reserved keyword.
- It is conceptually similar to Java's `this`.

For example:

```python
product1.display()
```

Conceptually, Python handles this like:

```python
Product.display(product1)
```

## 5. Instance Attributes and Instance Methods

**Instance attributes** store data belonging to a particular object.

```python
self.name = name
self.price = price
```

**Instance methods** operate on the current object.

```python
def calculate_stock_value(self):
    return self.price * self.quantity
```

Each object can produce a different result because it has its own state.

## 6. Calling Methods Inside Other Methods

An instance method can call another instance method using `self`.

```python
def display_info(self):
    stock_value = self.calculate_stock_value()
```

This allows us to reuse behavior instead of duplicating logic.

## 7. Calculated Attributes

When a value can be calculated from existing attributes, we don't always need to store it separately.

For example:

```python
def calculate_stock_value(self):
    return self.price * self.quantity
```

Stock value is calculated from price and quantity.

This avoids maintaining duplicated data that could become inconsistent.

## 8. Java Comparison

| Python                   | Java               |
| ------------------------ | ------------------ |
| `class Product:`         | `class Product {}` |
| `__init__()`             | Constructor        |
| `self`                   | `this`             |
| Instance attribute       | Instance field     |
| Instance method          | Instance method    |
| `product = Product(...)` | `new Product(...)` |

The key difference: Python explicitly declares `self` in the method definition, while Java provides `this` implicitly.

## Key Takeaways

- A class is a blueprint; an object is an instance.
- Objects maintain their own state.
- `self` refers to the current instance.
- `__init__()` initializes instance attributes.
- Instance methods can access attributes through `self`.
- Methods can call other methods using `self`.
- Calculate derived values when appropriate instead of unnecessarily storing duplicated data.

## Practice

Build a `Product` class with:

- `name`
- `price`
- `quantity`
- `calculate_stock_value()`
- `display_info()`

Completed in `exercise.py`.
