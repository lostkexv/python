# datatypes in python
#  python has serveral built-in data types that are used to store different types of data
# the most common data types in python are:
#  string, integer, float, boolean, None

# string: a string is a sequence of characters enclosed in single or double quotes
name = "faye"

# integer: an integer is a whole number without a decimal point
age = 25

# float: a float is a number with a decimal point
height = 5.9

# boolean: a boolean is a data type that can have one of two values: True or False
isProgrammer = True

# None: None is a special data type that represents the absence of a value or a null value
# it is often used to indicate that a variable has no value or that a function does not return anything
nothing = None

# you can use the type() function to check the data type of a variable
print(type(name)) # <class 'str'>
print(type(age)) # <class 'int'>
print(type(height)) # <class 'float'>

# you can convert between data types using the built-in functions int(), float(), str(), and bool()
# for example, you can convert a string to an integer using the int() function
num_str = "10"
num_int = int(num_str)
# you cannot convert a string that does not represent a number to an integer, it will raise a ValueError

# convert an integer to a string using the str() function
num_int = 10
num_str = str(num_int)

# convert a float to an integer using the int() function
num_float = 5.9
num_int = int(num_float) # this will remove the decimal part and return 5

# convert a boolean to an integer using the int() function
isProgrammer = True
isProgrammer_int = int(isProgrammer) # this will return 1 for True and 0 for False

# convert an integer to a boolean using the bool() function
num_int = 0
isProgrammer = bool(num_int) # this will return False for 0 and True for

# convert a string to a boolean using the bool() function
# an empty string will return False and a non-empty string will return True
empty_str = ""
non_empty_str = "Hello"
isEmpty = bool(empty_str) # this will return False
isNonEmpty = bool(non_empty_str) # this will return True


