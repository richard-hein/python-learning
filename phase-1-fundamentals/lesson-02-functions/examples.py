# Lesson 2: Functions

def calculate_stock_value(price, quantity):
    return price * quantity


def is_in_stock(quantity):
    return quantity > 0


def calculate_order_total(price, quantity):
    total = price * quantity
    discount_rate = 0.10

    if total > 500:
        return total - (total * discount_rate)

    return total


stock_value = calculate_stock_value(50, 10)
print(f"Stock value: {stock_value}")

print(f"In stock: {is_in_stock(10)}")
print(f"Order total: {calculate_order_total(100, 6)}")

# A function without an explicit return statement returns None.
def announce():
    print("Order received")


result = announce()
print(result)  # None
