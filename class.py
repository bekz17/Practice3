# Example 1: Basic Class Definition and Object Creation
# Create a simple class 'Person' with a method to display info

class Person:
    def __init__(self, name, age):  # Constructor method
        self.name = name            # Instance variable
        self.age = age              # Instance variable

    def greet(self):                # Instance method
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

# Create objects of the class
person1 = Person("Alice", 25)
person2 = Person("Bob", 30)

person1.greet()  # Output: Hello, my name is Alice and I am 25 years old.
person2.greet()  # Output: Hello, my name is Bob and I am 30 years old.


# Example 2: Class Variables vs Instance Variables
# Class variables are shared among all instances
# Instance variables are unique to each object

class Dog:
    species = "Canine"  # Class variable

    def __init__(self, name, breed):
        self.name = name   # Instance variable
        self.breed = breed # Instance variable

dog1 = Dog("Buddy", "Labrador")
dog2 = Dog("Max", "Beagle")

print(dog1.name, dog1.breed, dog1.species)  # Buddy Labrador Canine
print(dog2.name, dog2.breed, dog2.species)  # Max Beagle Canine

# Modify class variable
Dog.species = "Dog"
print(dog1.species)  # Dog
print(dog2.species)  # Dog


# Example 3: Modifying and Deleting Object Properties
# We can change or delete instance variables after object creation

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

car1 = Car("Toyota", "Corolla")
print(car1.brand, car1.model)  # Toyota Corolla

# Modify properties
car1.model = "Camry"
print(car1.brand, car1.model)  # Toyota Camry

# Delete a property
del car1.brand
# print(car1.brand)  # ❌ This would raise an AttributeError


# Example 4: Instance Methods Using self and Multiple Objects
# Demonstrates how 'self' allows each object to maintain its own state

class BankAccount:
    bank_name = "Global Bank"  # Class variable

    def __init__(self, owner, balance=0):
        self.owner = owner      # Instance variable
        self.balance = balance  # Instance variable

    def deposit(self, amount):
        self.balance += amount
        print(f"{self.owner} deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"{self.owner} withdrew {amount}. New balance: {self.balance}")
        else:
            print(f"{self.owner} has insufficient funds.")

# Create multiple accounts
account1 = BankAccount("Alice", 1000)
account2 = BankAccount("Bob", 500)

account1.deposit(200)  # Alice deposited 200. New balance: 1200
account2.withdraw(100) # Bob withdrew 100. New balance: 400

# Access class variable
print(account1.bank_name)  # Global Bank
print(account2.bank_name)  # Global Bank