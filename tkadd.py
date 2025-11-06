from tkinter import *

def add_numbers():
    result = int(num1.get()) + int(num2.get())
    output.config(text=f"Result: {result}")

root = Tk()
root.title("Simple Calculator")
root.geometry("500x500")

Label(root, text="Enter first number").pack()
num1 = Entry(root)
num1.pack()

Label(root, text="Enter second number").pack()
num2 = Entry(root)
num2.pack()

Button(root, text="Add", command=add_numbers).pack(pady=5)

output = Label(root, text="")
output.pack()

root.mainloop()
