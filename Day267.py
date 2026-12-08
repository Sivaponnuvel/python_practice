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


# Question 2 – Move All Zeros to the End
# Interview Topics: Lists, Loops, Conditional Statements, List Manipulation.
# Task:
# Given a list of integers, move all zeros to the end while maintaining the original order of non-zero elements.
# Requirements:
# 1. Get list elements using input().
# 2. Move all zeros to the end.
# 3. Maintain the original order of non-zero elements.
# 4. Do not use sort() or sorted().
# Example:
# Enter numbers: 0 1 0 3 12
# Output: [1, 3, 12, 0, 0]

nums = list(map(int, input("Enter numbers: ").split()))

zeros = []
result = []

for i in nums:
    if i == 0:
        zeros.append(i)
    else:
        result.append(i)

result.extend(zeros)

print(result)