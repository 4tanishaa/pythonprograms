from tkinter import *

def display_name():
    name = entry.get()
    label.config(text=f"Hello, {name}!")

root = Tk()
root.title("Entry Example")
root.geometry("500x500")

entry = Entry(root, width=25)
entry.pack(pady=10)

button = Button(root, text="Submit", command=display_name)
button.pack()

label = Label(root, text="")
label.pack(pady=10)

root.mainloop()
