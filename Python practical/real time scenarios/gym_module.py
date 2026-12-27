class Person:
    def __init__(self, name, age):
        self.name=name
        self.age=age

class Membership(Person):
    def __init__(self, name, age, mid, fees):
        super().__init__(name,age)
        self.mid= mid
        self.__fees=fees
    def get_fees(self):
        return self.__fees
    def set_fees(self,fees):
        if 0 <= fees:
            self.__fees =fees
        else:
            raise ValueError("Fees must have some value...No on will coach u for free!!")
    def display(self):
        print("Name: ",self.name)
        print("Age: ",self.age)
        print("Fees: ",self.__fees)
        print("Membership ID: ",self.mid)