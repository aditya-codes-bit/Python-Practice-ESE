#Write a Python function to check whether a given number is prime or not.

def prime(n):
    if n < 2:
        print("Not Prime")
        return

    for i in range(2, n):
        if n % i == 0:
            print("Not Prime")
            return

    print("Prime")

n = int(input("Enter a number: "))
prime(n)