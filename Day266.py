# Question 1 – Encapsulation
# Interview Topics: Class, Object, Constructor, Private Variables, Getter, Setter, Encapsulation.
# Task:
# Create a class called BankAccount to manage a bank account balance using encapsulation.
# Requirements:
# 1. Create a class named BankAccount.
# 2. Create a constructor accepting account_holder and balance.
# 3. Store the balance as a private variable using __balance.
# 4. Create a getter method named get_balance() to access the balance.
# 5. Create a setter method named deposit() to add money to the balance.
# 6. Don't allow negative or zero deposit amounts.
# 7. Display the account holder's name and updated balance.
# 8. Create an object and test the deposit operation.
# Expected Output:
# Account Holder: Arun
# Initial Balance: 5000
# Deposit Amount: 2000
# Updated Balance: 7000

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return amount
        else:
            print("Deposit amount must be greater than zero")

obj = BankAccount("Arun", 5000)

print(f"Account Holder: {obj.account_holder}")
print(f"Initial Balance: {obj.get_balance()}")
print(f"Deposit Amount: {obj.deposit(2000)}")
print(f"Updated Balance: {obj.get_balance()}")


