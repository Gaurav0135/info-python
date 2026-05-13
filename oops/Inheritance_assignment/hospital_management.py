class Hospital:
    def __init__(self,name):
        self.__name = name
        
    def get_name(self):
        return self.__name
    
    def duties(Self):
        print("Hospital staff duties")
        
    
    
class Doctor(Hospital):
    
    def duties(self):
        print(f"{self.get_name()} responsibility is to check the patient")
     
class Nurse(Hospital):  
    def duties(self):
        print(f"{self.get_name()} Nurse responsibility is to assist Doctor")
  
class Recep(Hospital):      
    def duties(self):
        print(f"{self.get_name()} recep.. responsibilty is to entertain the patient relative")
        
    
d1 = Doctor("dr raj")
n1 = Nurse("vandu")
r1 = Recep("raj")

d1.duties()
n1.duties()
r1.duties()
