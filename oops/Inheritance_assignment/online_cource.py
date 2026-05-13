class Course:
    
    def course_info(self):
        print("Course Available")


class ProgrammingCourse(Course):
    
    def programming_language(self):
        print("Programming Course Started")


class PythonCourse(ProgrammingCourse):
    
    def certification(self):
        print("Python Certification Provided")


p = PythonCourse()

p.course_info()
p.programming_language()
p.certification()