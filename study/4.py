# input in python
# the input() function is used to take input from the user
# the input() function takes a string as an argument and displays it as a prompt to the user
# the input() function returns the input as a string
# you can use the typecast() function to convert the input to a different data type
# for example, you can take input from the user and store it in a variable
input_str = input("Enter a string: ")
# this will take input from the user and store it in the variable input_str
# you can also use input function without any arguements or storing the input in a variable
input() # this will take input from the user and discard it

# some basic program
name = input("Enter your name: ")
age = int(input("Enter your age: ")) # this will take input from the user and convert it to an integer
height = float(input("Enter your height: ")) # this will take input from the user and convert it to a float
# bool("False") is True because every non-empty string is truthy.
# Compare the user's answer explicitly instead of calling bool() on the text.
programmer_answer = input("Are you learning programming? (yes/no): ").strip().lower()
isProgrammer = programmer_answer in {"yes", "y", "true"}

# we will use f-strings to display the input values
print(f"Hello {name}, you are {age} years old, your height is {height} and it is {isProgrammer} that you are a programmer.")

# f-strings are a way to format strings in python, they are prefixed with the letter 'f' and allow you to embed expressions inside string literals using curly braces {}

# escape sequences are special characters that are used to represent certain characters in a string
# the most common escape sequences in python are:
# \n: new line
# \t: tab
# \\: backslash
# \': single quote
# \": double quote
# you can use escape sequences to format strings in python

# you can also use ''' ''' or """ """ to create multi-line strings in python
print(f'''
name: {name}
age: {age}
height: {height}
isProgrammer: {isProgrammer}
    ''')


