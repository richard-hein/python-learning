class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display(self):
        print(f"{self.name}: {self.price}")


product1 = Product("Keyboard", 100)
product2 = Product("Mouse", 50)

product1.display()
product2.display()

# Demonstrate independent object state
product1.price = 200

print(product1.price)  # 200
print(product2.price)  # 50