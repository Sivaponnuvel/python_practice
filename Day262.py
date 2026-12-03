# Question 1 – Create a Class and Object
# Interview Topics: Class, Object, Constructor (__init__), self, Instance Variables, Instance Methods.
# Task:
# Create a class called Student to store and display student details.
# Requirements:
# 1. Create a class named Student.
# 2. Create a constructor using __init__().
# 3. Accept name, age, and course as constructor parameters.
# 4. Store these values using self.
# 5. Create a method named display_details().
# 6. Display the student's details using that method.
# 7. Create at least two student objects with different details.
# Expected Output:
# Student 1 Details:
# Name: Arun
# Age: 22
# Course: Python
# Student 2 Details:
# Name: Kumar
# Age: 23
# Course: Django

class Student:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Course: {self.course}")

obj1 = Student("Arun", 22, "Python")
obj2 = Student("Kumar", 23, "Django")

print("Student 1 Details:")
obj1.display_details()

print("Student 2 Details:")
obj2.display_details()


# Question 2 – Inheritance
# Interview Topics: Inheritance, Parent Class, Child Class, super(), Method Reusability, Method Overriding.
# Task:
# Create a parent class called Employee and a child class called Developer.
# Requirements:
# 1. Create a parent class named Employee.
# 2. Create a constructor accepting name and salary.
# 3. Store both values using self.
# 4. Create a method named display_employee().
# 5. Create a child class named Developer that inherits from Employee.
# 6. Add an additional constructor parameter called programming_language.
# 7. Use super() to call the parent constructor.
# 8. Create a method named display_developer() to display all three details.
# 9. Create a Developer object and display its details.
# Expected Output:
# Developer Details:
# Name: Arun
# Salary: 30000
# Programming Language: Python

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_employee(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")

class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language
    def display_developer(self):
        super().display_employee()
        print(f"Programming Language: {self.programming_language}")

emp = Developer("Arun", 30000, "Python")

emp.display_developer()