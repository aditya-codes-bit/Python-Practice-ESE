#Write a Python program using Tkinter to accept two numbers and display their multiplication when the Multiplication button is clicked.

from tkinter import *

root = Tk()
root.title("Multiplication")
root.geometry("300x250")

def multiply():
    a = int(e1.get())
    b = int(e2.get())
    result.config(text="Result = " + str(a * b))

Label(root, text="Enter First Number").pack(pady=5)
e1 = Entry(root)
e1.pack()

Label(root, text="Enter Second Number").pack(pady=5)
e2 = Entry(root)
e2.pack()

Button(root, text="Multiplication", command=multiply).pack(pady=15)

result = Label(root, text="")
result.pack()

root.mainloop()