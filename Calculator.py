def add (a, b):
    c=a+b
    return c
# This function subtracts two numbers
def subtract(a, b):
    return a - b
# This function multiplies two numbers
def multiplie(a, b):
    return a * b
# This function divides two numbers
def divide(a, b):
    return a / b

num1 = int(input("Enter number 1 : "))
num2 = int(input("Enter number 2 : "))

print("Sum: ", add(num1, num2))
print("Difference: ", subtract(num1, num2))
print("Product: ", multiplie(num1, num2))
print("Quotient: ", divide(num1, num2))
