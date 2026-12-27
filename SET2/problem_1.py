#Write a Python program to calculate the factorial of a given number using a function.

def factorial(a):
    result = 1
    for i in range (1, a+1):
        result = result * i
    return result

a = int(input("Enter Your Number:"))

if a < 0:
    print("Please Enter Valid Number!")
else:
    print(f"The Factorial Is:{factorial(a)}")