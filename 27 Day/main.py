from tkinter import *

window = Tk()
window.title("My First GUI Program")
window.minsize(width=500, height=300)

# Label
my_label = Label(text="I am a Label", font=("Arial", 15, "bold"))
my_label.grid(column=0, row=0)

# Entry
entry = Entry(width=10)
entry.grid(column=0, row=0)

# Button
def button_clicked():
    new_text = entry.get()
    my_label.config(text=new_text)

button = Button(text="Click Me", command=button_clicked)
button.grid(column=2, row=0)

window.mainloop()