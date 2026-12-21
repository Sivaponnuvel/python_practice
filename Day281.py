# Question 1 – Find the Largest Digit Using While Loop
# Interview Topics: While Loop, Modulus %, Floor Division //, Conditional Statements, Variables.
# Task:
# Given an integer, find the largest digit using a while loop.
# Requirements:
# 1. Get an integer from the user using input().
# 2. Extract each digit using % 10.
# 3. Remove the last digit using // 10.
# 4. Find the largest digit.
# 5. Print the largest digit.
# 6. Do not convert the number into a string.
# 7. Do not use built-in functions like max().
# Example Output:
# Enter a number: 58329
# Largest Digit: 9

number = int(input("Enter a number: "))

largest = 0

while number > 0:
    digit = number % 10
    if digit > largest:
        largest = digit
    number //= 10

print(f"Largest Digit: {largest}")


