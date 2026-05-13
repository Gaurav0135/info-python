class BankAccount:
    
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        
    def deposit(self, amount):
        self.balance += amount
        print(f"{amount} deposited successfully")
        
    def withdraw(self, amount):
        print("Withdrawal rules depend on account type")
        
    def show_balance(self):
        print(f"Available Balance: {self.balance}")


class SavingsAccount(BankAccount):
    
    
    def withdraw(self, amount):
        
        if self.balance - amount >= 1000:
            self.balance -= amount
            print(f"{amount} withdrawn from Savings Account")
        else:
            print("Minimum balance of 1000 must be maintained")


class CurrentAccount(BankAccount):
    
    
    def withdraw(self, amount):
        
        if self.balance + 5000 >= amount:
            self.balance -= amount
            print(f"{amount} withdrawn from Current Account")
        else:
            print("Overdraft limit exceeded")



s1 = SavingsAccount("Gaurav", 10000)
c1 = CurrentAccount("Rahul", 5000)

s1.withdraw(8500)
s1.show_balance()

print()

c1.withdraw(9000)
c1.show_balance()