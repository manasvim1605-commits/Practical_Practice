import threading
from vehicle_module import Rental
import datetime

class RentalAgency:
    def __init__(self):
            self.rents = []
    def add_rental(self, rental):
            self.rents.append(rental)

    #delegation and multithreading
    def display_rental(self):
            threads = []
            for r in self.rents:
                t = threading.Thread(target=r.display)
                threads.append(t)
                t.start()
            
            for t in threads:
                t.join()

RA = RentalAgency()

try:
    n = int(input("Enter number of cars: "))

    for i in range(n):
        rid = int(input("Enter patient Rental ID: "))
        name = input("Enter brand name: ")
        rent = int(input("Enter rent: "))
        model =input("Enter model: ")

        if rid <= 0:
            raise ValueError("Invalid Rental ID")

        if model.strip()==" ":
            raise ValueError("Invalid Model name")

        if rent < 0:
            raise ValueError("Invalid Rent")

        r= Rental(name, model, rid, rent)
        RA.add_rental(r)

    print("\nRental Records")
    RA.display_rental()

    today = datetime.date.today()
    followup = today + datetime.timedelta(days=7)

    print("\nToday's Date:", today)
    print("Follow-up Date:", followup)

except ValueError as e:
    print("Error:", e)

finally:
    print("Vehicle rental process completed.")

            