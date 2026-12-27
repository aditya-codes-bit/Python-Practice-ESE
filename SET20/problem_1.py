#Write a Python program to read a text file and count the number of characters.

with open ("practice.txt", "w") as file:
    file.write("Hii My Name Is Aditya\nHope You Are Doing Great!")

with open("practice.txt", "r") as f:
    data = f.read()

print("Characters =", len(data))