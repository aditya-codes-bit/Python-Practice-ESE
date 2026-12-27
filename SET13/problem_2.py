#Write a Python program to demonstrate the else clause in a for loop by searching for an element in a list.

numbers = [10, 20, 30, 40, 50]
target = int(input("Enter the element: "))

for value in numbers:
    if value == target:
        print("Element found")
        break
else:
    print("Element not found")