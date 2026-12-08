# Question 1 – Find the Missing Number
# Interview Topics: List, Loops, Conditional Statements, Arithmetic Operators.
# Task:
# You are given a list containing numbers from 1 to n, but one number is missing. Find and print the missing number.
# Requirements:
# 1. Get the list of numbers using input().
# 2. Get the value of n using input().
# 3. Find the missing number.
# 4. Do not use built-in set operations.
# Example:
# Enter n: 5
# Enter numbers: 1 2 4 5
# Missing Number: 3

n = int(input("Enter n: "))
numbers = list(map(int, input("Enter numbers: ").split()))

for i in range(1, n + 1):
    if i not in numbers:
        print(f"Missing Number: {i}")
        break


