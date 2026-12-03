# LAMBDA FUNCTIONS AND FUNCTIONAL TOOLS
# A lambda is a small anonymous function containing one expression.
# Syntax: lambda parameters: expression

# A normal function:
def add_numbers(a, b):
    return a + b


# The same idea using lambda:
add_with_lambda = lambda a, b: a + b
print("Normal function:", add_numbers(5, 3))
print("Lambda function:", add_with_lambda(5, 3))

square = lambda number: number ** 2
print("Square:", square(6))

# LAMBDA WITH sorted()
# key tells sorted() which value should be used for ordering.
people = [
    {"name": "Sam", "age": 21},
    {"name": "Alex", "age": 18},
    {"name": "Taylor", "age": 20},
]
people_by_age = sorted(people, key=lambda person: person["age"])
print("Sorted by age:", people_by_age)

# MAP
# map(function, iterable) applies a function to each item.
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda number: number ** 2, numbers))
print("Squares:", squared_numbers)

# FILTER
# filter(function, iterable) keeps items for which the function is truthy.
even_numbers = list(filter(lambda number: number % 2 == 0, numbers))
print("Even numbers:", even_numbers)

# LIST COMPREHENSIONS ARE OFTEN CLEARER THAN map() AND filter().
squares_again = [number ** 2 for number in numbers]
evens_again = [number for number in numbers if number % 2 == 0]
print("Comprehension squares:", squares_again)
print("Comprehension evens:", evens_again)

# PRACTICE:
# 1. Use lambda to multiply two numbers.
# 2. Sort a list of names by their length.
# 3. Use map() to convert a list of temperatures from C to F.
# 4. Use filter() to keep words longer than five characters.
# 5. Rewrite one map/filter example using a comprehension and compare readability.
