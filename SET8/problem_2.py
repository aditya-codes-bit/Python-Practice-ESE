from tkinter import *

root = Tk()
root.title("Addition")
root.geometry("300x250")

def add():
    a = int(e1.get())
    b = int(e2.get())
    result.config(text="Sum = " + str(a + b))

Label(root, text="Enter First Number").pack(pady=5)
e1 = Entry(root)
e1.pack()

Label(root, text="Enter Second Number").pack(pady=5)
e2 = Entry(root)
e2.pack()

Button(root, text="Add", command=add).pack(pady=15)

result = Label(root, text="", font=("Arial", 14))
result.pack()

root.mainloop()