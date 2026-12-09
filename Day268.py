# Question 1 – Factorial of a Number
# Interview Topics: While Loop, For Loop, Conditional Statements, Arithmetic Operators.
# Task:
# Get a number from the user and calculate its factorial.
# Requirements:
# 1. Get the number using input().
# 2. Calculate factorial using a loop.
# 3. Handle the case where the input is 0.
# 4. Do not use math.factorial().
# Example:
# Enter a number: 5
# Factorial of 5: 120
# Another example:
# Enter a number: 0
# Factorial of 0: 1

number = int(input("Enter a number: "))

fact = 1

for i in range(1, number + 1):
    fact *= i

print(f"Factorial of {number}: {fact}")


# Question 2 – Factorial of Each Digit
# Interview Topics: While Loop, Nested Loops, Modulus Operator (%), Floor Division (//), Arithmetic Operators.
# Task:
# Get a number from the user and calculate the factorial of each individual digit.
# Requirements:
# 1. Get the number using input().
# 2. Extract each digit using % and //.
# 3. Calculate the factorial of each digit using a loop.
# 4. Print each digit and its factorial.
# 5. Do not use math.factorial().
# Example:
# Enter a number: 234
# Factorial of 2: 2
# Factorial of 3: 6
# Factorial of 4: 24

num = int(input("Enter a number: "))

while num > 0:
    digit = num % 10

    fact1 = 1
    
    for i in range(1, digit + 1):
        fact1 *= i

    print(f"Factorial of {digit}: {fact1}")

    num //= 10