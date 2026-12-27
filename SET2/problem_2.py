#Write a Python program to count the number of lines and words in a text file.

with open ("practice.txt", "w") as file:
    file.write("Hii My Name Is Aditya\nHope You Are Doing Great!")

with open ("practice.txt", "r") as f:
    lines = 0
    words = 0
    for line in f:
        lines = lines + 1
        words = words + len(line.split())

print(f"The Number Os Lines Are: {lines}\nThe Number Of Words Are:{words}")