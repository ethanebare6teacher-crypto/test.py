def add():
    return number + print(input("Enter a number to add: "))
number = print(input("Enter a number: "))
def subtract():
    return number - input("Enter a number to subtract: ")
def multiply():    
    return number * input("Enter a number to multiply: ")
def divide():   
    return number / input("Enter a number to divide: ")
print("The result of addition is: " + str(add()))
print("The result of subtraction is: " + str(subtract()))
print("The result of multiplication is: " + str(multiply()))
print("The result of division is: " + str(divide()))

try:
    pass
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

    print("int("input(" Which operation would you like to perform (1 for addition, 2 for subtraction, 3 for multiplication, 4 for division"):)")