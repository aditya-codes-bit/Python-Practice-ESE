#Write a Python program using Tkinter accept the user's name using an Entry widget and display "Hello, [Name]" when a button is clicked.
from tkinter import *

root = Tk()

def greet():
    name = entry.get()
    label.config(text="Hello, " + name)

entry = Entry(root)
entry.pack()

Button(root, text="Greet", command=greet).pack()

label = Label(root, text="")
label.pack()

root.mainloop()