#Write a Python program to display a welcome message using a Label widget.

from tkinter import *

root = Tk()
root.geometry("300x150")

Label(root, text="Welcome to Python Programming").pack(pady=50)

root.mainloop()