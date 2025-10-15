from tkinter import *
import random
import string
import json



# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password():
    if text_password.get():
        text_password.delete(0, END)

    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation
    all_characters = letters + numbers + symbols
    password = ''.join(random.choice(all_characters) for _ in range(15))
    text_password.insert(0, password)



# ---------------------------- MOSTRAR / OCULTAR ------------------------------- #
def toggle_password_visibility(entry):
    if entry.cget("show") == "":
        entry.config(show="●")
    else:
        entry.config(show="")


# ---------------------------- SAVE PASSWORD ------------------------------- #

def save_password():
    website = text_website.get()
    email = text_email.get()
    password = text_password.get()
    new_data = {
        website: {
            "email": email,
            "password": password,
        }
    }
    
    with open("passwords.json", "r") as f:
        #Reading old date
        data = json.load(f)
        #json.dump(new_data, f, indent=4)
        data.update(new_data)
        #savin updated data 
        json.dump(data, f, indent=4)
        
        text_website.delete(0, END)
        text_email.delete(0, END)
        text_password.delete(0, END)

# ---------------------------- COPY PASSWORD ------------------------------- #

def copy_password():
    password = text_password.get()
    if password:
        window.clipboard_clear()
        window.clipboard_append(password)


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

# Logo
canvas = Canvas(width=200, height=200)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=1)

# Labels
label_website = Label(text="Website:")
label_website.grid(row=1, column=0)

label_email = Label(text="Email/Username:")
label_email.grid(row=2, column=0)

label_password = Label(text="Password:")
label_password.grid(row=3, column=0)

# Entradas
text_website = Entry(width=35)
text_website.grid(row=1, column=1, columnspan=2)  # ocupa duas colunas

text_email = Entry(width=35)
text_email.grid(row=2, column=1, columnspan=2)

text_password = Entry(width=21)
text_password.grid(row=3, column=1)

# Botões
button_generate_password = Button(text="Generate Password", command=generate_password)
button_generate_password.grid(row=3, column=2)  # fica ao lado do campo senha

button_mostrar_ocultar = Button(text="👁", command=lambda: toggle_password_visibility(text_password))
button_mostrar_ocultar.grid(row=3, column=4)

button_add = Button(text="Add", width=36, command=save_password)
button_add.grid(row=4, column=1, columnspan=2)  # ocupa duas colunas

button_copy = Button(text="Copy", command=copy_password)
button_copy.grid(row=3, column=3)  # fica ao lado do campo senha



window.mainloop()