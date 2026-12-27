#Write a Python program to append new student details to an existing text file and display the updated contents.

name = input("Enter Your Name:")
roll_number = input("Enter Your Roll Number:")
branch = input("Enter Your Branch")

with open("student.txt", "a+") as file:
    file.seek(0)
    file.write(f"{name} {roll_number} {branch}\n")
    file.seek(0)
    data = file.read()

print(data)