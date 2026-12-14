# Question 1 – Find the Sum of Even and Odd Numbers Using For Loop
# Interview Topics: For Loop, Conditional Statements, Modulo Operator, Variables, Arithmetic Operators.
# Task:
# Write a Python program to find the sum of even numbers and odd numbers separately within a given range.
# Requirements:
# 1. Get a starting number and ending number using input().
# 2. Use a for loop to iterate through the range.
# 3. Check whether each number is even or odd.
# 4. Calculate the sum of even numbers separately.
# 5. Calculate the sum of odd numbers separately.
# 6. Print both sums.
# Example Output:
# Enter starting number: 1
# Enter ending number: 10
# Sum of Even Numbers: 30
# Sum of Odd Numbers: 25

start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

sum_even = 0
sum_odd = 0

for i in range(start, end + 1):
    if i % 2 == 0:
        sum_even += i
    else:
        sum_odd += i

print(f"Sum of Even Numbers: {sum_even}")
print(f"Sum of Odd Numbers: {sum_odd}")


# Question 2 – Reverse a Number and Find the Sum of Its Digits Using While Loop
# Interview Topics: While Loop, Modulo Operator, Floor Division, Variables, Conditional Statements.
# Task:
# Write a Python program to reverse a given number and calculate the sum of its digits using a while loop.
# Requirements:
# 1. Get a number from the user using input().
# 2. Use a while loop to extract each digit.
# 3. Reverse the number.
# 4. Calculate the sum of all digits.
# 5. Print the reversed number and digit sum.
# Example Output:
# Enter a number: 1234
# Reversed Number: 4321
# Sum of Digits: 10

number = int(input("Enter a number: "))

rev = 0
sum_digits = 0

while number > 0:
    digit = number % 10
    rev = rev * 10 + digit
    sum_digits += digit
    number //= 10

print(f"Reversed Number: {rev}")
print(f"Sum of Digits: {sum_digits}")