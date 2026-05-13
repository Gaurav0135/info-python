class Vehicle:
    print("parent class vehicale")
    
    def start(self):
        print("your vehicle is started ...")
        
    def stop(self):
        print("your vehicle is stop write now")
    
    
class Car(Vehicle):
    def start(self):
        return super().start()
    
    def stop(self):
        return super().stop()
      
class Bike(Vehicle):
    def start(self):
        return super().start()
    
    def stop(self):
        return super().stop()
        
class Bus(Vehicle):
    def start(self):
        return super().start()
    
    def stop(self):
        return super().stop()
    
    
c1 = Car()
c1.start()