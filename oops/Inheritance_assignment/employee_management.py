class Employee:
    
    total = 0
    def __init__(self, name, salery):
        self.__name = name
        self.__salery = salery
        
    def get_Salery(self):
        return self.__salery    
        
    
    
    
    def cal_salery(self):
        print(f"Salery : {self.salery}")



class Developer(Employee):
    def cal_salery(self):
        return self.get_Salery()
    
    
class Tester(Employee):
    def cal_salery(self):
        return self.get_Salery()
    

class HR(Employee):
    def cal_salery(self):
        # salery = 15000
        return self.get_Salery()
    
    
d1 = Developer("Gaurav" , 10000)
t1 = Tester("Luky" , 15000)
h1 = HR("rahul" , 12000)
    
print(f"Total salery is : {d1.cal_salery() + t1.cal_salery() + h1.cal_salery()}")
print(t1.cal_salery())
print(h1.cal_salery())


    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
   