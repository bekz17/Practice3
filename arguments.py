# Example 1: Basic Positional-Only Argument
# The "/" means that 'name' can ONLY be passed as a positional argument.
# It cannot be used as a keyword argument.

def greet(name, /):
    print("Hello", name)

greet("Emil")   # Correct
# greet(name="Emil")  # ❌ This would cause an error


# Example 2: Multiple Positional-Only Arguments
# Both 'a' and 'b' must be passed by position.

def subtract(a, b, /):
    return a - b

print(subtract(10, 3))   # Correct
# print(subtract(a=10, b=3))  # ❌ Error


# Example 3: Mixing Positional-Only and Normal Arguments
# 'x' is positional-only.
# 'y' can be passed either positionally or as a keyword argument.

def divide(x, /, y):
    return x / y

print(divide(20, 4))        # Both positional
print(divide(20, y=5))      # 'y' as keyword is allowed
# print(divide(x=20, y=5))  # ❌ Error (x is positional-only)


# Example 4: Practical Example – Student Info
# 'student_id' must always be given positionally.
# 'grade' can be given as a keyword argument.

def student_info(student_id, /, grade):
    print("Student ID:", student_id)
    print("Grade:", grade)

student_info(101, grade="A")
# student_info(student_id=101, grade="A")  # ❌ Error

# Example 1: Basic Keyword-Only Argument
# The "*" means that 'name' MUST be passed as a keyword argument.
# It cannot be passed positionally.

def greet(*, name):
    print("Hello", name)

greet(name="Emil")   # Correct
# greet("Emil")      # ❌ This would cause an error


# Example 2: Multiple Keyword-Only Arguments
# Both 'length' and 'width' must be specified using keywords.

def calculate_area(*, length, width):
    return length * width

print(calculate_area(length=5, width=3))   # Correct
# print(calculate_area(5, 3))              # ❌ Error


# Example 3: Mixing Positional and Keyword-Only Arguments
# 'product' is positional.
# 'price' and 'quantity' are keyword-only.

def order_summary(product, *, price, quantity):
    total = price * quantity
    print("Product:", product)
    print("Total cost:", total)

order_summary("Laptop", price=1000, quantity=2)
# order_summary("Laptop", 1000, 2)  # ❌ Error


# Example 4: Practical Example – User Account Creation
# 'username' is positional.
# 'email' and 'password' must be provided as keyword arguments.

def create_account(username, *, email, password):
    print("Username:", username)
    print("Email:", email)
    print("Account created successfully!")

create_account("john_doe", email="john@mail.com", password="1234")
# create_account("john_doe", "john@mail.com", "1234")  # ❌ Error

