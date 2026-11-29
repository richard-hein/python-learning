# Lesson 3: Collections

# List: ordered and mutable
products = ["Keyboard", "Mouse", "Monitor"]
products.append("Webcam")
print(products)

# Tuple: ordered and immutable (the tuple structure cannot be reassigned)
dimensions = (1920, 1080)
print(dimensions)

# Set: unique elements
categories = {"hardware", "accessories", "hardware"}
print(categories)

# Dictionary: key-value pairs
product = {
    "name": "Keyboard",
    "price": 120,
    "quantity": 5,
}
print(product["name"])
print(product.get("sku"))              # None if key is missing
print(product.get("sku", "UNKNOWN"))   # supplied default

# List comprehension: create a list from an iterable
prices = [50, 120, 200, 80]
expensive_prices = [price for price in prices if price > 100]
print(expensive_prices)

# Filtering dictionaries and extracting names
catalog = [
    {"name": "Mouse", "price": 40},
    {"name": "Keyboard", "price": 120},
]
expensive_product_names = [
    item["name"] for item in catalog if item["price"] > 100
]
print(expensive_product_names)
