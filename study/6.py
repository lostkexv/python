# loops in python
# loops are used to execute a block of code multiple times
# the most common loops in python are:
# for loop: used to iterate over a sequence (list, tuple, string) or other iterable objects
# while loop: used to execute a block of code as long as a condition is true

for i in range(5): # this will iterate over the sequence of numbers from 0 to 4
    print(i) # this will print the value of i in each iteration

x = 0
while x < 10: # this will execute the block of code as long as the condition is true
    print(x) # this will print the value of x in each iteration
    x += 1 # this will increment the value of x by 1 in each iteration

# nested loops: a loop inside another loop
for i in range(3): # outer loop
    for j in range(3): # inner loop
        print(f"i: {i}, j: {j}") # this will print the value of i and j in each iteration of the inner loop

while x < 5: # outer loop
    y = 0
    while y < 5: # inner loop
        print(f"x: {x}, y: {y}") # this will print the value of x and y in each iteration of the inner loop
        y += 1 # this will increment the value of y by 1 in each iteration of the inner loop
    x += 1 # this will increment the value of x by 1 in each iteration of the outer loop

name = "faye"
for letter in name: # this will iterate over each character in the string
    print(letter) # this will print each character in the string in each iteration

# to run the program until the user wants to exit, we can use a while loop with a condition that checks for user input
while True: # this will run the loop indefinitely until the user decides to exit
    user_input = input("Enter 'exit' to quit the program: ")
    if user_input.lower() == "exit": # this will check if the user input is 'exit' (case insensitive) lower() method is used to convert the user input to lowercase so that it can be compared with 'exit' in a case insensitive manner
        print("Exiting the program...")
        break # this will exit the loop and end the program
    else:
        print(f"You entered: {user_input}") # this will print the user input if it is not 'exit'
        continue # this will continue the loop and ask for user input again
