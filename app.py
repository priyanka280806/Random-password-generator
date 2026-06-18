import random
import string
import tkinter as tk
from tkinter import messagebox

def generate_password():
    length = length_entry.get()

    if not length.isdigit():
        messagebox.showerror("Error", "Enter a valid number")
        return

    length = int(length)

    if length <= 0:
        messagebox.showerror("Error", "Length must be greater than 0")
        return

    characters = ""

    if var_upper.get():
        characters += string.ascii_uppercase

    if var_lower.get():
        characters += string.ascii_lowercase

    if var_digits.get():
        characters += string.digits

    if var_symbols.get():
        characters += string.punctuation

    if not characters:
        messagebox.showerror("Error", "Select at least one character type")
        return

    password = ''.join(random.choice(characters) for _ in range(length))

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

def copy_password():
    password = password_entry.get()

    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        root.update()
        messagebox.showinfo("Copied", "Password copied to clipboard")

root = tk.Tk()
root.title("Random Password Generator")
root.geometry("400x350")
root.resizable(False, False)

title = tk.Label(root, text="Random Password Generator", font=("Arial", 16, "bold"))
title.pack(pady=10)

length_label = tk.Label(root, text="Password Length:")
length_label.pack()

length_entry = tk.Entry(root)
length_entry.pack(pady=5)

var_upper = tk.BooleanVar(value=True)
var_lower = tk.BooleanVar(value=True)
var_digits = tk.BooleanVar(value=True)
var_symbols = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Include Uppercase Letters", variable=var_upper).pack(anchor='w', padx=40)
tk.Checkbutton(root, text="Include Lowercase Letters", variable=var_lower).pack(anchor='w', padx=40)
tk.Checkbutton(root, text="Include Numbers", variable=var_digits).pack(anchor='w', padx=40)
tk.Checkbutton(root, text="Include Symbols", variable=var_symbols).pack(anchor='w', padx=40)

generate_btn = tk.Button(root, text="Generate Password", command=generate_password)
generate_btn.pack(pady=15)

password_entry = tk.Entry(root, width=35, font=("Arial", 12))
password_entry.pack(pady=10)

copy_btn = tk.Button(root, text="Copy Password", command=copy_password)
copy_btn.pack()

root.mainloop()