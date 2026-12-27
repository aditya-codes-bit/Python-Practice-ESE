#Write a Python program to display the multiplication table of a given number using a for loop.

num = int(input("Enter The Number:"))
print(f"The Multiplication Table of {num} is:")
for i in range(1, 11):
    print(f"{num} X {i} = {num*i}")