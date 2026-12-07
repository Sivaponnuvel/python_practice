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


# Question 2 – Polymorphism
# Interview Topics: Polymorphism, Inheritance, Method Overriding, Parent Class, Child Class, Objects.
# Task:
# Create a parent class called Animal and two child classes called Dog and Cat.
# Each animal should have its own implementation of the sound() method.
# Requirements:
# 1. Create a parent class named Animal.
# 2. Create a method named sound() inside the parent class.
# 3. Create a child class named Dog that inherits from Animal.
# 4. Override the sound() method inside Dog to display Dog barks.
# 5. Create another child class named Cat that inherits from Animal.
# 6. Override the sound() method inside Cat to display Cat meows.
# 7. Create objects for both classes.
# 8. Call the same method sound() using both objects.
# Expected Output:
# Dog barks
# Cat meows

class Animal:
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

obj1 = Dog()
obj2 = Cat()

obj1.sound()
obj2.sound()