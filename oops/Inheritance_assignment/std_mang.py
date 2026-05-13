class Person:
    print("hi i am a person")
    

class student(Person):
    def role(self):
        print("Student")
        
class Teacher(Person):
    def role(self):
        print("Teacher")
        
        
t1 = Teacher()
t1.role()