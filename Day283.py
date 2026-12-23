# Question 1 – Abstraction Using ABC
# Interview Topics: Abstraction, ABC, abstractmethod, Inheritance, Method Overriding.
# Task:
# Create an abstract class named Vehicle and implement a child class named Car.
# Requirements:
# 1. Import ABC and abstractmethod from abc.
# 2. Create an abstract class Vehicle.
# 3. Define an abstract method start() inside Vehicle.
# 4. Create a child class Car that inherits from Vehicle.
# 5. Implement the start() method inside Car.
# 6. Get the car name using runtime input().
# 7. Create a Car object and call the start() method.
# Expected Output:
# Enter car name: BMW
# BMW is starting...

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):
    def __init__(self, name):
        self.name = name

    def start(self):
        print(f"{self.name} is starting...")

name = input("Enter car name: ")

obj = Car(name)
obj.start()


