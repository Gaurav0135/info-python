class Device:
    def __init__(self):
        pass
        
    def charging(self):
            print("it support charging using solar pannels")
            
    def wifi(self):
        print("it also provide wifi support")
                

class Smart_Phone(Device):
    def charge(self):
        print(super().wifi())
        return super().charging()
    

class Smart_Tv(Device):
    def charge(self):
        print(super().wifi())
        return super().charge()
    

p1= Smart_Phone()
p1.charge()

p2 = Smart_Tv()
print(p2)

