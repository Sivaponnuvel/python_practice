# Question 1 – Find the Student with the Highest Marks
# Interview Topics: Dictionary, For Loop, items(), Conditional Statements, Variables.
# Task:
# Given student names and marks stored in a dictionary, find the student who scored the highest marks.
# Requirements:
# 1. Get the number of students using input().
# 2. Get each student's name and marks from the user.
# 3. Store the details in a dictionary.
# 4. Use a loop to find the highest marks.
# 5. Print the student's name and highest marks.
# 6. Do not use max().
# Example Output:
# Enter number of students: 3
# Enter student name: Arun
# Enter marks: 85
# Enter student name: Bala
# Enter marks: 95
# Enter student name: Kavin
# Enter marks: 78
# Topper: Bala
# Highest Marks: 95

students = {}

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    mark = int(input("Enter marks: "))
    students[name] = mark

highest_mark = 0
highest_stu = ""

for name, mark in students.items():
    if mark > highest_mark:
        highest_mark = mark
        highest_stu = name

print(f"Topper: {highest_stu}")
print(f"Highest Marks: {highest_mark}")


# Question 2 – Count Character Frequency Using Dictionary
# Interview Topics: Dictionary, Strings, For Loop, Conditional Statements, Dictionary Methods.
# Task:
# Given a string, count how many times each character appears using a dictionary.
# Requirements:
# 1. Get a string from the user using input().
# 2. Create an empty dictionary.
# 3. Use a for loop to access each character.
# 4. If the character already exists, increase its count by 1.
# 5. Otherwise, add the character with a count of 1.
# 6. Print the final character frequency.
# 7. Ignore spaces.
# Example Output:
# Enter a string: hello world
# Character Frequency:
# {'h': 1, 'e': 1, 'l': 3, 'o': 2, 'w': 1, 'r': 1, 'd': 1}

user = input("Enter a string: ")
user = user.replace(" ", "")

freq = {}

for i in user:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

print("Character Frequency:")
print(freq)