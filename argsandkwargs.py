# Example 1: Basic use of *args
# The * before the parameter name allows the function to accept
# any number of positional arguments.
# Inside the function, 'kids' becomes a tuple.

def my_function(*kids):
    print("The youngest child is", kids[2])

my_function("Emil", "Tobias", "Linus")


# Example 2: Looping through *args
# We do not know how many numbers will be passed.
# We iterate through them using a for loop.

def print_numbers(*numbers):
    for number in numbers:
        print("Number:", number)

print_numbers(1, 2, 3, 4, 5)


# Example 3: Calculating the sum of any number of values
# This function adds all given numbers together.

def calculate_sum(*values):
    total = 0
    for value in values:
        total += value
    return total

print("Total sum:", calculate_sum(10, 20, 30))


# Example 4: Mixing normal parameters with *args
# 'product' is a normal parameter.
# '*prices' collects all remaining positional arguments into a tuple.

def total_price(product, *prices):
    total = sum(prices)
    print("Product:", product)
    print("Total price:", total)

total_price("Laptop", 500, 200, 300)

# Example 1: Basic use of **kwargs
# The ** before the parameter name allows the function to accept
# any number of keyword arguments.
# Inside the function, 'kid' becomes a dictionary.

def my_function(**kid):
    print("His last name is", kid["lname"])

my_function(fname="Tobias", lname="Refsnes")


# Example 2: Looping through **kwargs
# We do not know how many keyword arguments will be passed.
# We can loop through keys and values.

def print_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25, city="London")


# Example 3: Mixing normal parameters with **kwargs
# 'name' is a normal parameter.
# '**details' collects all additional keyword arguments into a dictionary.

def student_details(name, **details):
    print("Student Name:", name)
    for key, value in details.items():
        print(f"{key}: {value}")

student_details("John", age=18, grade="A", school="High School")


# Example 4: Using **kwargs to pass arguments to another function
# '**data' can be forwarded to other functions that accept keyword arguments.

def display_user(**data):
    print("User Information:")
    for key, value in data.items():
        print(f"{key}: {value}")

def create_user(**kwargs):
    display_user(**kwargs)

create_user(username="jane_doe", email="jane@mail.com", role="admin")

