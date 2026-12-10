# Question 1 – Common Numbers in Two Lists
# Interview Topics: Lists, For Loop, Conditional Statements, Membership Operator (in), List Manipulation.
# Task:
# You are given two lists of integers. Find and print the numbers that are common in both lists.
# Requirements:
# 1. Get both lists using input().
# 2. Compare the elements of both lists.
# 3. Print the common numbers.
# 4. Do not use built-in set operations.
# 5. Avoid printing duplicate common numbers.
# Example:
# Enter first list: 1 2 3 4 5
# Enter second list: 3 4 5 6 7
# Common numbers: [3, 4, 5]

list1 = list(map(int, input("Enter first list: ").split()))
list2 = list(map(int, input("Enter second list: ").split()))

common = []

for i in list1:
    if i not in common and i in list2:
        common.append(i)

print(f"Common numbers: {common}")


