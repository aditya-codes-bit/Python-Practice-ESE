#Write a Python program to demonstrate local and global variables using functions.4

x = 10

def show():
    x = 5
    print("Local =", x)

show()
print("Global =", x)