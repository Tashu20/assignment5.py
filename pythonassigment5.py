# Base class Person
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_person(self):
        print("Name:", self.name)
        print("Age :", self.age)


# Derived class Student
class Student(Person):
    def __init__(self, name, age, course, m1, m2, m3):
        super().__init__(name, age)
        self.course = course
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def show_student(self):
        self.show_person()
        print("Course:", self.course)

    def total_marks(self):
        return self.m1 + self.m2 + self.m3


# Derived class Exam
class Exam(Student):
    def __init__(self, name, age, course, m1, m2, m3):
        super().__init__(name, age, course, m1, m2, m3)

    def show_exam_details(self):
        self.show_student()
        print("Marks in 3 subjects:", self.m1, self.m2, self.m3)
        print("Total Marks:", self.total_marks())


# Creating object & displaying details
obj = Exam("Tashu", 19, "BCA", 85, 90, 88)
obj.show_exam_details()