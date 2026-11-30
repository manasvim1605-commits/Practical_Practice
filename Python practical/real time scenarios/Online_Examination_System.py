import datetime
import threading
import time


class Student:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.__marks = 0
        self.set_marks(marks)

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            raise ValueError("Marks must be between 0 and 100")

    def display(self):
        print("Roll No:", self.roll)
        print("Name:", self.name)
        print("Marks:", self.__marks)


class Result:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display(self):
        total = 0

        for s in self.students:
            s.display()
            total += s.get_marks()
            print("----------------")

        if len(self.students) > 0:
            average = total / len(self.students)
            print("Average Marks:", average)


def show_numbers():
    for i in range(1, 6):
        print("Number:", i)
        time.sleep(1)


def show_letters():
    for ch in "ABCDE":
        print("Letter:", ch)
        time.sleep(1)


r = Result()

try:
    n = int(input("Enter number of students: "))

    for i in range(n):
        roll = int(input("Enter roll number: "))
        name = input("Enter name: ")
        marks = float(input("Enter marks: "))

        s = Student(roll, name, marks)
        r.add_student(s)

    print("\nStudent Results")
    r.display()

    print("Exam Date:", datetime.date.today())

    t1 = threading.Thread(target=show_numbers)
    t2 = threading.Thread(target=show_letters)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Examination process completed.")

except ValueError as e:
    print("Error:", e)