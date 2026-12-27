#Write a Python program to print numbers from 1 to 20 and stop when 12 is encountered using the break statement.

for i in range(1, 21):
    if i == 12:
        break
    print(i, end=" ")
print()