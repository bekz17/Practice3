# Example 1: Basic Parent and Child Class
# Child class inherits from Parent class and uses its methods

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound.")

class Dog(Animal):  # Dog inherits from Animal
    pass

dog1 = Dog("Buddy")
dog1.speak()  # Output: Buddy makes a sound.


# Example 2: Method Overriding
# Child class overrides a method from the parent class

class Cat(Animal):
    def speak(self):  # Override parent method
        print(f"{self.name} says Meow!")

cat1 = Cat("Whiskers")
cat1.speak()  # Output: Whiskers says Meow!


# Example 3: Using super() to Call Parent Methods
# Child can extend parent behavior instead of replacing it

class Bird(Animal):
    def speak(self):
        super().speak()  # Call parent method
        print(f"{self.name} also chirps happily!")

bird1 = Bird("Tweety")
bird1.speak()
# Output:
# Tweety makes a sound.
# Tweety also chirps happily!


# Example 4: Multiple Inheritance
# Child class inherits from two parent classes

class Flyer:
    def fly(self):
        print("Flying high!")

class Swimmer:
    def swim(self):
        print("Swimming fast!")

class Duck(Flyer, Swimmer):  # Inherits from both Flyer and Swimmer
    def speak(self):
        print("Quack!")

duck1 = Duck()
duck1.fly()   # Output: Flying high!
duck1.swim()  # Output: Swimming fast!
duck1.speak() # Output: Quack!