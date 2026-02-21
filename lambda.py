# Example 1: Lambda that adds 10 to an argument
# 'a' is the input, and the lambda returns a + 10

x = lambda a: a + 10
print(x(5))   # Output: 15


# Example 2: Lambda with two arguments
# Multiplies 'a' and 'b' and returns the result

x = lambda a, b: a * b
print(x(5, 6))  # Output: 30


# Example 3: Lambda with three arguments
# Sums 'a', 'b', and 'c' and returns the result

x = lambda a, b, c: a + b + c
print(x(5, 6, 2))  # Output: 13


# Example 4: Using lambda inside another function (anonymous function)
# 'myfunc' returns a lambda that multiplies its input by 'n'.
# This allows creating specialized functions like 'mydoubler' and 'mytripler'

def myfunc(n):
    return lambda a: a * n

mydoubler = myfunc(2)
mytripler = myfunc(3)

print(mydoubler(11))  # Output: 22
print(mytripler(11))  # Output: 33

# Example 1: Double all numbers in a list using map()
# 'lambda x: x * 2' is applied to each element in the list

numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)  # Output: [2, 4, 6, 8, 10]


# Example 2: Convert all strings in a list to uppercase
# The lambda applies the .upper() method to each string

fruits = ["apple", "banana", "cherry"]
upper_fruits = list(map(lambda x: x.upper(), fruits))
print(upper_fruits)  # Output: ['APPLE', 'BANANA', 'CHERRY']


# Example 3: Square each number in a list
# The lambda multiplies each number by itself

nums = [2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, nums))
print(squared)  # Output: [4, 9, 16, 25]


# Example 4: Add corresponding elements from two lists
# map() can take multiple iterables; the lambda receives one element from each list

list1 = [1, 2, 3]
list2 = [4, 5, 6]
summed = list(map(lambda x, y: x + y, list1, list2))
print(summed)  # Output: [5, 7, 9]

# Example 1: Filter out even numbers from a list
# The lambda returns True for numbers that are odd

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print(odd_numbers)  # Output: [1, 3, 5, 7]


# Example 2: Filter strings longer than 5 characters
# The lambda returns True for strings with length > 5

fruits = ["apple", "banana", "cherry", "kiwi", "orange"]
long_fruits = list(filter(lambda x: len(x) > 5, fruits))
print(long_fruits)  # Output: ['banana', 'cherry', 'orange']


# Example 3: Filter numbers greater than a threshold
# The lambda checks if the number is greater than 10

nums = [5, 12, 7, 18, 3, 20]
greater_than_10 = list(filter(lambda x: x > 10, nums))
print(greater_than_10)  # Output: [12, 18, 20]


# Example 4: Filter names that start with a specific letter
# The lambda checks if the first character is 'A'

names = ["Alice", "Bob", "Alex", "Charlie", "Anna"]
a_names = list(filter(lambda x: x[0] == "A", names))
print(a_names)  # Output: ['Alice', 'Alex', 'Anna']


# Example 1: Sort a list of tuples by the second element
# The lambda returns the second element of each tuple as the key

students = [("Emil", 25), ("Tobias", 22), ("Linus", 28)]
sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)  # Output: [('Tobias', 22), ('Emil', 25), ('Linus', 28)]


# Example 2: Sort a list of strings by their length
# The lambda returns the length of each string

fruits = ["apple", "banana", "kiwi", "cherry", "orange"]
sorted_fruits = sorted(fruits, key=lambda x: len(x))
print(sorted_fruits)  # Output: ['kiwi', 'apple', 'banana', 'cherry', 'orange']


# Example 3: Sort numbers by their absolute value
# The lambda returns the absolute value of each number

numbers = [5, -2, 9, -7, 3]
sorted_numbers = sorted(numbers, key=lambda x: abs(x))
print(sorted_numbers)  # Output: [-2, 3, 5, -7, 9]


# Example 4: Sort a list of dictionaries by a specific key
# The lambda extracts the 'age' from each dictionary

people = [{"name": "Alice", "age": 25},
          {"name": "Bob", "age": 20},
          {"name": "Charlie", "age": 30}]
sorted_people = sorted(people, key=lambda x: x["age"])
print(sorted_people)
# Output: [{'name': 'Bob', 'age': 20}, {'name': 'Alice', 'age': 25}, {'name': 'Charlie', 'age': 30}]