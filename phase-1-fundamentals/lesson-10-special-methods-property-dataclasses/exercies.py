from dataclasses import dataclass

class Product:
    def __init__(self, name, price,quantity):
        self.name = name
        self.price= price
        self.quantity=quantity
        
    def __str__(self):
        return f"{self.name} - ${self.price} (Quantity: {self.quantity!r})"
    
    def __repr__(self):
        return f"Product(name={self.name!r}, price={self.price!r}, quantity={self.quantity!r})"
    
    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.name == other.name and self.price == other.price
    

product1 = Product("Keyboard", 100, 5)
product2 = Product("Keyboard", 100, 10)
product3 = Product("Mouse", 50, 5)

print(product1==product2)
print(product2==product3)
# print(str(product))
# print(repr(product))



class Product2: 
    def __init__(self,price):
        self._price = price
    
    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self, new_price):
        if new_price <0 :
            raise ValueError("Price cannot be negative")
        
        self._price= new_price
        
    
product = Product2(100)

print(product.price)

product.price = 150
print(product.price)

@dataclass
class Product3:
    name: str
    price: float
    quantity: int
    
product4 = Product3("Keyboard", 100.0,5)
product5 = Product3("Keyboard", 100.0,5)


product4.price = 150.0
print(product4)
print(product4 == product5)