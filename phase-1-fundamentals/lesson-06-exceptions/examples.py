# Lesson 6: Exception handling

def calculate_unit_price(total_price, quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    return total_price / quantity


try:
    result = calculate_unit_price(500, 5)
except ValueError as error:
    print(error)
else:
    print(f"Calculation successful: {result}")
finally:
    print("Calculation finished")

# Change quantity to 0 to see the ValueError handled.
