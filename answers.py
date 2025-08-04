"""
Python Fundamentals - All Answers in One File
Covers solutions for:
Day 1 - Day 5 exercises
"""

# ----------------------
# DAY 1: Programming Fundamentals
# ----------------------

# 1. Print your name
import random
print("My name is Sammy")

# 2. 15 multiplied by 8
print(15 * 8)

# 3. Multi-line comment
"""
I want to learn Python because it is beginner-friendly,
used in many industries, and great for automation.
"""

# ----------------------
# DAY 2: Python Setup & First Program
# ----------------------

# 1. Print a message
print("Learning Python is fun!")

# 2. Variable for favorite color
favorite_color = "Blue"
print(favorite_color)

# 3. Indentation error example
# if True:
# print("This will cause an error")  # ❌ no indentation

# ----------------------
# DAY 3: Variables & Data Types
# ----------------------

# 1. Age variable
my_age = 28
print(my_age)

# 2. String concatenation
first_name = "John"
last_name = "Doe"
print(first_name + " " + last_name)

# 3. Convert to float and add
value_str = "45"
value_float = float(value_str)
print(value_float + 5.5)

# ----------------------
# DAY 4: User Input & Interactive Programs
# ----------------------

# 1. Age calculator
birth_year = int(input("Enter your birth year: "))
age = 2025 - birth_year
print(f"You are {age} years old.")

# 2. Multiplication
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print(f"Product: {a * b}")

# 3. Calculator with exponentiation
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /, **): ")

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    result = num1 / num2
elif operation == "**":
    result = num1 ** num2
else:
    result = "Invalid operation"

print(f"Result: {result}")

# ----------------------
# DAY 5: Practice & Projects
# ----------------------

# 1. Modified Guessing Game with 3 tries
secret_number = random.randint(1, 10)
attempts = 3

while attempts > 0:
    guess = int(
        input(f"Guess a number between 1 and 10 ({attempts} tries left): "))
    if guess == secret_number:
        print("Correct! You guessed it.")
        break
    elif guess < secret_number:
        print("Too low!")
    else:
        print("Too high!")
    attempts -= 1

if attempts == 0:
    print(f"Sorry, the number was {secret_number}.")

# 2. Shopping Cart with 5 items
total = 0
for i in range(1, 6):
    price = float(input(f"Enter price of item {i}: "))
    total += price
print(f"Total cost: {total}")

# 3. Shopping Cart with discount if total > 100
if total > 100:
    discount = total * 0.1  # 10% discount
    total -= discount
    print(f"Discount applied: {discount}")
print(f"Final total: {total}")
