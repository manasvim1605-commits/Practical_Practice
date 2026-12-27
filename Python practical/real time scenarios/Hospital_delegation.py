
import datetime
import threading


# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


# Child class (Inheritance)
class Patient(Person):
    def __init__(self, pid, name, age, fee):
        super().__init__(name, age)
        self.pid = pid
        self.__fee = fee

    # Encapsulation
    def get_fee(self):
        return self.__fee

    def set_fee(self, fee):
        if fee >= 0:
            self.__fee = fee
        else:
            raise ValueError("Fee cannot be negative")

    def display(self):
        print("\nPatient ID:", self.pid)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Consultation Fee:", self.__fee)


# Hospital class
class Hospital:
    def __init__(self):
        self.patients = []

    def add_patient(self, patient):
        self.patients.append(patient)

    # Delegation and Multithreading
    def display_patients(self):
        threads = []

        for p in self.patients:
            t = threading.Thread(target=p.display)
            threads.append(t)
            t.start()

        for t in threads:
            t.join()


h = Hospital()

try:
    n = int(input("Enter number of patients: "))

    for i in range(n):
        pid = int(input("Enter patient ID: "))
        name = input("Enter patient name: ")
        age = int(input("Enter age: "))
        fee = float(input("Enter consultation fee: "))

        if age <= 0:
            raise ValueError("Invalid age")

        if fee < 0:
            raise ValueError("Invalid fee")

        p = Patient(pid, name, age, fee)
        h.add_patient(p)

    print("\nPatient Records")
    h.display_patients()

    today = datetime.date.today()
    followup = today + datetime.timedelta(days=7)

    print("\nToday's Date:", today)
    print("Follow-up Date:", followup)

except ValueError as e:
    print("Error:", e)

finally:
    print("Hospital record process completed.")
