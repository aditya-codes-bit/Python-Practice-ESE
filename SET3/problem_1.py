#Write a Python program to find the largest of three numbers using if-elif-else statements.

num1 = float(input("Enter First Number:"))
num3 = float(input("Enter Third Number:"))
num2 = float(input("Enter Second Number:"))

if num1>=num2 and num1>=num3:
    print(f"{num1} is greater than {num2} and {num3}")
elif num2>=num1 and num2>=num3:
    print(f"{num2} is grater than {num1} and {num3}")
else:
    print(f"{num3} is greater than {num1} and {num2}")