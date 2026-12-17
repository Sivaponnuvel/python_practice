# Question 1 – Maximum Sum of 3 Consecutive Elements
# Interview Topics: Lists, For Loop, Sliding Window, List Slicing, sum(), Conditional Statements.
# Task:
# Given a list of integers, find the maximum sum of any 3 consecutive elements.
# Requirements:
# 1. Get 5 or more integer values from the user using input().
# 2. Store the values in a list.
# 3. Consider exactly 3 consecutive elements at a time.
# 4. Calculate the sum of each group.
# 5. Find and print the maximum sum.
# 6. Do not sort the list.
# Example Output:
# Enter numbers: 2 1 5 1 3 2
# Maximum Sum of 3 Consecutive Elements: 9
# Explanation:
# - 2 + 1 + 5 = 8
# - 1 + 5 + 1 = 7
# - 5 + 1 + 3 = 9
# - 1 + 3 + 2 = 6
# Maximum sum = 9.

numbers = list(map(int, input("Enter numbers: ").split()))
n = 3

max_sum = sum(numbers[:n])

for i in range(len(numbers) - n + 1):
    consecutive_nums = numbers[i:i+n]
    current_number = sum(consecutive_nums)

    if current_number > max_sum:
        max_sum = current_number

print(f"Maximum Sum of {n} Consecutive Elements: {max_sum}")


# Question 2 – Maximum Consecutive Character Count
# Interview Topics: Strings, For Loop, Conditional Statements, String Indexing, Variables.
# Task:
# Given a string, find the maximum number of times the same character appears consecutively.
# Requirements:
# 1. Get a string from the user using input().
# 2. Use a loop to compare consecutive characters.
# 3. Count consecutive occurrences of each character.
# 4. Find the maximum consecutive count.
# 5. Print the character and its maximum consecutive count.
# 6. If multiple characters have the same maximum count, print the first character group.
# Example 1:
# Enter a string: aaabbccccdd
# Character: c
# Maximum Consecutive Count: 4
# Example 2:
# Enter a string: aabbbcc
# Character: b
# Maximum Consecutive Count: 3

string = input("Enter a string: ")

max_count = 0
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

print(f"Character: {char}")
print(f"Maximum Consecutive Count: {max_count}")