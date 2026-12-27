#Write a Python program to calculate the sum of natural numbers from 1 to N using a while loop.

num = float(input("Enter The Number:"))
if num < 0:
    print("The Number is Negative Add positive Number")
else:
    total=0
    i=1
    while (i<=num):
        total += i
        i+=1
    print("Sum=",total)