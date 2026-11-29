
from functools import wraps


# 1. Iterators

products = ["Keyboard", "Mouse", "Monitor"]

product_iterator = iter(products)

print(next(product_iterator))
print(next(product_iterator))
print(next(product_iterator))


# 2. Generators

def generate_product_ids():
    yield 101
    yield 102
    yield 103


for product_id in generate_product_ids():
    print(product_id)


# 3. Generator expressions

product_ids = (product_id for product_id in range(101, 104))

for product_id in product_ids:
    print(product_id)


# 4. Decorators

def log_execution(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Function is starting...")
        result = func(*args, **kwargs)
        print("Function has finished.")
        return result

    return wrapper


@log_execution
def get_product(product_id: int) -> str:
    return f"Product {product_id}"


print(get_product(101))
