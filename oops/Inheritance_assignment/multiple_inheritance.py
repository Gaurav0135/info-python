class Father:
    def __init__(self, salery):
        self.salery = salery
        
    def get_salery(self):
        return self.__salery

class Mother:
    
    def food(self):
        food = "rasmalai"


    def get_food(self):
        return self.food()
    
class Child(Father, Mother):
    
    def salery():
        print(super().get_salery())
    
    def food():
        print(super().get_food())
    
    
c1 = Child(25000)
print(c1.salery())
print(c1.food())