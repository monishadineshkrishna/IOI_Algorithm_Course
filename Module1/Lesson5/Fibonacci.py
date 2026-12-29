def fibonacci(n):
    num1 = 0
    num2 = 1
    if n <= 1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)
    
num = int(input("Enter your number: "))
for i in range(num):
    print(fibonacci(i))

