# Question 1 – Find Index and Value Using enumerate()
# Interview Topics: Lists, enumerate(), For Loop, Conditional Statements, Indexing.
# Task:
# Given a list of integers, find and print all numbers that are greater than 10 along with their indexes using enumerate().
# Requirements:
# 1. Get multiple integers from the user using input().
# 2. Store them in a list.
# 3. Use enumerate() to access both index and value.
# 4. Print only numbers greater than 10.
# 5. Do not use range() or manual index tracking.
# Example Output:
# Enter numbers: 5 15 20 8 30 10
# Index: 1, Value: 15
# Index: 2, Value: 20
# Index: 4, Value: 30

numbers = list(map(int, input("Enter numbers: ").split()))

for index, value in enumerate(numbers):
    if value > 10:
        print(f"Index: {index}, Value: {value}")


