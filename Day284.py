# Question 1 – Prime Number
# Interview Topics: Prime Numbers, for loop, if-else, Modulus Operator (%), break, Functions.
# Task:
# Create a function named is_prime() to check whether a given number is a prime number.
# Requirements:
# 1. Define a function named is_prime(number).
# 2. If the number is less than or equal to 1, return False.
# 3. Check whether the number is divisible by any number from 2 to number - 1.
# 4. If divisible, return False.
# 5. Otherwise, return True.
# 6. Get the number using runtime input().
# 7. Display whether the number is prime or not.
# Expected Output 1:
# Enter a number: 7
# 7 is a Prime Number
# Expected Output 2:
# Enter a number: 10
# 10 is Not a Prime Number

def is_prime(number):
    if number <= 1:
        return False
    for i in range(2, number):
        if number % i == 0:
            return False
    return True

number = int(input("Enter a number: "))

if is_prime(number):
    print(f"{number} is a Prime Number")
else:
    print(f"{number} is Not a Prime Number")


