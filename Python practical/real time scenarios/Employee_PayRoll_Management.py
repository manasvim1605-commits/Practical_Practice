import salary_module as s
class Employee:
    def __init__(self, id, name):
        self.id=id
        self.name=name

    def display(self):
        print("Employee ID:", self.id)
        print("Name:", self.name)

class Manager(Employee):
    def __init__(self, id, name, bonus, salary):
        super().__init__(id,name)
        self.bonus=bonus
        self.salary=salary
    def total_salary(self):
        return self.salary + self.bonus
    def display(self):
        print("Manager Details")
        print("Employee ID:", self.id)
        print("Name:", self.name)
        print("Basic Salary:", self.salary)
        print("Bonus:", self.bonus)
        print("Total Salary:", self.total_salary())

try:
    id=int(input("Enter the employee Id: "))
    name = input("Enter name: ")
    salary = float(input("Enter basic salary: "))
    bonus = float(input("Enter bonus: "))

    if salary<0 or bonus<0:
        raise ValueError("Salaey and bonus cannot be negative")
    
    m = Manager(id, name, salary, bonus)

    m.display()

    annual = s.annual_salary(m.total_salary())
    print("Annual Salary:", annual)

except ValueError as e:
    print("Error:", e)

