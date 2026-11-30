class Student:
    def __init__(self, name, marks):
        self.name = name
        self.__marks = marks

    # Getter
    def get_marks(self):
        return self.__marks

    # Setter
    def set_marks(self, marks):
        if marks >= 0 and marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")

    def display(self):
        print("Name:", self.name)
        print("Marks:", self.__marks)


# Taking user input
name = input("Enter student name: ")
marks = int(input("Enter marks: "))

# Creating object
s1 = Student(name, marks)

print("\nOriginal Details:")
s1.display()

# Updating marks
new_marks = int(input("\nEnter updated marks: "))
s1.set_marks(new_marks)

print("\nUpdated Details:")
s1.display()