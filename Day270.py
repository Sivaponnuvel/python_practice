# Question 1 – Safe Calculator Using Exception Handling
# Interview Topics: Exception Handling, try, except, else, finally, Type Conversion.
# Task:
# Create a simple division program that accepts two numbers from the user and handles possible errors.
# Requirements:
# 1. Get two numbers using input().
# 2. Convert both values into integers.
# 3. Perform division inside the try block.
# 4. Handle ZeroDivisionError.
# 5. Handle ValueError if the user enters invalid input.
# 6. Use else to print the result when no exception occurs.
# 7. Use finally to print "Calculator execution completed".
# Example 1 – Valid Input:
# Enter first number: 20
# Enter second number: 5
# Division Result: 4.0
# Calculator execution completed
# Example 2 – Division by Zero:
# Enter first number: 20
# Enter second number: 0
# Error: Cannot divide by zero
# Calculator execution completed

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

except ZeroDivisionError:
    print("Error: Cannot divide by zero")
except ValueError:
    print("Error: Please enter a valid number")

else:
    print(f"Division Result: {result}")

finally:
    print("Calculator execution completed")


