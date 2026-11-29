
# 1. Encapsulation

class Product:
    def __init__(self, name, price):
        self.name = name
        self._price = price

    def get_price(self):
        return self._price

    def set_price(self, new_price):
        if new_price < 0:
            raise ValueError("Price cannot be negative")
        self._price = new_price


# 2. Inheritance

class DigitalProduct(Product):
    def __init__(self, name, price, download_url):
        super().__init__(name, price)
        self.download_url = download_url

    def download(self):
        print(f"Downloading from: {self.download_url}")


# 3. Polymorphism

class PhysicalProduct(Product):
    def display(self):
        print(f"Physical product: {self.name}")


class DownloadableProduct(Product):
    def display(self):
        print(f"Digital product: {self.name}")


products = [
    PhysicalProduct("Keyboard", 100),
    DownloadableProduct("Python Course", 50)
]

for product in products:
    product.display()


# 4. Composition

class Order:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        return sum(product.get_price() for product in self.products)


order = Order()
order.add_product(Product("Mouse", 50))
order.add_product(Product("Monitor", 200))

print("Order total:", order.calculate_total())
