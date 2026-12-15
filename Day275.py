# Question 1 – Find the Second Largest Unique Number
# Interview Topics: Lists, For Loop, Conditional Statements, Sorting Logic, Variables.
# Task:
# Write a Python program to find the second largest unique number in a list without using the sort() or sorted() methods.
# Requirements:
# 1. Get numbers from the user using input().
# 2. Convert the input into a list of integers.
# 3. Find the second largest unique number.
# 4. Do not use sort() or sorted().
# 5. Print the result.
# 6. If a second largest number doesn't exist, print an appropriate message.
# Example Output:
# Enter numbers: 10 20 30 20 40 30
# Second Largest Number: 30

numbers = list(map(int, input("Enter numbers: ").split()))

largest = None
second_largest = None

for i in numbers:
    if largest is None or i > largest:
        if i != largest:
            second_largest = largest
            largest = i

    elif (second_largest is None or i > second_largest) and i != largest:
        second_largest = i

if second_largest is not None:
    print(f"Second Largest Number: {second_largest}")
else:
    print("Second largest unique number does not exist")


# Question 2 – Find the First Non-Repeating Character in a String
# Interview Topics: Strings, For Loop, Conditional Statements, String Methods, Frequency Counting.
# Task:
# Write a Python program to find the first character that appears only once in a given string.
# Requirements:
# 1. Get a string from the user using input().
# 2. Use a loop to identify character frequency.
# 3. Find the first character whose frequency is exactly one.
# 4. Print that character.
# 5. If every character repeats, print an appropriate message.
# 6. Maintain the original character order.
# Example 1:
# Enter a string: programming
# First Non-Repeating Character: p
# Example 2:
# Enter a string: aabbcc
# No Non-Repeating Character Found

string = input("Enter a string: ")

freq = {}

for i in string:
    if i not in freq:
        freq[i] = 1
    else:
        freq[i] += 1

for i in string:
    if freq[i] == 1:
        print(f"First Non-Repeating Character: {i}")
        break

else:
    print("No Non-Repeating Character Found")