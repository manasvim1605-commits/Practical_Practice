import mymodule

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print("Addition:", mymodule.add(x, y))
print("Subtraction:", mymodule.sub(x, y))

# method 1:-
#import mymodule
#mymodule.add(10, 5)

#method 2:-
#from mymodule import add
#add(10, 5)

#method 3:-
#import mymodule as m
#m.add(10, 5)