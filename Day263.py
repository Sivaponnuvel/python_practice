# Question 1 – Check Whether a Number Is Prime or Not
# Interview Topics: For Loop, Conditional Statements, Modulus (%), Range, Flag Variable, Prime Number Logic.
# Task:
# Given an integer, check whether it is a prime number or not.
# A prime number is a number greater than 1 that is divisible only by 1 and itself.
# Examples:
# - 2 → Prime
# - 7 → Prime
# - 9 → Not Prime
# - 13 → Prime
# - 1 → Not Prime
# Requirements:
# 1. Get an integer from the user using input().
# 2. Check whether the number is prime.
# 3. Use a for loop.
# 4. Use the modulus (%) operator to check divisibility.
# 5. Use conditional statements.
# 6. Don't use any built-in prime-checking functions.
# 7. Display whether the number is prime or not.
# Expected Outputs:
# Enter a number: 7
# 7 is a Prime Number
# Enter a number: 9
# 9 is Not a Prime Number
# Enter a number: 1
# 1 is Not a Prime Number

number = int(input("Enter a number: "))

is_prime = True

if number <= 1:
    is_prime = False
else:
    for i in range(2, number):
        if number % i == 0:
            is_prime = False
            break

if is_prime:
    print(f"{number} is a Prime Number")
else:
    print(f"{number} is Not a Prime Number")


