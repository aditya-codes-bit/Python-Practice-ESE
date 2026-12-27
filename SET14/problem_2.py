#Write a Python program to read a text file and display its contents line by line using the with statement.

with open ("practice.txt", "w") as file:
    file.write("I am the Best\nI can not give up\nGoku didn't give up as well")

with open("practice.txt", "r") as f:
    for line in f:
        print(line, end="")