"""
Day 5: Practice Challenges
"""

# Age Calculator
import random
birth_year = int(input("Enter your birth year: "))
age = 2025 - birth_year
print(f"You are {age} years old.")

# Shopping Cart System
item1_price = float(input("Enter price of item 1: "))
item2_price = float(input("Enter price of item 2: "))
total = item1_price + item2_price
print(f"Total cost: {total}")

# Guessing Game
secret_number = random.randint(1, 10)
guess = int(input("Guess a number between 1 and 10: "))

if guess == secret_number:
    print("Correct! You guessed it.")
elif guess < secret_number:
    print("Too low!")
else:
    print("Too high!")

# ----------------------
# Exercises:
# 1. Modify the guessing game to allow 3 tries.
# 2. Update the shopping cart to handle 5 items.
# 3. Add discount logic to the shopping cart if total > 100.
