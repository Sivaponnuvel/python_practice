# Question 1 – Check Whether a Number Is Palindrome or Not
# Interview Topics: While Loop, Arithmetic Operators, Modulus (%), Floor Division (//), Conditional Statements.
# Given an integer, check whether it is a palindrome number.
# A palindrome number is a number that remains the same when its digits are reversed.
# Examples:
# - 121 → Palindrome
# - 1331 → Palindrome
# - 123 → Not a Palindrome
# - 12321 → Palindrome
# Requirements:
# 1. Get an integer from the user using input().
# 2. Reverse the number using a while loop.
# 3. Use modulus (%) and floor division (//).
# 4. Do not convert the number into a string.
# 5. Do not use built-in reverse functions.
# 6. Compare the reversed number with the original number.
# 7. Display whether the number is a palindrome or not.
# Expected Output 1:
# Enter a number: 121
# 121 is a Palindrome Number
# Expected Output 2:
# Enter a number: 123
# 123 is Not a Palindrome Number
# Expected Output 3:
# Enter a number: 1331
# 1331 is a Palindrome Number

number = int(input("Enter a number: "))

original = number

rev_num = 0

while number > 0:
    digit = number % 10
    rev_num = rev_num * 10 + digit
    number //= 10

if original == rev_num:
    print(f"{original} is a Palindrome Number")
else:
    print(f"{original} is Not a Palindrome Number")


# Question 2 – Check Whether a String Is Palindrome or Not
# Interview Topics: Strings, Loops, String Indexing, Conditional Statements, String Manipulation.
# Given a string, check whether it is a palindrome.
# A palindrome string is a string that reads the same forward and backward.
# Examples:
# - madam → Palindrome
# - level → Palindrome
# - python → Not a Palindrome
# - radar → Palindrome
# Requirements:
# 1. Get a string from the user using input().
# 2. Check whether the string is a palindrome.
# 3. Use loops and conditional statements.
# 4. Do not use slicing ([::-1]).
# 5. Do not use built-in reverse functions.
# 6. The comparison should be case-insensitive.
# 7. Ignore spaces in the string.
# 8. Display whether the string is a palindrome or not.
# Expected Output 1:
# Enter a string: madam
# madam is a Palindrome String
# Expected Output 2:
# Enter a string: Python
# Python is Not a Palindrome String
# Expected Output 3:
# Enter a string: Madam
# Madam is a Palindrome String
# Expected Output 4:
# Enter a string: nurses run
# nurses run is a Palindrome String

string = input("Enter a string: ").lower()

string = string.replace(" ", "")

rev_str = ""

for i in string:
    rev_str = i + rev_str

if string == rev_str:
    print(f"{string} is a Palindrome String")

else:
    print(f"{string} is Not a Palindrome String")