# Question 1 – Built-in Modules
# Interview Topics: Modules, import, math, random, as (Alias).
# Task:
# Create a Python program using the built-in math and random modules.
# Requirements:
# 1. Import the math module.
# 2. Import the random module using an alias named rd.
# 3. Get a number from the user using input().
# 4. Display the following:
#    - Square root using math.sqrt().
#    - Factorial using math.factorial().
#    - Power of the number using math.pow(number, 2).
# 5. Generate and display a random number between 1 and 100 using rd.randint().
# Expected Output:
# Enter a number: 5
# Square Root: 2.23606797749979
# Factorial: 120
# Power: 25.0
# Random Number: 47
# Note: Random Number will change every execution.

import math
import random as rd

number = int(input("Enter a number: "))

print(f"Square Root: {math.sqrt(number)}")
print(f"Factorial: {math.factorial(number)}")
print(f"Power: {math.pow(number, 2)}")

print(f"Random Number: {rd.randint(1, 100)}")


