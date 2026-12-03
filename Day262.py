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


