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


