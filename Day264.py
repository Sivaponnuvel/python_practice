# Question 1 – Find the Maximum Sum of 3 Consecutive Elements
# Interview Topics: Lists, For Loop, Indexing, Consecutive Elements, Conditional Statements, Maximum Value Logic.
# Task:
# Given a list of integers, find the maximum sum of any 3 consecutive elements.
# Example:
# numbers = [2, 1, 5, 1, 3, 2]
# Possible consecutive groups:
# - 2 + 1 + 5 = 8
# - 1 + 5 + 1 = 7
# - 5 + 1 + 3 = 9
# - 1 + 3 + 2 = 6
# Maximum sum = 9
# Requirements:
# 1. Get a list of integers from the user using input().
# 2. Find the sum of every group of 3 consecutive elements.
# 3. Use a for loop.
# 4. Use list indexing.
# 5. Find and display the maximum sum.
# 6. Don't use built-in functions like max().
# 7. Don't use external libraries.
# Expected Output:
# Enter numbers separated by spaces: 2 1 5 1 3 2
# Maximum sum of 3 consecutive elements: 9

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

max_num = 0

for i in range(len(numbers) - 3 + 1):
    cosecutive_nums = numbers[i:i+3]
    current_num = sum(cosecutive_nums)

    if current_num > max_num:
        max_num = current_num

print(f"Maximum sum of 3 consecutive elements: {max_num}")


