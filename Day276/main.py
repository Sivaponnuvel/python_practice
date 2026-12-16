# Question 1 – Write and Read Student Details from a File
# Interview Topics: File Handling, open(), write(), read(), with statement, File Modes.
# Task:
# Write a Python program to collect student details, save them into a text file, and read the saved details.
# Requirements:
# 1. Get student name, age, and department using input().
# 2. Open a file named student.txt in write mode (w).
# 3. Write all student details into the file.
# 4. Close the file using the with statement.
# 5. Open the same file in read mode (r).
# 6. Read and display the stored details.
# Example Output:
# Enter student name: Siva
# Enter student age: 22
# Enter department: Computer Application
# Student Details Saved Successfully!
# --- Student Details ---
# Name: Siva
# Age: 22
# Department: Computer Application

filename = "D:/Backend/Python/Own try/python_practice/Day276/student.txt"

name = input("Enter student name: ")
age = int(input("Enter student age: "))
department = input("Enter department: ")

with open(filename, "w") as file:
    file.write(f"Name: {name}\n")
    file.write(f"Age: {age}\n")
    file.write(f"Department: {department}\n")

print("--- Student Details ---")
with open(filename, "r") as file:
    read = file.read()
    print(read)


