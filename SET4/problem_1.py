#Write a Python function to calculate the sum and average of three numbers.

def cal(a,b,c):
    print(f"The Sum of these 3 numbers are: {a+b+c}")
    print(f"The Average Os These 3 numbers are: {(a+b+c)/3}")

a = float(input("Enter The first number:"))
b = float(input("Enter The second number:"))
c = float(input("Enter The third number:"))

cal(a,b,c)