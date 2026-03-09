import tkinter as tk
from tkinter import messagebox
import sqlite3


def insert_data():
    if validate_data():
        connection = sqlite3.connect("vbilokha.db")
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO books (title, author, genre)
            VALUES (?, ?, ?)
        """, (
            entries["Pealkiri"].get(),
            entries["Autor"].get(),
            entries["Žanr"].get()
        ))

        connection.commit()
        connection.close()

        messagebox.showinfo("Edu", "Andmed sisestati edukalt!")


def validate_data():
    pealkiri = entries["Pealkiri"].get()
    autor = entries["Autor"].get()
    zanr = entries["Žanr"].get()

    if not pealkiri:
        messagebox.showerror("Viga", "Pealkiri on kohustuslik!")
        return False
    if not autor:
        messagebox.showerror("Viga", "Autor on kohustuslik!")
        return False

    return True


root = tk.Tk()
root.title("Raamatu andmete sisestamine")

labels = ["Pealkiri", "Autor", "Žanr"]
entries = {}

for i, label in enumerate(labels):
    tk.Label(root, text=label).grid(row=i, column=0, padx=10, pady=5)
    entry = tk.Entry(root, width=40)
    entry.grid(row=i, column=1, padx=10, pady=5)
    entries[label] = entry


submit_button = tk.Button(root, text="Sisesta raamat", command=insert_data)
submit_button.grid(row=len(labels), column=0, columnspan=2, pady=20)

root.mainloop()
