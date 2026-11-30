#Requirements:
#1. Create a constructor.
#2. Accept employee name, employee ID and salary.
#3. Store these values using self.
#4. Create an object.
#5. Display employee details using a method.

class Employee:
    def __init__(self, name, id, salary):
        self.name=name
        self.id=id
        self.salary=salary
    
    def display(self):
        print("Name: ",self.name)
        print("Id: ",self.id)
        print("Salary: ",self.salary)


name=input("Name: ")
id=int(input("Id: "))
salary=int(input("Salary: "))
emp=Employee(name,id,salary)

emp.display()