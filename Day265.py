# Question 1 – Right-Angled Triangle Star Pattern
# Interview Topics: Nested Loops, For Loop, Range, Pattern Printing, String Repetition.
# Task:
# Print the following right-angled triangle pattern using stars.
# Expected Output:
# *
# **
# ***
# ****
# *****
# Requirements:
# 1. Get the number of rows from the user using input().
# 2. Use nested for loops.
# 3. Use * to print the pattern.
# 4. Print one row at a time.
# 5. Don't use string multiplication ("*" repeated using *).
# Example:
# Enter number of rows: 5
# *
# **
# ***
# ****
# *****

number = int(input("Enter number of rows: "))

for i in range(1, number+1):
    for j in range(i):
        print("*", end="")
    print()


# Question 2 – Pyramid Star Pattern
# Interview Topics: Nested Loops, For Loop, Range, Spaces, Pattern Logic.
# Task:
# Print a centered pyramid star pattern.
# Expected Output:
#     *
#    ***
#   *****
#  *******
# *********
# Requirements:
# 1. Get the number of rows from the user using input().
# 2. Use nested for loops.
# 3. Print the required spaces before the stars.
# 4. Print the correct number of stars in each row.
# 5. Don't use string multiplication ("*" or " " repeated using *).
# 6. Don't use any pattern-printing shortcuts.
# Example:
# Enter number of rows: 5
#     *
#    ***
#   *****
#  *******
# *********

num = int(input("Enter number of rows: "))

for i in range(1, num + 1):

    for j in range(num - i):
        print(" ", end="")

    for k in range(2 * i - 1):
        print("*", end="")

    print()