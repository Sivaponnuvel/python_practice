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


