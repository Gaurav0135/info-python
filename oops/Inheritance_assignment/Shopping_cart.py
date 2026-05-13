class Shoping:
    def __init__(self, name, price):
        self.__name = name
        self.__price = price
        
    def get_name(self):
        return self.__name
    
    def get_price(self):
        return self.__price
    
    def shop(self):
        print("Welcome to e-cart")
        
    
class Electronics(Shoping):
    def category(self):
        print(f"{self.get_name()} is lie in Electronic items and price is {self.get_price()} ")
        
class Grocery(Shoping):
    def category(self):
        print(f"{self.get_name()} is lie in grocessary items and price is {self.get_price()} ")
        
        
class Clothing(Shoping):
    def category(self):
        print(f"{self.get_name()} is lie in grocessary items and price is {self.get_price()} ")
        
        
e1 = Electronics("Laptop ", 52000)
e1.category()
        
g1 = Grocery("kurkure", 20)
g1.category()

