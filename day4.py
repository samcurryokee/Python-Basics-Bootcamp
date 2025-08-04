"""
Day 4: User Input
- Using input()
- Converting to numbers
- Building an interactive mini calculator
"""

# Asking for user input
name = input("Enter your name: ")
print(f"Hello {name}, welcome to Python!")

# Mini calculator
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Enter operation (+, -, *, /): ")

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    result = num1 / num2
else:
    result = "Invalid operation"

print(f"Result: {result}")

# ----------------------
# Exercises:
# 1. Ask the user for their birth year and calculate their age.
# 2. Ask for two numbers and multiply them.
# 3. Modify the calculator to also handle exponentiation (**).
