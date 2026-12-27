#Write a Python program Create a Tkinter window with a label displaying "Welcome to Python Programming".

import tkinter as tk

root = tk.Tk()
root.title("Welcome")
lable = tk.Label(root, text="Welcome To The Proramming Language")
lable.pack(padx=30, pady=25)
root.mainloop()