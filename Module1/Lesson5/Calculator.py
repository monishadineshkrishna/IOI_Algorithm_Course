def add(x,y):
    return x+y

def subtract(x,y):
    return x-y

def multiply(x,y):
    return x*y

def division(x,y):
    return x/y

user_input1 = int(input("Enter number 1: "))
user_input2 = int(input("Enter number 2: "))

print("Addition is ",add(user_input1,user_input2))
print("Subtraction is ",subtract(user_input1,user_input2))
print("Multiply is ",multiply(user_input1,user_input2))
print("Division is ",division(user_input1,user_input2))