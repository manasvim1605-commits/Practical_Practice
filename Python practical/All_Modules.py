
import datetime
import math
import random
import os
import sys
import calendar
import statistics

# 1. DATETIME MODULE
print("\n--- DATETIME MODULE ---")

print("Current Date and Time:", datetime.datetime.now())
print("Today's Date:", datetime.date.today())

t = datetime.time(10, 30, 45)
print("Time:", t)

d = datetime.datetime(2026, 12, 1, 10, 30)
print("Created DateTime:", d)

today = datetime.date.today()
print("After 5 Days:", today + datetime.timedelta(days=5))

now = datetime.datetime.now()
print("Formatted Date:", now.strftime("%d-%m-%Y"))
print("Formatted Time:", now.strftime("%H:%M:%S"))

date_string = "01-12-2026"
converted_date = datetime.datetime.strptime(date_string, "%d-%m-%Y")
print("Converted Date:", converted_date)


# 2. MATH MODULE
print("\n--- MATH MODULE ---")

print("Square Root:", math.sqrt(25))
print("Factorial:", math.factorial(5))
print("Ceiling:", math.ceil(4.2))
print("Floor:", math.floor(4.8))
print("Power:", math.pow(2, 3))
print("Value of Pi:", math.pi)


# 3. RANDOM MODULE
print("\n--- RANDOM MODULE ---")

print("Random Integer:", random.randint(1, 10))
print("Random Number:", random.random())
print("Random Choice:", random.choice([10, 20, 30]))
print("Random Range:", random.randrange(1, 10))


# 4. OS MODULE
print("\n--- OS MODULE ---")

print("Current Directory:", os.getcwd())
print("Files in Directory:", os.listdir())
print("Operating System:", os.name)


# 5. SYS MODULE
print("\n--- SYS MODULE ---")

print("Python Version:", sys.version)
print("Platform:", sys.platform)
print("Python Path:", sys.path)


# 6. CALENDAR MODULE
print("\n--- CALENDAR MODULE ---")

print(calendar.month(2026, 12))
print("Leap Year:", calendar.isleap(2024))
print("Weekday:", calendar.weekday(2026, 12, 1))


# 7. STATISTICS MODULE
print("\n--- STATISTICS MODULE ---")

marks = [70, 80, 90, 85, 75]

print("Mean:", statistics.mean(marks))
print("Median:", statistics.median(marks))
print("Mode:", statistics.mode([70, 80, 80, 90, 75]))
