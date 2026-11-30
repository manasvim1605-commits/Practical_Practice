
class Father:
    def show_father(self):
        print("Father class")

class Mother:
    def show_mother(self):
        print("Mother class")

class Child(Father, Mother):
    def display(self):
        print("Child class")

c = Child()
c.show_father()
c.show_mother()
c.display()
#FOLLOWS METHOD RESOLUTION ORDER
