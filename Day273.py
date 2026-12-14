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


# Question 2 – Calculate Employee Salary Using Functions
# Interview Topics: Functions, Default Arguments, Keyword Arguments, Parameters, Return Statement, Arithmetic Operators.
# Task:
# Create a function named calculate_salary() to calculate an employee's final salary based on basic salary, bonus and deduction.
# Formula:
# Final Salary = Basic Salary + Bonus - Deduction
# Requirements:
# 1. Get employee name and basic salary using input().
# 2. Create a function named calculate_salary().
# 3. Set bonus = 2000 as a default argument.
# 4. Set deduction = 500 as a default argument.
# 5. Calculate and return the final salary.
# 6. Call the function using keyword arguments.
# 7. Print employee name and final salary.
# Example:
# Enter employee name: Arun
# Enter basic salary: 25000
# Employee Name: Arun
# Basic Salary: 25000
# Bonus: 2000
# Deduction: 500
# Final Salary: 26500

def calculate_salary(salary, bonus = 2000, deduction = 500):
    final_salary = salary + bonus - deduction
    return final_salary

name = input("Enter employee name: ")
salary = int(input("Enter basic salary: "))

print(f"Employee Name: {name}")
print(f"Basic Salary: {salary}")
print(f"Bonus: 2000")
print(f"Deduction: 500")
print(f"Final Salary: {calculate_salary(salary)}")