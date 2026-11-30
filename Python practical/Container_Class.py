class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks


class Classroom:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):
        for s in self.students:
            print("Name:", s.name)
            print("Marks:", s.marks)


s1 = Student("Mana", 85)
s2 = Student("Vedant", 90)

c = Classroom()

c.add_student(s1)
c.add_student(s2)

c.display_students()