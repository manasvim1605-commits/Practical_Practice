try:
    age = int(input("Enter your age: "))

    if age < 0:
        raise ValueError("Age cannot be negative!")

    result = 100 / age

except ValueError as e:
    print("Value Error:", e)

except ZeroDivisionError:
    print("Age cannot be zero!")

else:
    print("Age:", age)
    print("Result:", result)

finally:
    print("Program completed.")