# Question 1 – Student Details Using Class and Object
# Interview Topics: Class, Object, Constructor (__init__), self, Instance Methods, User Input.
# Task:
# Create a Student class that accepts student details from the user and displays them using an object.
# Requirements:
# 1. Create a class named Student.
# 2. Create a constructor with name, age, and department.
# 3. Get all three values using input().
# 4. Create an object and pass the input values to it.
# 5. Create a method named display_details().
# 6. Display all student details using that method.
# Example:
# Enter student name: Arun
# Enter student age: 22
# Enter department: Computer Science
# Student Details:
# Name: Arun
# Age: 22
# Department: Computer Science

class Student:
    def __init__(self, name, age, department):
        self.name = name
        self.age = age
        self.department = department

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")

name = input("Enter student name: ")
age = int(input("Enter student age: "))
department = input("Enter department: ")

stu = Student(name, age, department)

stu.display_details()


# Question 2 – Bank Account Using Encapsulation
# Interview Topics: Encapsulation, Private Variables, Constructor, Getter Method, Instance Methods, User Input.
# Task:
# Create a BankAccount class that stores account details and performs deposit and withdrawal operations.
# Requirements:
# 1. Create a class named BankAccount.
# 2. Get account holder name and initial balance using input().
# 3. Store the balance as a private variable using __balance.
# 4. Create a get_balance() method to display the balance.
# 5. Create a deposit() method to add money.
# 6. Create a withdraw() method to withdraw money.
# 7. Do not allow zero or negative deposit/withdrawal amounts.
# 8. Do not allow withdrawal if the amount exceeds the available balance.
# 9. Create an object and perform the operations using user input.
# Example:
# Enter account holder name: Arun
# Enter initial balance: 5000
# Enter deposit amount: 2000
# Deposit successful
# Enter withdrawal amount: 1000
# Withdrawal successful
# Account Holder: Arun
# Available Balance: 6000

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount")
        else:
            self.__balance += amount
            print("Deposit successful")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            print("Withdrawal successful")
            self.__balance -= amount

    def get_balance(self):
        print(f"Available Balance: {self.__balance}")

account_holder = input("Enter account holder name: ")
balance = int(input("Enter initial balance: "))

obj = BankAccount(account_holder, balance)

deposit_amount = int(input("Enter deposit amount: "))
obj.deposit(deposit_amount)

withdraw_amount = int(input("Enter withdrawal amount: "))
obj.withdraw(withdraw_amount)

print(f"Account Holder: {obj.account_holder}")
obj.get_balance()