def consume_iterator(items):
    # iter() -> creates an iterator.
    iterator = iter(items);
    
    while True:
        try:
            # next() -> requests one items
            item_iterator = next(iterator)
            print(item_iterator)
        except StopIteration:
            break

    
products = ["Keyboard", "Mouse", "Monitor"]
consume_iterator(products)


    
def generate_product_ids():
    yield 101
    yield 102
    yield 103

product_ids = generate_product_ids()

print(next(product_ids))
print(next(product_ids))
print(next(product_ids))

for product_id in generate_product_ids():
    print(product_id)


def log_execution(func):
    def wrapper():
        print("Function is starting...")
        func()
        print("Function has finished.")
    return wrapper

@log_execution
def get_products():
    print("Fetching products from database...")
    
get_products()