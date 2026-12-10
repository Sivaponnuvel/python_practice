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


# Question 2 – String and Integer Concatenation
# Interview Topics: Strings, Integers, Type Conversion, str(), int(), Arithmetic Operators, String Concatenation.
# Task:
# Get a string and an integer from the user. Concatenate them and print the final result.
# Requirements:
# 1. Get a string using input().
# 2. Get an integer using input() and convert it into an integer.
# 3. Convert the integer into a string using str().
# 4. Concatenate both values.
# 5. Print the final concatenated string.
# 6. Also print the sum of the integer with another integer entered by the user.
# Example:
# Enter a name: Python
# Enter a number: 10
# Concatenated Result: Python10
# Enter another number: 20
# Integer Sum: 30

string = input("Enter a name: ")
integer = int(input("Enter a number: "))
integer = str(integer)

print(f"Concatenated Result: {string + integer}")

integer1 = int(input("Enter another number: "))
integer = int(integer)

print(f"Integer Sum: {integer + integer1}")