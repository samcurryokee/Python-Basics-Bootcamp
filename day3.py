"""
Day 3: Variables & Data Types
- Assigning values
- Naming rules
- Numbers, strings, booleans
- String operations & type conversion
"""

# Variables
age = 25
name = "Sammy"
is_student = True

# String concatenation
full_sentence = "My name is " + name
print(full_sentence)

# f-string formatting
print(f"My name is {name} and I am {age} years old.")

# String slicing
word = "Python"
print(word[0:3])  # Outputs 'Pyt'

# Type conversion
num_str = "123"
num = int(num_str)
print(num + 10)

# ----------------------
# Exercises:
# 1. Create a variable for your age and print it.
# 2. Create two strings and join them together with a space.
# 3. Convert the string "45" to a float and add 5.5.
