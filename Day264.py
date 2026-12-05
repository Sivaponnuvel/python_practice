# Question 1 – Find the Maximum Sum of 3 Consecutive Elements
# Interview Topics: Lists, For Loop, Indexing, Consecutive Elements, Conditional Statements, Maximum Value Logic.
# Task:
# Given a list of integers, find the maximum sum of any 3 consecutive elements.
# Example:
# numbers = [2, 1, 5, 1, 3, 2]
# Possible consecutive groups:
# - 2 + 1 + 5 = 8
# - 1 + 5 + 1 = 7
# - 5 + 1 + 3 = 9
# - 1 + 3 + 2 = 6
# Maximum sum = 9
# Requirements:
# 1. Get a list of integers from the user using input().
# 2. Find the sum of every group of 3 consecutive elements.
# 3. Use a for loop.
# 4. Use list indexing.
# 5. Find and display the maximum sum.
# 6. Don't use built-in functions like max().
# 7. Don't use external libraries.
# Expected Output:
# Enter numbers separated by spaces: 2 1 5 1 3 2
# Maximum sum of 3 consecutive elements: 9

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

max_num = 0

for i in range(len(numbers) - 3 + 1):
    cosecutive_nums = numbers[i:i+3]
    current_num = sum(cosecutive_nums)

    if current_num > max_num:
        max_num = current_num

print(f"Maximum sum of 3 consecutive elements: {max_num}")


# Question 2 – Find the Maximum Consecutive Character Count
# Interview Topics: Strings, For Loop, String Indexing, Conditional Statements, Consecutive Characters, Counter Variable.
# Task:
# Given a string, find the character that appears consecutively the maximum number of times.
# Example:
# Input: aaabbccccdd
# Consecutive character groups:
# - aaa → 3 times
# - bb → 2 times
# - cccc → 4 times
# - dd → 2 times
# Expected result: c appears consecutively 4 times.
# Requirements:
# 1. Get a string from the user using input().
# 2. Use a for loop to traverse the string.
# 3. Count consecutive occurrences of each character.
# 4. Track the character with the highest consecutive count.
# 5. Don't use max().
# 6. Don't use Counter or other built-in counting tools.
# 7. Display the character and its consecutive count.
# Expected Outputs:
# Enter a string: aaabbccccdd
# Character 'c' has the maximum consecutive count: 4
# Enter a string: aabbbcc
# Character 'b' has the maximum consecutive count: 3
# Enter a string: abcde
# Character 'a' has the maximum consecutive count: 1

string = input("Enter a string: ")

max_count = 1
current_count = 1
char = string[0]

for i in range(1, len(string)):
    if string[i] == string[i - 1]:
        current_count += 1
    else:
        current_count = 1

    if current_count > max_count:
        max_count = current_count
        char = string[i]

print(f"Character '{char}' has the maximum consecutive count: {max_count}")