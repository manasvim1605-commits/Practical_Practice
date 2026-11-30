class Employee:
    def __init__(self,name, salary):
        self.name=name
        self.salary=salary
class Department:
    def __init__(self):
        self.emp=[]
    def add_emp(self,employee):
        self.emp.append(employee)
    def display(self):
            for s in self.emp:
                print("Name:", s.name)
                print("Salary:", s.salary)

name=input("Name: ")
salary = int(input("Enter Salary: "))
e=Employee(name,salary)
d=Department()
d.add_emp(e)
d.display()

        