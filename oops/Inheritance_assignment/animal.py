class Animal:
    
    def sound(self):
        print("Animal sound system")
    
class Dog(Animal):
    def sound(self):
        print("Dog is barking ... ")

class Cat(Animal):
    def sound(self):
        print("cat says meauuu ...")

class Cow(Animal):
    def sound(self):
        print("cow says something ...")        
        

d = Dog()
c = Cat()
cow = Cow()

d.sound()
c.sound()
cow.sound()