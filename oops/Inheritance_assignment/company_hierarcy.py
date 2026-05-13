class Person:
    def __init__(self,name):
        self.__name = name
        
    def get_name(self):
        return self.__name

class Employee(Person):
    def work(self):
        return "making ppt ...."

class Manager(Employee):
    def work(Self):
        return "review work ...."
    

p1 = Employee("Gaurav")
print(f"{p1.work()}")

p2 = Manager("Suraj")
print(f"{p2.work()}")

print(p1.work())
print(p2.work())
    
    

