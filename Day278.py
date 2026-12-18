# Question 1 – Factorial Using Recursion
# Interview Topics: Recursion, Functions, Conditional Statements, Base Case, Recursive Case.
# Task:
# Given a positive integer, calculate its factorial using recursion.
# Requirements:
# 1. Get a number from the user using input().
# 2. Create a function named factorial().
# 3. Use recursion to calculate the factorial.
# 4. Use a base condition to stop recursion.
# 5. Return and print the factorial result.
# 6. Do not use loops.
# Example Output:
# Enter a number: 5
# Factorial of 5: 120

def factorial(number):
    if number == 0:
        return 1

    return number * factorial(number - 1)

number = int(input("Enter a number: "))
print(f"Factorial of {number}: {factorial(number)}")


