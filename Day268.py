# Question 1 – Factorial of a Number
# Interview Topics: While Loop, For Loop, Conditional Statements, Arithmetic Operators.
# Task:
# Get a number from the user and calculate its factorial.
# Requirements:
# 1. Get the number using input().
# 2. Calculate factorial using a loop.
# 3. Handle the case where the input is 0.
# 4. Do not use math.factorial().
# Example:
# Enter a number: 5
# Factorial of 5: 120
# Another example:
# Enter a number: 0
# Factorial of 0: 1

number = int(input("Enter a number: "))

fact = 1

for i in range(1, number + 1):
    fact *= i

print(f"Factorial of {number}: {fact}")


