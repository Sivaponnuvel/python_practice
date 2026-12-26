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


# Question 2 – Create Your Own Module
# Interview Topics: User-defined Modules, import, Functions, Module Reusability.
# Task:
# Create your own Python module named calculator.py and use its functions in another Python file named main.py.
# Requirements:
# File 1: calculator.py
# 1. Create a function named add(a, b) that returns addition.
# 2. Create a function named subtract(a, b) that returns subtraction.
# 3. Create a function named multiply(a, b) that returns multiplication.
# 4. Create a function named divide(a, b) that returns division.
# 5. Handle division by zero.
# File 2: main.py
# 1. Import the calculator module.
# 2. Get two numbers from the user using input().
# 3. Call all four functions using the module name.
# 4. Display all four results.
# Expected Output:
# Enter first number: 20
# Enter second number: 10
# Addition: 30
# Subtraction: 10
# Multiplication: 200
# Division: 2.0
# Important: Create both files in the same folder so Python can import your module.

import calculator

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print(f"Addition: {calculator.add(num1, num2)}")
print(f"Subtraction: {calculator.subtract(num1, num2)}")
print(f"Multiplication: {calculator.multiply(num1, num2)}")
print(f"Division: {calculator.divide(num1, num2)}")