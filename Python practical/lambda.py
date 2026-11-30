from functools import reduce

# Lambda: Square of a number
square = lambda x: x * x

num = int(input("Enter a number: "))
print("Square:", square(num))


# Taking list input
n = int(input("\nEnter number of elements: "))
numbers = []

for i in range(n):
    x = int(input("Enter number: "))
    numbers.append(x)


# map(): Cube of every number
cube = list(map(lambda x: x * x * x, numbers))
print("\nCubes:", cube)


# filter(): Extract even numbers
even = list(filter(lambda x: x % 2 == 0, numbers))
print("Even numbers:", even)


# reduce(): Product of all numbers
product = reduce(lambda a, b: a * b, numbers)
print("Product:", product)


# sorted(): Sort numbers in ascending order
ascending = sorted(numbers, key=lambda x: x)
print("Ascending order:", ascending)