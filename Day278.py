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


# Question 2 – Sum of Digits Using Recursion
# Interview Topics: Recursion, Functions, % Operator, // Operator, Base Case, Recursive Case.
# Task:
# Given an integer, find the sum of all its digits using recursion.
# Requirements:
# 1. Get an integer from the user using input().
# 2. Create a function named sum_of_digits().
# 3. Extract the last digit using % 10.
# 4. Remove the last digit using // 10.
# 5. Use recursion to calculate the digit sum.
# 6. Return and print the final result.
# 7. Do not use loops.
# Example Output:
# Enter a number: 1234
# Sum of Digits: 10

def sum_of_digits(num):
    if num == 0:
        return 0

    return num % 10 + sum_of_digits(num // 10)

num = int(input("Enter a number: "))
print(f"Sum of Digits: {sum_of_digits(num)}")