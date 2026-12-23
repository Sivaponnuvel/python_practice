# Question 1 – Abstraction Using ABC
# Interview Topics: Abstraction, ABC, abstractmethod, Inheritance, Method Overriding.
# Task:
# Create an abstract class named Vehicle and implement a child class named Car.
# Requirements:
# 1. Import ABC and abstractmethod from abc.
# 2. Create an abstract class Vehicle.
# 3. Define an abstract method start() inside Vehicle.
# 4. Create a child class Car that inherits from Vehicle.
# 5. Implement the start() method inside Car.
# 6. Get the car name using runtime input().
# 7. Create a Car object and call the start() method.
# Expected Output:
# Enter car name: BMW
# BMW is starting...

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):
    def __init__(self, name):
        self.name = name

    def start(self):
        print(f"{self.name} is starting...")

name = input("Enter car name: ")

obj = Car(name)
obj.start()


# Question 2 – Class Variable & Instance Variable
# Interview Topics: Class Variables, Instance Variables, self, cls, @classmethod.
# Task:
# Create a class named Employee to manage employee details and count the total number of employees.
# Requirements:
# 1. Create a class variable company_name = "ABC Technologies".
# 2. Create a class variable employee_count = 0.
# 3. Define __init__() to receive employee name and salary.
# 4. Store name and salary as instance variables.
# 5. Increment employee_count whenever a new employee object is created.
# 6. Create a class method named display_employee_count() using @classmethod.
# 7. Get details of two employees using runtime input().
# 8. Create two employee objects and display their details and total employee count.
# Expected Output:
# Enter Employee 1 Name: Arun
# Enter Employee 1 Salary: 25000
# Enter Employee 2 Name: Ravi
# Enter Employee 2 Salary: 30000
# Employee Details:
# Company: ABC Technologies
# Name: Arun
# Salary: 25000
# Company: ABC Technologies
# Name: Ravi
# Salary: 30000
# Total Employees: 2

class Employee:
    company_name = "ABC Technologies"
    employee_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1

    def display_details(self):
        print(f"Company: {self.company_name}")
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")

    @classmethod
    def display_employee_count(cls):
        print(f"Total Employees: {cls.employee_count}")


name1 = input("Enter Employee 1 Name: ")
salary1 = int(input("Enter Employee 1 Salary: "))

name2 = input("Enter Employee 2 Name: ")
salary2 = int(input("Enter Employee 2 Salary: "))

emp1 = Employee(name1, salary1)
emp2 = Employee(name2, salary2)

print("Employee Details:")
emp1.display_details()
emp2.display_details()

Employee.display_employee_count()