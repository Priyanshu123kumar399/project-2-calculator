# python program to create a simple calculator

# 3 steps to build calculator program
# functions for operations
# user input
# print result

# function to add two numbers
def add(num1, num2):
    return num1 + num2

# function to subtract two numbers
def sub(num1, num2):
    return num1 - num2

# function to multiply two numbers
def multiply(num1, num2):
    return num1 * num2

# function to divide two numbers
def div(num1, num2):
    if num2 == 0:
        return "Error! Division by zero."
    return num1 / num2

# function to average two numbers
def avg(num1, num2):
    return (num1 + num2) / 2

# step 2: user input
print("Please select an operation:\n"
      "1. Addition\n"
      "2. Subtraction\n"
      "3. Multiplication\n"
      "4. Division\n"
      "5. Average\n")

select = input("Select an operation from 1, 2, 3, 4, 5: ")

number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))

# step 3: print the result
if select == "1":
    print(number1, "+", number2, "=", add(number1, number2))
        
elif select == "2":
    print(number1, "-", number2, "=", sub(number1, number2))
    
elif select == "3":
    print(number1, "*", number2, "=", multiply(number1, number2))
        
elif select == "4":
    print(number1, "/", number2, "=", div(number1, number2))
    
elif select == "5":
    print("(", number1, "+", number2, ")/2 =", avg(number1, number2))
    
else:
    print("Invalid operation! Please select again!")