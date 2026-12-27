#Write a Python program to check whether a given year is a leap year or not.

year = int(input("Enter The Year:"))

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")