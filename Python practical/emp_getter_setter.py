class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    # Getter
    def get_salary(self):
        return self.__salary

    # Setter
    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
        else:
            print("Invalid Salary")

    # Display
    def display(self):
        print("Employee Name:", self.name)
        print("Salary:", self.__salary)


name = input("Enter Employee Name: ")
salary = int(input("Enter Salary: "))

e1 = Employee(name, salary)

print("\nOriginal Details:")
e1.display()

new_salary = int(input("\nEnter Updated Salary: "))
e1.set_salary(new_salary)

print("\nUpdated Details:")
e1.display()