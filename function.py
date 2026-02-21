# Example 1: Basic Function (No Parameters)
# This function does not take any input.
# It simply prints a message when called.

def greet():
    print("Hello from a function")

greet()


# Example 2: Function with Parameters
# This function takes one parameter (name).
# The parameter allows us to personalize the message.

def greet_person(name):
    print("Hello", name)

greet_person("Alice")
greet_person("Bob")


# Example 3: Function that Returns a Value
# This function takes two numbers and returns their sum.
# The result is stored in a variable and printed later.

def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print("The sum is:", result)


# Example 4: Function with Default Parameter
# This function has a default value.
# If no argument is given, it uses the default value.

def greet_country(country="Kazakhstan"):
    print("Hello from", country)

greet_country("Canada")
greet_country()

# Example 1: Using the return value directly
# The function returns a string.
# We use the returned value directly inside print().

def get_greeting():
    return "Hello from a function"

print(get_greeting())


# Example 2: Storing the return value in a variable
# Instead of printing directly, we save the returned value first.

def get_message():
    return "Welcome to Python!"

message = get_message()
print(message)


# Example 3: Function returning a calculated result
# This function returns the product of two numbers.
# The returned value is used in a mathematical expression.

def multiply(a, b):
    return a * b

print("Result:", multiply(4, 5))


# Example 4: Using a returned value inside another function
# One function returns a value.
# Another function uses that returned value.

def get_number():
    return 10

def double_number():
    return get_number() * 2

print("Doubled number:", double_number())

