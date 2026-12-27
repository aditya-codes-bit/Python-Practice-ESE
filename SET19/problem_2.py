#Write a Python program to search for a given word in a text file.

with open ("practice.txt", "w") as file:
    file.write("Hii My Name Is Aditya\nHope You Are Doing Great!")

with open("practice.txt", "r") as f:
    data = f.read()

word = input("Enter word to search: ")

if word in data.split():
    print("Word found")
else:
    print("Word not found")