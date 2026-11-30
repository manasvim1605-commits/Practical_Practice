import datetime

class Patient:
    def __init__(self, pid, name, age, fee):
        self.pid = pid
        self.name = name
        self.age = age
        self.__fee = fee

    def get_fee(self):
        return self.__fee

    def set_fee(self, fee):
        if fee >= 0:
            self.__fee = fee
        else:
            raise ValueError("Fee cannot be negative")

    def display(self):
        print("Patient ID:", self.pid)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Consultation Fee:", self.__fee)


class Hospital:
    def __init__(self):
        self.patients = []

    def add_patient(self, patient):
        self.patients.append(patient)

    def display_patients(self):
        for p in self.patients:
            p.display()
            print("----------------")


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

    print("Today's Date:", today)
    print("Follow-up Date:", followup)

except ValueError as e:
    print("Error:", e)

finally:
    print("Hospital record process completed.")