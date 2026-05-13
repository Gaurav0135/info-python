class FoodItem:
    def __init__(self, price):
        
        self.__price = price
        
    # def get_name(self):
    #     return self.__item
    
    def get_price(self):
        return self.__price
    
    
class Pizza(FoodItem):
    def price(self):
        qty = 2
        price = self.get_price() * qty
        return price
    
class Burger(FoodItem):
    def price(self):
        qty = 5
        return self.get_price() * qty
    
class Sandwich(FoodItem):
    def price(self):
        qty = 4
        return self.get_price() * qty
    

p1 = Pizza(100)
print(p1.price())

b1 = Burger(200)
print(b1.price())

s1 = Sandwich(150)
print(s1.price())

print(f"total bill is : {p1.price() +b1.price() +  s1.price()}")