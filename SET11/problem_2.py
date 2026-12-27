#Write a Python program to read a text file and count the number of lines.
with open ("practice.txt", "a") as file:
    file.write("Hii My Name is Aditya Misal\nGood Morning Buddy!")

with open("practice.txt", "r") as f:
    lines = f.readlines()

print("Lines =", len(lines))