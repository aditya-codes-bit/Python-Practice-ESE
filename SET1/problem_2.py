#Write a Python program to create a text file, write data into it and display its contents using the with statement.

with open ("textfile.txt", "w") as file:
    file.write("Hello! I am learing Python!\nI Love Python!")

with open ("textfile.txt", "r") as f:
    data = f.read()
    print(f"The Data In The file is:\n{data}")