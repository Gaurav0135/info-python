class Vehicle:
    
    def __init__(self, name):
        self.name = name


class InsuredVehicle(Vehicle):
    
    def __init__(self, name, insurance_rate):
        super().__init__(name)
        self.insurance_rate = insurance_rate


class Car(InsuredVehicle):
    
    def __init__(self, name, insurance_rate, price):
        super().__init__(name, insurance_rate)
        self.price = price
        
    def calculate_insurance(self):
        amount = (self.price * self.insurance_rate) / 100
        print("Insurance Amount:", amount)


c = Car("BMW", 5, 2000000)

print("Car Name:", c.name)
c.calculate_insurance()