#Write a Python program to append new student details to an existing text file and display the updated contents.

roll = input("Enter roll number: ")
name = input("Enter name: ")
marks = input("Enter marks: ")

with open("students.txt", "a") as f:
    f.write(roll + " " + name + " " + marks + "\n")

with open("students.txt", "r") as f:
    print(f.read())