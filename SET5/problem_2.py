#Write a Python program to search for a given word in a text file.

with open("practicefile.txt", "w") as file:
    file.write("Hi My I Love To Write Code In Python!\nI still have to learn more.")

with open("practicefile.txt", "r") as f:
    data = f.read()

    word = input("Enter The Word:")
    if word in data.split():
        print(f"The Word {word} is there in the file.")
    else:
        print(f"The word {word} id not there in the file.")