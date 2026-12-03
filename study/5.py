
# conditional statements in python are used to perform different actions based on different conditions. The most common conditional statements in python are:
# if statement: used to execute a block of code if a condition is true
# elif statement: used to execute a block of code if the previous condition is false and the current condition is true
# else statement: used to execute a block of code if all the previous conditions are false
x = 10
if x > 5:
    print("x is greater than 5") # this will be executed because the condition is true
elif x == 5: #stands for "else if" and is used to check multiple conditions
    print("x is equal to 5") # this will not be executed because the condition is false
else:
    print("x is less than 5") # this will not be executed because the condition is false

# now we will make a program based on all the knowledge we have learned so far.
# a calaculator program that takes two numbers and an operator as input from the user and performs the operation based on the operator
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    result = num1 + num2
    print(f"{num1} + {num2} = {result}")
elif operator == "-":
    result = num1 - num2
    print(f"{num1} - {num2} = {result}")
elif operator == "*":
    result = num1 * num2
    print(f"{num1} * {num2} = {result}")
elif operator == "/":
    if num2 != 0: # nested if statement to check if the second number is not zero to avoid division by zero error
        result = num1 / num2
        print(f"{num1} / {num2} = {result}")
    else:
        print("Error: Division by zero is not allowed.")
else:
    print("Error: Invalid operator. Please use +, -, *, or /.")

