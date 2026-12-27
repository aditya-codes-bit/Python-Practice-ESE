#Write a Python program to read a text file and count the number of characters.

with open ("practice.txt", "a") as file:
    file.write("Hii My Name is Aditya Misal Hope You are doing really well!")

with open("practice.txt", "r") as f:
    data = f.read()

print("Characters =", len(data))