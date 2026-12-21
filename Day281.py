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


# Question 2 – Count Even and Odd Digits Using While Loop
# Interview Topics: While Loop, Modulus %, Floor Division //, Conditional Statements, Counters.
# Task:
# Given an integer, count how many even digits and odd digits it contains.
# Requirements:
# 1. Get an integer from the user using input().
# 2. Extract each digit using % 10.
# 3. Remove the last digit using // 10.
# 4. If the digit is even, increase the even counter.
# 5. Otherwise, increase the odd counter.
# 6. Print both counts.
# 7. Do not convert the number into a string.
# 8. Do not use built-in counting functions.
# Example Output:
# Enter a number: 123456
# Even Digits Count: 3
# Odd Digits Count: 3

num = int(input("Enter a number: "))

even_count = 0
odd_count = 0

while num > 0:
    digit = num % 10
    if digit % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
    num //= 10

print(f"Even Digits Count: {even_count}")
print(f"Odd Digits Count: {odd_count}")