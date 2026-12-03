# FUNCTIONS IN PYTHON
# A function is a reusable block of code that performs a task.
# Functions help us avoid repeating code and make programs easier to test.

# 1. A FUNCTION WITH PARAMETERS AND A RETURN VALUE

def add_numbers(num1, num2):
    """Return the sum of two numbers."""
    return num1 + num2


result = add_numbers(5, 10)
print("Sum:", result)

# 2. A FUNCTION WITHOUT PARAMETERS

def greet():
    """Return a simple greeting."""
    return "Hello, welcome to Python!"


print(greet())

# 3. PRINT VS RETURN
# print() displays something. return sends a value back to the caller.

def print_greeting():
    print("This function displays a message.")


def get_greeting():
    return "This function gives a value back."


print_greeting()
message = get_greeting()
print(message)

# 4. POSITIONAL AND KEYWORD ARGUMENTS

def greet_user(name, age):
    print(f"Hello {name}, you are {age} years old.")


greet_user("Alex", 18)
greet_user(age=18, name="Alex")

# 5. DEFAULT ARGUMENTS

def introduce(name, language="Python"):
    return f"{name} is learning {language}."


print(introduce("Sam"))
print(introduce("Taylor", "JavaScript"))

# 6. *args: collect extra positional arguments into a tuple.

def calculate_total(*numbers):
    return sum(numbers)


print("Total:", calculate_total(10, 20, 30, 40))

# 7. **kwargs: collect extra keyword arguments into a dictionary.

def display_profile(**details):
    for key, value in details.items():
        print(f"{key}: {value}")


display_profile(name="Alex", age=18, learning="Python")

# 8. A SMALL CALCULATOR BUILT FROM REUSABLE FUNCTIONS

def calculate(num1, num2, operator):
    """Perform one arithmetic operation and return the result."""
    if operator == "+":
        return num1 + num2
    if operator == "-":
        return num1 - num2
    if operator == "*":
        return num1 * num2
    if operator == "/":
        if num2 == 0:
            raise ZeroDivisionError("You cannot divide by zero.")
        return num1 / num2
    raise ValueError("Choose one of: +, -, *, /.")


print("Calculator result:", calculate(12, 4, "/"))

# PRACTICE:
# 1. Write a function that returns the largest of three numbers.
# 2. Write a function that converts Celsius to Fahrenheit.
# 3. Write a function that checks whether a number is even.
# 4. Add exponentiation to the calculator.
# 5. Try calling calculate(10, 0, "/") inside a try/except block.
