#1. Create a constructor that accepts account holder name and account balance.
#2. Make the account balance a private variable.
#3. Create a Getter method to return the account balance.
#4. Create a Setter method to update the balance.
#5. The Setter should accept the new balance only if it is greater than or equal to zero. Otherwise, display "Invalid Balance".
#6. Take all details from the user and display the original and updated account details.
class Bank:
    def __init__(self, name, balance):
        self.name=name
        self.__balance=balance
    def get_acc_balance(self):
        return self.__balance
    def set_acc_balance(self,balance):
        if balance<0:
            print("Invalid Balance")
        else:
            self.__balance=balance
    def display(self):
        print("Name: ",self.name)
        print("Balance: ",self.__balance)

name=input("Enter your name: ")
balance=int(input("Enter your balance: "))
bank=Bank(name,balance)
print("\nOriginal Details:")
bank.display()
new_balance = int(input("Enter new balance: "))
bank.set_acc_balance(new_balance)
print("\nUpdated Details:")
bank.display()