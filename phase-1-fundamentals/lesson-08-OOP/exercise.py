class Product:
    def __init__(self,name, price,quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
        
    def calculate_stock_value(self):
        return self.price * self.quantity
    
    def display_info(self):
        stock_value = self.calculate_stock_value()
        print(f"Product: {self.name}\nPrice: {self.price}\nQuantity: {self.quantity}\nStock value: {stock_value}\n\n")
        

product1 = Product("Keyboard", 100,5)
product2 = Product("Mouse", 50,10)
product1.display_info()
product2.display_info()