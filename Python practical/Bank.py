class Bank_Acc:
   def __init__(self, name, number, balance):
      self.name=name
      self.number=number
      self.balance=balance
   def deposits(self,amount):
      self.amount=amount
      self.balance = self.balance + amount
      print("Deposits: ",self.balance)

   def withdraw(self,amt):
      self.amt=amt
      print("Amount to be withdrawn: ",amt)
      if amt>self.balance:
         print("Insufficient balance")
      else:
         self.balance = self.balance - amt
         print("After withdrawal: ",self.balance)

   def display(self):
        print("Name: ",self.name)
        print("Acc Number: ",self.number)
        print("Balance: ",self.balance)

name=input("Name: ")
number=int(input("Account Number: "))
balance=int(input("Balance: "))
bank=Bank_Acc(name,number,balance)

amt=int(input("Enter the amount to deposit: "))
bank.deposits(amt)
amount=int(input("Enter the amount to be withdrawn: "))
bank.withdraw(amount)
bank.display()

    

      
               