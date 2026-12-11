# Question 1 – Student Marks Using Dictionary
# Interview Topics: Dictionary, keys(), values(), items(), For Loop, Conditional Statements.
# Task:
# Create a dictionary containing student names and their marks. Find and print the student who scored the highest marks.
# Requirements:
# 1. Get the number of students using input().
# 2. Get each student's name and marks using input().
# 3. Store the details in a dictionary.
# 4. Find the highest marks using a loop.
# 5. Print the name and marks of the highest-scoring student.
# 6. If multiple students have the same highest marks, print all their names.
# Example:
# Enter number of students: 4
# Enter student name: Arun
# Enter marks: 85
# Enter student name: Bala
# Enter marks: 92
# Enter student name: Kumar
# Enter marks: 78
# Enter student name: Ravi
# Enter marks: 92
# Highest Scorer(s):
# Bala: 92
# Ravi: 92

n = int(input("Enter number of students: "))

students = {}

for i in range(n):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))

    students[name] = marks

print("Highest Scorer(s):")

highest_mark = None
highest_students = []

for key, value in students.items():
    if highest_mark is None or highest_mark < value:
        highest_mark = value
        highest_students = [key]

    elif value == highest_mark:
        highest_students.append(key)

for i in highest_students:
    print(f"{i}: {highest_mark}")


