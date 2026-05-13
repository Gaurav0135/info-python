class Person:
    
    def __init__(self, name):
        self.name = name
        
    def display_person(self):
        print("Name:", self.name)


class Student(Person):
    
    def __init__(self, name, roll_no):
        super().__init__(name)
        self.roll_no = roll_no
        
    def display_student(self):
        print("Roll No:", self.roll_no)


class GraduateStudent(Student):
    
    def __init__(self, name, roll_no, thesis):
        super().__init__(name, roll_no)
        self.thesis = thesis
        
    def display_thesis(self):
        print("Thesis Topic:", self.thesis)


g = GraduateStudent("Rahul", 12, "Artificial Intelligence")

g.display_person()
g.display_student()
g.display_thesis()