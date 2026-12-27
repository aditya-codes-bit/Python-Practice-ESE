#Write a Python program to search for a particular word in a sentence and count the number of occurrences of that word.

s = input("Enter a sentence: ")
w = input("Enter a word: ")

count = s.split().count(w)

print("Number of occurrences =", count)