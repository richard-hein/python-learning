# Lesson 1: Python basics

# Variables and common data types
product_name = "Keyboard"       # str
price = 50.0                    # float
quantity = 10                   # int
is_active = True                # bool
nothing = None                  # NoneType

print(f"Product: {product_name}")
print(f"Price: {price}")
print(f"Quantity: {quantity}")
print(f"Active: {is_active}")

# Conditions
if quantity > 0:
    print("In stock")
elif quantity == 0:
    print("Out of stock")
else:
    print("Invalid quantity")

# Loops
products = ["Keyboard", "Mouse", "Monitor"]

for product in products:
    print(product)

for number in range(3):
    print(f"Iteration: {number}")

# Python truthiness
if products:
    print("The product list is not empty")

# Common operator differences from JavaScript:
# Python: and, or, not, ==, !=
# JavaScript: &&, ||, !, ===, !==
