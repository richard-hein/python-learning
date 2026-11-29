# Lesson 7: importing functions from another module

from inventory import calculate_stock_value, is_in_stock

total = calculate_stock_value(50, 10)
print(f"Stock value: {total}")

if is_in_stock(10):
    print("In stock!")
else:
    print("Out of stock!")
