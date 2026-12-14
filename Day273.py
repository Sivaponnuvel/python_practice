# Question 1 – Find Prime Numbers Using a Function
# Interview Topics: Functions, Parameters, Return Statement, For Loop, Conditional Statements.
# Task:
# Create a function named is_prime() that accepts a number and checks whether it is a prime number.
# Requirements:
# 1. Get a number from the user using input().
# 2. Create a function named is_prime(number).
# 3. Check whether the number is prime inside the function.
# 4. Return True if it is prime; otherwise, return False.
# 5. Call the function and print the appropriate result.
# Example 1:
# Enter a number: 7
# 7 is a Prime Number
# Example 2:
# Enter a number: 10
# 10 is Not a Prime Number

def is_prime(number):
    if number <= 1:
        return False
    else:
        for i in range(2, number):
            if number % i == 0:
                return False
        return True

number = int(input("Enter a number: "))

if is_prime(number):
    print(f"{number} is Prime Number")
else:
    print(f"{number} is Not a Prime Number")


