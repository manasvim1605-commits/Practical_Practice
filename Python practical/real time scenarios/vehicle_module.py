class Vehicle:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
    
class Rental(Vehicle):
    def __init__(self, brand, model, rent_id, rent):
        super().__init__(brand, model)
        self.__rent=rent
        self.rent_id= rent_id
    def get_rent(self):
        return self.__rent
    def set_rent(self,rent):
            if 0 <= rent:
                self.__rent =rent
            else:
                raise ValueError("Rent must be greater than 0")
    def display(self):
            print("Rent id:", self.rent_id)
            print("Brand Name:", self.brand)
            print("Model:", self.model)
            print("Rent:", self.__rent)
            