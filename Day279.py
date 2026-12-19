# Question 1 – Simple Function Decorator
# Interview Topics: Decorators, Functions, Nested Functions, *args, **kwargs, return.
# Task:
# Create a decorator that prints a message before and after executing a function.
# Requirements:
# 1. Create a decorator named my_decorator().
# 2. Create a nested function inside the decorator.
# 3. Execute the original function inside the nested function.
# 4. Print "Function execution started" before execution.
# 5. Print "Function execution completed" after execution.
# 6. Apply the decorator to a function named greet().
# 7. The greet() function should print "Hello, Welcome to Python!".
# Expected Output:
# Function execution started
# Hello, Welcome to Python!
# Function execution completed

def my_decorator(func):
    def wrapper():
        print("Function execution started")
        func()
        print("Function execution completed")
    return wrapper

@my_decorator
def greet():
    print("Hello, Welcome to Python!")

greet()


# Question 2 – Execution Time Message Decorator
# Interview Topics: Decorators, Nested Functions, Function Arguments, *args, **kwargs, return.
# Task:
# Create a decorator that displays a message before executing a function and then returns the function's result.
# Requirements:
# 1. Create a decorator named check_function().
# 2. Create a nested function inside the decorator.
# 3. Use *args and **kwargs to support function arguments.
# 4. Print "Executing function..." before calling the original function.
# 5. Return the original function's result.
# 6. Apply the decorator to a function named add().
# 7. The add() function should accept two numbers and return their sum.
# 8. Get both numbers from the user using input().
# Expected Output:
# Enter first number: 10
# Enter second number: 20
# Executing function...
# Addition Result: 30

def check_function(func):
    def wrapper(*args, **kwargs):
        print("Executing function...")
        return func(*args, **kwargs)
    return wrapper

@check_function
def add(a, b):
    return a + b

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print(f"Addition Result: {add(num1, num2)}")