import datetime

class Student:
    def __init__(self, roll, name, m1, m2, m3):
        self.roll = roll
        self.name = name
        self.__marks = [m1, m2, m3]

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        for m in marks:
            if m < 0 or m > 100:
                raise ValueError("Invalid marks")
        self.__marks = marks

    def total(self):
        return sum(self.__marks)

    def average(self):
        return self.total() / 3

    def display(self):
        print("Roll:", self.roll)
        print("Name:", self.name)
        print("Marks:", self.__marks)
        print("Total:", self.total())
        print("Average:", self.average())


class Result:
    def __init__(self):
        self.students = []

    def add_student(self, s):
        self.students.append(s)

    def display_all(self):
        for s in self.students:
            s.display()
            print("-------------")


r = Result()

try:
    n = int(input("Enter number of students: "))

    for i in range(n):
        roll = int(input("Roll: "))
        name = input("Name: ")
        m1 = float(input("Subject 1: "))
        m2 = float(input("Subject 2: "))
        m3 = float(input("Subject 3: "))

        s = Student(roll, name, m1, m2, m3)
        s.set_marks([m1, m2, m3])
        r.add_student(s)

    r.display_all()
    print("Exam Date:", datetime.date.today())

except ValueError as e:
    print("Error:", e)