# Question 1 – Student Details Using Class and Object
# Interview Topics: Class, Object, Constructor (__init__), self, Instance Methods, User Input.
# Task:
# Create a Student class that accepts student details from the user and displays them using an object.
# Requirements:
# 1. Create a class named Student.
# 2. Create a constructor with name, age, and department.
# 3. Get all three values using input().
# 4. Create an object and pass the input values to it.
# 5. Create a method named display_details().
# 6. Display all student details using that method.
# Example:
# Enter student name: Arun
# Enter student age: 22
# Enter department: Computer Science
# Student Details:
# Name: Arun
# Age: 22
# Department: Computer Science

class Student:
    def __init__(self, name, age, department):
        self.name = name
        self.age = age
        self.department = department

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")

name = input("Enter student name: ")
age = int(input("Enter student age: "))
department = input("Enter department: ")

stu = Student(name, age, department)

stu.display_details()


