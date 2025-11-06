from tkinter import *

root = Tk()
root.title("My First Window")
root.geometry("500x500")

label = Label(root, text="Hello, Tkinter! Welcome to Python World", font=("Arial", 16))
label.pack(pady=50)

root.mainloop()
