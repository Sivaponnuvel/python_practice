# Question 1 – Find the Character Frequency in a String Using Dictionary
# Interview Topics: Dictionaries, Strings, Loops, Conditional Statements, Key-Value Pairs.
# Given a string, count how many times each character appears using a dictionary.
# Requirements:
# 1. Get a string from the user using input().
# 2. Create an empty dictionary.
# 3. Traverse the string using a loop.
# 4. Count the frequency of each character using dictionary operations.
# 5. Do not use Counter() from the collections module.
# 6. Display each character and its frequency.
# 7. Ignore spaces in the string.
# Expected Output 1:
# Enter a string: programming
# Character Frequency:
# p : 1
# r : 2
# o : 1
# g : 2
# a : 1
# m : 2
# i : 1
# n : 1
# Expected Output 2:
# Enter a string: hello world
# Character Frequency:
# h : 1
# e : 1
# l : 3
# o : 2
# w : 1
# r : 1
# d : 1

string = input("Enter a string: ")
string = string.replace(" ", "")

freq = {}

for i in string:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

print("Character Frequency:")
for key, value in freq.items():
    print(f"{key} : {value}")


# Question 2 – Find the Student with the Highest Marks
# Interview Topics: Dictionaries, Key-Value Pairs, Loops, Conditional Statements, Dictionary Traversal.
# Given a dictionary containing student names and their marks, find the student who scored the highest marks.
# Requirements:
# 1. Get the number of students from the user.
# 2. Get each student's name and marks using input().
# 3. Store student names as dictionary keys and marks as values.
# 4. Find the student with the highest marks using a loop.
# 5. Do not use max() or sorted().
# 6. If two or more students have the same highest marks, display all their names.
# 7. Display the student name(s) and highest marks.
# Expected Output 1:
# Enter number of students: 4
# Enter student name: Arun
# Enter marks: 85
# Enter student name: Bala
# Enter marks: 92
# Enter student name: Kumar
# Enter marks: 78
# Enter student name: Ravi
# Enter marks: 88
# Student Marks: {'Arun': 85, 'Bala': 92, 'Kumar': 78, 'Ravi': 88}
# Highest Marks: 92
# Student(s) with Highest Marks: Bala
# Expected Output 2:
# Enter number of students: 4
# Enter student name: Arun
# Enter marks: 90
# Enter student name: Bala
# Enter marks: 85
# Enter student name: Kumar
# Enter marks: 90
# Enter student name: Ravi
# Enter marks: 75
# Highest Marks: 90
# Student(s) with Highest Marks: Arun, Kumar

students = {}

n = int(input("Enter number of students: "))

for i in range(n):
    name = input("Enter student name: ")
    marks = int(input("Enter marks: "))
    students[name] = marks

highest_mark = list(students.values())[0]

for value in students.values():
    if value > highest_mark:
        highest_mark = value

highest_students = []

for key, value in students.items():
    if value == highest_mark:
        highest_students.append(key)

print(f"Highest Marks: {highest_mark}")
print("Student(s) with Highest Marks:",", ".join(highest_students))