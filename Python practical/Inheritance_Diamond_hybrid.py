class A:
    def show(self, a, b):
        print("Addition:", a + b)

class B(A):
    def display(self):
        print("Class B")

class C(A):
    def display2(self):
        print("Class C")

class D(B, C):
    def result(self, a, b):
        self.show(a, b)
        self.display()
        self.display2()


obj = D()
obj.result(10, 20)