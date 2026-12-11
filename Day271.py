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


# Question 2 – Set: Common and Unique Elements
# Interview Topics: Set, add(), intersection(), union(), difference(), Set Operations.
# Task:
# Get two lists of numbers from the user. Convert them into sets and find their common and unique elements.
# Requirements:
# 1. Get two lists using input().
# 2. Convert both lists into sets.
# 3. Find common elements using intersection.
# 4. Find all unique elements from both sets using union.
# 5. Find elements present only in the first set using difference.
# 6. Print all three results.
# Example:
# Enter first list: 1 2 3 4 5
# Enter second list: 3 4 5 6 7
# Common Elements: {3, 4, 5}
# All Unique Elements: {1, 2, 3, 4, 5, 6, 7}
# Only First List Elements: {1, 2}

list1 = set(map(int, input("Enter first list: ").split()))
list2 = set(map(int, input("Enter second list: ").split()))

common = list1.intersection(list2)
unique = list1.union(list2)
first_list = list1.difference(list2)

print(f"Common Elements: {common}")
print(f"All Unique Elements: {unique}")
print(f"Only First List Elements: {first_list}")