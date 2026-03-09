import tkinter as tk
from tkinter import messagebox
import sqlite3


def insert_data():
    if validate_data():
        connection = sqlite3.connect("vbilokha.db")
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO users16 (first_name, last_name, email, phone, profile_picture)
            VALUES (?, ?, ?, ?, ?)
        """, (
            entries["Eesnimi"].get(),
            entries["Perenimi"].get(),
            entries["Email"].get(),
            entries["Telefon"].get(),
            entries["Pilt"].get()
        ))

        connection.commit()
        connection.close()

        messagebox.showinfo("Edu", "Andmed sisestati edukalt!")


def validate_data():
    enimi = entries["Eesnimi"].get()
    pnimi = entries["Perenimi"].get()
    email = entries["Email"].get()
    tel = entries["Telefon"].get()
    pilt = entries["Pilt"].get()

    if not enimi:
        messagebox.showerror("Viga", "Eesnimi on kohustuslik!")
        return False
    if not pnimi:
        messagebox.showerror("Viga", "Perenimi on kohustuslik!")
        return False
    if not email:
        messagebox.showerror("Viga", "Email on kohustuslik!")
        return False
    if not tel:
        messagebox.showerror("Viga", "Telefon on kohustuslik!")
        return False
    if not pilt:
        messagebox.showerror("Viga", "Pilt on kohustuslik!")
        return False

    return True


root = tk.Tk()
root.title("Kasutaja andmete sisestamine")

labels = ["Eesnimi", "Perenimi", "Email", "Telefon", "Pilt"]
entries = {}

for i, label in enumerate(labels):
    tk.Label(root, text=label).grid(row=i, column=0, padx=10, pady=5)
    entry = tk.Entry(root, width=40)
    entry.grid(row=i, column=1, padx=10, pady=5)
    entries[label] = entry


submit_button = tk.Button(root, text="Sisesta kasutaja", command=insert_data)
submit_button.grid(row=len(labels), column=0, columnspan=2, pady=20)

root.mainloop()