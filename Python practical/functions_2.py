def employee(name, id, *args, **kwargs):
    print("Name: ",name)
    print("Id: ",id)
    total_sal=sum(args)
    print("Total salary is: ",total_sal)
    if total_sal>50000:
        print("High Salary")
    else:
        print("Normal Salary")
        for key, value in kwargs.items():
            print(key, ":", value)

name = input("Enter name: ")
id= int(input("Enter Employee ID: "))

n = int(input("Enter number of salary components: "))
sal = []

for i in range(n):
    amount = int(input("Enter salary/allowance: "))
    sal.append(amount)

dept= input("Enter Department: ")
post= input("Enter Designation: ")
employee(name,id,*sal, dept=dept, post=post)

