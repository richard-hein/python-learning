# Lesson 4: Mutability, references, and copying

# Two names can refer to the same list.
first = [1, 2, 3]
second = first
second.append(4)
print(first)   # [1, 2, 3, 4]
print(second)  # [1, 2, 3, 4]

# A shallow copy creates a new outer list.
products = [
    {"name": "Keyboard", "price": 100},
    {"name": "Mouse", "price": 40},
]
backup = products.copy()
backup.append({"name": "Monitor", "price": 200})
print(len(products))  # 2
print(len(backup))    # 3

# But nested dictionaries are still shared in a shallow copy.
backup[0]["price"] = 150
print(products[0]["price"])  # 150

# A deep copy recursively copies nested objects.
import copy

independent_backup = copy.deepcopy(products)
independent_backup[0]["price"] = 999
print(products[0]["price"])  # 150
print(independent_backup[0]["price"])  # 999
