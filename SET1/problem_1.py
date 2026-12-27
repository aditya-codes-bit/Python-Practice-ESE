#Write a Python function to check whether a given number is even or odd.

def check(a):
    if a%2 == 0:
        print("The Number Is Even.")
    else:
        print('The Number Is Not Even.')
    return 0

a = int(input("Enter The Number:"))

check(a)