class Ticket:
    def __init__(self, name):
        self.__name = name
        
    def get_name(self):
        return self.__name
    

class GoldTicket(Ticket):
    def Ticket(self):
        print(f"{self.get_name()} Gold Ticket")

class PlatinumTicket(Ticket):
    def Ticket(self):
        print(f"{self.get_name()} Platinium Ticket")
    
    
class VIP_Ticket(Ticket):
    def Ticket(self):
        print(f"{self.get_name()} VIP Ticket")
        
        
g1 = GoldTicket("Gaurav")
g1.Ticket()
    

