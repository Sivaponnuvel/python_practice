# Question 1 – Find the Second Largest Unique Number in a List
# Interview Topics: Lists, Loops, Conditional Statements, Comparisons, Duplicate Handling.
# Given a list of integers, find the second largest unique number without using sort() or sorted().
# Requirements:
# 1. Get the number of elements from the user.
# 2. Get integer values using input().
# 3. Store the values in a list.
# 4. Find the second largest unique number.
# 5. Do not use sort(), sorted() or max().
# 6. Use loops and conditional statements.
# 7. If a second largest unique number does not exist, display an appropriate message.
# Expected Output 1:
# Enter how many numbers: 6
# Enter number 1: 10
# Enter number 2: 20
# Enter number 3: 5
# Enter number 4: 20
# Enter number 5: 8
# Enter number 6: 15
# Original List: [10, 20, 5, 20, 8, 15]
# Second Largest Unique Number: 15
# Expected Output 2:
# Enter how many numbers: 4
# Enter number 1: 10
# Enter number 2: 10
# Enter number 3: 5
# Enter number 4: 5
# No Second Largest Unique Number Found

numbers = []

n = int(input("Enter how many numbers: "))

for i in range(n):
    number = int(input(f"Enter number {i + 1}: "))
    numbers.append(number)

print(f"Original List: {numbers}")

unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

largest = None
second_largest = None

for i in unique_numbers:
    if largest is None or i > largest:
            second_largest = largest
            largest = i

    elif second_largest is None or second_largest < i:
        second_largest = i

if second_largest is not None:
    print(f"Second Largest Unique Number: {second_largest}")
else:
    print("No Second Largest Unique Number Found")


# Question 2 – Find the First Duplicate Character in a String
# Interview Topics: Strings, Loops, Conditional Statements, Character Comparison.
# Given a string, find the first character that appears more than once while traversing the string from left to right.
# Requirements:
# 1. Get a string from the user using input().
# 2. Find the first duplicate character.
# 3. Use loops and conditional statements.
# 4. Do not use Counter() or dictionary frequency counting.
# 5. Do not use set() for finding duplicates.
# 6. If no duplicate character exists, display an appropriate message.
# Expected Output 1:
# Enter a string: programming
# First Duplicate Character: r
# Expected Output 2:
# Enter a string: python
# No Duplicate Character Found
# Expected Output 3:
# Enter a string: success
# First Duplicate Character: c

string = input("Enter a string: ")

duplicate_char  = None

for i in range(len(string)):
    count  = 0

    for j in range(len(string)):
        if string[i] == string[j]:
            count += 1

    if count > 1:
        duplicate_char = string[i]
        break

if duplicate_char is not None:
    print(f"First Duplicate Character: {duplicate_char}")

else:
    print("No Duplicate Character Found")