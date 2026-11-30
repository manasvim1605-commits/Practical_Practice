import Operations as m
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
while True:
    print("Menu")
    print("1.Add")
    print("2.Subtract")
    print("3.Multiply")
    print("4.Divide")
    print("5.Exit")
    ch=int(input("Enter ur choice: "))
    if ch==1:
        print("Addition:", m.add(x, y))
    elif ch==2:
        print("Subtraction:", m.sub(x, y))
    elif ch==3:
        print("Multiplication:", m.mul(x, y))
    elif ch==4:
        print("Division:", m.div(x, y))
    elif ch==5:
        print("Exiting.......")
        break
    else:
        print("Invalid choice")
# method 1:-
#import mymodule
#mymodule.add(10, 5)

#method 2:-
#from mymodule import add
#add(10, 5)

#method 3:-
#import mymodule as m
#m.add(10, 5)