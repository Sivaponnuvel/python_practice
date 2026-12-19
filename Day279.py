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


