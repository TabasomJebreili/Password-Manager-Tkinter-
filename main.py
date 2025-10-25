from tkinter import *
from tkinter import messagebox
from random import randint, shuffle, choice
import pyperclip
import json


def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    char_list = [choice(letters) for letter in range(randint(8, 10))]
    num_list = [choice(numbers)for number in range(randint(2, 4))]
    symbol_list = [choice(symbols) for symbol in range(randint(2, 4))]

    password_list = char_list + num_list + symbol_list
    shuffle(password_list)

    final_password = "".join(password_list)

    password_entry.insert(0, final_password)
    pyperclip.copy(final_password)


def save():
    website = website_entry.get()
    email = email_entry.get()
    my_pass = password_entry.get()
    new_data = {
        website.lower(): {
            "email": email,
            "password": my_pass,
        }
    }
    if len(website) < 1 or len(email) < 1 or len(my_pass) < 1:
        messagebox.showinfo(title="Oops", message="Please don't leave any fields empty!")
    else:
        try:
            with open("data.json", "r") as my_passwords:
                data = json.load(my_passwords)
        except FileNotFoundError:
            with open("data.json", "w") as my_passwords:
                json.dump(new_data, my_passwords, indent=4)
        else:
            data.update(new_data)
            with open("data.json", "w") as my_passwords:
                json.dump(data, my_passwords, indent=4)
        finally:
            website_entry.delete(0, END)
            password_entry.delete(0, END)


def search():
    search_for = website_entry.get()

    try:
        with open("data.json", "r") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showerror(title="Error", message="File does not exist!")
    else:
        if search_for in data:
            password = data[search_for]["password"]
            email = data[search_for]["email"]
            messagebox.showinfo(title=search_for, message=f"Email: {email}\nPassword: {password}")
        else:
            messagebox.showerror(title="Error", message=f"No details for {search_for} exist!")


window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(width=200, height=200)
my_logo = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=my_logo)
canvas.grid(row=0, column=1)

website_label = Label(text="Website")
website_label.grid(row=1, column=0)

email_label = Label(text="Email/Username")
email_label.grid(row=2, column=0)

password_label = Label(text="Password")
password_label.grid(row=3, column=0)

search_frame = Frame(window)
search_frame.grid(row=1, column=1, columnspan=2)

website_entry = Entry(search_frame, width=22)
website_entry.focus()
website_entry.grid(row=0, column=0)

search_button = Button(search_frame, text="Search", width=14, command=search)
search_button.grid(row=0, column=1)

email_entry = Entry(width=40)
email_entry.insert(END, "email@yahoo.com")
email_entry.grid(row=2, column=1, columnspan=2)

password_frame = Frame(window)  # Create a frame to hold password entry and button
password_frame.grid(row=3, column=1, columnspan=2)

password_entry = Entry(password_frame, width=22)
password_entry.grid(row=0, column=0)

generator_button = Button(password_frame, text="Generate Password", width=14, command=generate_password)
generator_button.grid(row=0, column=1)

add_button = Button(text="Add", width=34, command=save)
add_button.grid(row=4, column=1, columnspan=2)

window.mainloop()