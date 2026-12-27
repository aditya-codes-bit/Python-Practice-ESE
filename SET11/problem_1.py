#Write a Python program to create a simple calculator using if-elif-else statements.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/" and b == 0:
    print("Cannot divide by zero")
elif op == "/":
    print(a / b)
else:
    print("Invalid operator")