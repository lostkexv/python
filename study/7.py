# DATA STRUCTURES IN PYTHON
# Data structures help us store and organise multiple values.
# The four core built-in collection types are list, tuple, set and dict.

# 1. LISTS
# Lists are ordered and mutable: you can add, remove and change items.

fruits = ["apple", "banana", "mango"]
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])

fruits.append("orange")       # Add one item at the end.
fruits.insert(1, "grape")     # Insert at a particular index.
fruits.remove("banana")       # Remove the first matching value.
removed_fruit = fruits.pop()  # Remove and return the last item.
print("Fruits:", fruits)
print("Removed:", removed_fruit)

# Slicing creates a new list containing part of the original list.
print("First two:", fruits[:2])

# A list comprehension creates a list from an iterable.
numbers = [1, 2, 3, 4, 5]
squares = [number ** 2 for number in numbers]
even_numbers = [number for number in numbers if number % 2 == 0]
print("Squares:", squares)
print("Even numbers:", even_numbers)

# 2. TUPLES
# Tuples are ordered but immutable: their items cannot be reassigned.

coordinates = (10, 20)
x, y = coordinates  # Tuple unpacking.
print("Coordinates:", x, y)

# A one-item tuple needs a trailing comma.
single_item = ("Python",)
print("Single item tuple:", single_item)

# 3. DICTIONARIES
# Dictionaries store key-value pairs. Keys must be hashable.

student = {
    "name": "Alex",
    "age": 18,
    "score": 92,
}

print("Student:", student["name"])
print("Missing key safely:", student.get("email", "Not provided"))

student["score"] = 95       # Update a value.
student["course"] = "Python"  # Add a new key-value pair.

for key, value in student.items():
    print(f"{key}: {value}")

# Dictionary comprehension.
number_squares = {number: number ** 2 for number in range(1, 6)}
print("Number squares:", number_squares)

# 4. SETS
# Sets are unordered collections of unique values.

languages = {"Python", "JavaScript", "Python", "C++"}
languages.add("HTML")
languages.discard("C++")  # discard() does not raise an error if absent.
print("Languages:", languages)

frontend = {"HTML", "CSS", "JavaScript"}
programming = {"Python", "JavaScript", "C++"}
print("Both groups:", frontend & programming)  # Intersection.
print("All skills:", frontend | programming)   # Union.
print("Only frontend:", frontend - programming)  # Difference.

# 5. USEFUL BUILT-IN FUNCTIONS
scores = [82, 95, 74, 88]
print("Number of scores:", len(scores))
print("Highest score:", max(scores))
print("Lowest score:", min(scores))
print("Average score:", sum(scores) / len(scores))

# enumerate() gives each item an index.
for index, score in enumerate(scores, start=1):
    print(f"Student {index}: {score}")

# zip() combines items from multiple iterables.
names = ["Alex", "Sam", "Taylor"]
marks = [90, 85, 93]
for name, mark in zip(names, marks):
    print(f"{name}: {mark}")

# PRACTICE:
# 1. Make a list of five favourite games and print them one by one.
# 2. Store a person's name and age in a dictionary.
# 3. Find the common values in two sets.
# 4. Count how many times each word appears in a sentence using a dictionary.
