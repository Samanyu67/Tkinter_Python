from tkinter import *

window = Tk()
window.title("Sample File")
window.geometry("300x300")

l1 = Label(text = "Hello", fg = 'white', bg = 'black')
b1 = Button(text = "Click", fg = 'red', bg = 'blue')
e1 = Entry(fg = 'yellow', bg = 'green', width = 100)
l1.pack()
b1.pack()
e1.pack()

f1 = Frame(master = window, relief=RAISED, borderwidth=10)
f1.pack()

l2 = Label(master=f1, text = "World")
l2.pack()

t1 = Text(fg = 'purple', bg = 'orange')
t1.pack()

window.mainloop()