# Question 1 – Handle Division by Zero and Invalid Input
# Interview Topics: try, except, else, finally, ValueError, ZeroDivisionError.
# Write a Python program that accepts two numbers and performs division while handling possible exceptions.
# Requirements:
# 1. Get two numbers from the user using input().
# 2. Convert the inputs into integers.
# 3. Use a try block for the division operation.
# 4. Handle ValueError if the user enters invalid input.
# 5. Handle ZeroDivisionError if the second number is zero.
# 6. Use else to display the result when no exception occurs.
# 7. Use finally to display a completion message.
# Expected Output 1:
# Enter first number: 20
# Enter second number: 5
# Division Result: 4.0
# Program Execution Completed
# Expected Output 2:
# Enter first number: 20
# Enter second number: 0
# Error: Cannot divide by zero
# Program Execution Completed
# Expected Output 3:
# Enter first number: abc
# Enter second number: 5
# Error: Please enter valid numbers
# Program Execution Completed

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

except ZeroDivisionError:
    print("Error: Cannot divide by zero")
except ValueError:
    print("Error: Please enter valid numbers")

else:
    print(f"Division Result: {result}")

finally:
    print("Program Execution Completed")


