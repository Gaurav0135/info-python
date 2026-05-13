class LibraryItem:
    
    def __init__(self, name):
        self.name = name
        self.is_borrowed = False
        
    def borrow(self):
        print("Borrowing rules for library items")


class Book(LibraryItem):
    
    def borrow(self):
        
        if not self.is_borrowed:
            self.is_borrowed = True
            print(f"Book '{self.name}' borrowed successfully")
        else:
            print(f"Book '{self.name}' is already borrowed")


class Magazine(LibraryItem):
    
    def borrow(self):
        
        if not self.is_borrowed:
            self.is_borrowed = True
            print(f"Magazine '{self.name}' borrowed successfully")
        else:
            print(f"Magazine '{self.name}' is already borrowed")


class Newspaper(LibraryItem):
    
    def borrow(self):
        print(f"Newspaper '{self.name}' cannot be borrowed")


# Objects
b1 = Book("Python Basics")
m1 = Magazine("Tech World")
n1 = Newspaper("The Times")

# Borrowing
b1.borrow()
b1.borrow()

print()

m1.borrow()

print()

n1.borrow()