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


