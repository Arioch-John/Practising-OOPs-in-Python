class Student:
    def __init__ (self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.courses = []  

    def enroll(self, course):
        self.courses.append(course)  

    def display_courses(self):
        print(f"{self.name} is enrolled in: ")
        for course in self.courses:
            print(f" - {course.name} ({course.code})")


class Course:
    def __init__ (self, name, code, credits):
        self.name = name
        self.code = code
        self.credits = credits

    def info(self):
        print(f"{self.name} - {self.code}({self.credits} credits)")

c1 = Course("Mathematics", " MATH101 ", 4)
c2 = Course("Python Programming", " CS102 ", 3 )

s1 = Student("Ayaan", "ST123" )

s1.enroll(c1)
s1.enroll(c2)

s1.display_courses()