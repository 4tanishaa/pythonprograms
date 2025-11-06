from tkinter import *

def show_message():
    label.config(text="Button Clicked!")

root = Tk()
root.title("Button Example")
root.geometry("500x500")

label = Label(root, text="Click the button")
label.pack(pady=30)

button = Button(root, text="Click Me", command=show_message)
button.pack()

root.mainloop()
