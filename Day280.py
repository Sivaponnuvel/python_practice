# Question 1 – Find Index and Value Using enumerate()
# Interview Topics: Lists, enumerate(), For Loop, Conditional Statements, Indexing.
# Task:
# Given a list of integers, find and print all numbers that are greater than 10 along with their indexes using enumerate().
# Requirements:
# 1. Get multiple integers from the user using input().
# 2. Store them in a list.
# 3. Use enumerate() to access both index and value.
# 4. Print only numbers greater than 10.
# 5. Do not use range() or manual index tracking.
# Example Output:
# Enter numbers: 5 15 20 8 30 10
# Index: 1, Value: 15
# Index: 2, Value: 20
# Index: 4, Value: 30

numbers = list(map(int, input("Enter numbers: ").split()))

for index, value in enumerate(numbers):
    if value > 10:
        print(f"Index: {index}, Value: {value}")


# Question 2 – Combine Two Lists Using zip()
# Interview Topics: Lists, zip(), For Loop, Tuple Unpacking, Dictionary.
# Task:
# Given two lists, one containing student names and another containing their marks, combine them into a dictionary using zip().
# Requirements:
# 1. Get the number of students using input().
# 2. Get student names and marks from the user.
# 3. Store names and marks in separate lists.
# 4. Use zip() to combine both lists.
# 5. Convert the result into a dictionary using dict().
# 6. Print the student names and their marks.
# Example Output:
# Enter number of students: 3
# Enter student name: Arun
# Enter marks: 85
# Enter student name: Bala
# Enter marks: 90
# Enter student name: Kavin
# Enter marks: 78
# Student Marks:
# {'Arun': 85, 'Bala': 90, 'Kavin': 78}

number = int(input("Enter number of students: "))

names = []
ages = []

for i in range(number):
    name = input("Enter student name: ")
    age = int(input("Enter marks: "))
    names.append(name)
    ages.append(age)

result = dict(zip(names, ages))

print(result)