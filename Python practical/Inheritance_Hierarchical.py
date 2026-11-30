
class Parent:
    def display(self):
        print("Parent class")

class Child1(Parent):
    def show1(self):
        print("Child 1")

class Child2(Parent):
    def show2(self):
        print("Child 2")

c1 = Child1()
c2 = Child2()

c1.display()
c1.show1()

c2.display()
c2.show2()
