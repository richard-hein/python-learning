class Product:
    def __init__(self, name, price):
        self.name = name
        self._price = price
        
    def display(self):
        print(f"Name: {self.name}\nPrice: {self._price}")

    def get_price(self):
        return self._price

    def set_price(self, new_price):
        if new_price < 0:
            raise ValueError("Price cannot be negative")

        self._price = new_price
        
    

class PhysicalProduct(Product):
    def __init__(self, name, price, weight):
        super().__init__(name, price)
        self.weight = weight
        
    def display(self):
        print("Physical Product")
        

class DigitalProduct(Product):
    def __init__(self, name, price,download_url):
        super().__init__(name, price)
        self.download_url = download_url
        
    def download(self):
        print(f"Download Url: {self.download_url}")
        
    def display(self):
        print("Digital Product")
    
   
   
        
digital = DigitalProduct(
    "Python Course",
    50,
    "https://example.com/course"
)

digital.display()
digital.download()

products = [
    PhysicalProduct("Iphone",999,128),
    DigitalProduct("Netflix Plan", 200,"https://netflix/plan")
]

for product in products:
    product.display()

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

class Order:
    def __init__(self):
        self.products = []
        
    def add_product(self,product):
        self.products.append(product)
        
    def calculate_total(self):
        return sum(product.price for product in self.products)
    
keyboard = Product("Keyboard", 100)
mouse = Product("Mouse", 50)

order = Order()

order.add_product(keyboard)
order.add_product(mouse)

print(order.calculate_total())