
import threading
import datetime
from gym_module import Membership


class Gym:
    def __init__(self):
        self.members = []

    def add_member(self, people):
        self.members.append(people)

    # Delegation and Multithreading
    def display_members(self):
        threads = []

        for m in self.members:
            t = threading.Thread(target=m.display)
            threads.append(t)
            t.start()

        for t in threads:
            t.join()


gym = Gym()

try:
    n = int(input("Enter number of members: "))

    for i in range(n):
        print("\nEnter details of member", i + 1)

        name = input("Enter name: ")
        age = int(input("Enter age: "))
        mid = int(input("Enter Membership ID: "))
        fees = float(input("Enter membership fees: "))

        if name.strip() == "":
            raise ValueError("Name cannot be empty")

        if age <= 0:
            raise ValueError("Invalid age")

        if mid <= 0:
            raise ValueError("Invalid Membership ID")

        if fees < 0:
            raise ValueError("Fees cannot be negative")

        m = Membership(name, age, mid, fees)
        gym.add_member(m)

    print("\nGym Membership Records")
    gym.display_members()

    # Updating fees using setter and getter
    if len(gym.members) > 0:
        new_fees = float(input("\nEnter new fees for first member: "))

        gym.members[0].set_fees(new_fees)

        print("Updated Fees:", gym.members[0].get_fees())

    # Date calculation
    today = datetime.date.today()
    expiry_date = today + datetime.timedelta(days=30)

    print("\nToday's Date:", today)
    print("Membership Expiry Date:", expiry_date)

except ValueError as e:
    print("Error:", e)

finally:
    print("Gym membership process completed.")
