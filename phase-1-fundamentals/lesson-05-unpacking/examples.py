# Lesson 5: Unpacking and enumerate

numbers = [10, 20, 30, 40, 50]

first, *middle, last = numbers
print(first)   # 10
print(middle)  # [20, 30, 40]
print(last)    # 50

# enumerate provides an index and the corresponding value.
for index, number in enumerate(numbers):
    print(f"Index: {index}, Value: {number}")

# Dictionary unpacking into variables iterates over keys.
user = {"name": "Alex", "role": "admin"}
name, role = user
print(name, role)

# Dictionary merging/unpacking
extra = {"active": True}
combined = {**user, **extra}
print(combined)
