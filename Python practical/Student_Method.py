class Student:

    clg="IMCC"
    def __init__(self,name,marks1,marks2,):
        self.name=name
        self.marks1=marks1
        self.marks2=marks2
    
    #instance methode
    def display(self):
        print("Name:", self.name)
        print("Marks 1:", self.marks1)
        print("Marks 2:", self.marks2)

    #class method
    @classmethod
    def display_clg(cls):
        print("College: ",cls.clg)

     # Static Method
    @staticmethod
    def calculate(m1,m2):
        print("Total marks: ",m1+m2)

name=input("Enter your name: ")
m1=int(input("Enter ur 1st sub marks: "))
m2=int(input("Enter ur 1st sub marks: "))
clg=input("Enter your clg: ")

s=Student(name,m1,m2)

print("\n--- Student Details ---")
s.display()

print("\n--- College Details ---")
Student.display_clg()

print("\n--- Total Marks ---")
Student.calculate(m1, m2)
