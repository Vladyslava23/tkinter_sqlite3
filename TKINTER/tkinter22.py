import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3


def show_books(search=""):
    for row in tree.get_children():
        tree.delete(row)

    conn = sqlite3.connect("vbilokha.db")
    cursor = conn.cursor()

    if search == "":
        cursor.execute("SELECT book_id, title, author, genre FROM books")
    else:
        cursor.execute("""
            SELECT book_id, title, author, genre
            FROM books
            WHERE title LIKE ?
        """, ('%' + search + '%',))

    books = cursor.fetchall()
    conn.close()

    for book in books:
        tree.insert("", tk.END, values=book)


def search_book():
    word = search_entry.get()
    show_books(word)


def validate_data():
    if entry_title.get() == "":
        messagebox.showerror("Viga", "Pealkiri on kohustuslik!")
        return False
    if entry_author.get() == "":
        messagebox.showerror("Viga", "Autor on kohustuslik!")
        return False
    return True


def insert_book():
    if validate_data():
        try:
            conn = sqlite3.connect("vbilokha.db")
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO books (title, author, genre)
                VALUES (?, ?, ?)
            """, (
                entry_title.get(),
                entry_author.get(),
                entry_genre.get()
            ))

            conn.commit()
            conn.close()

            messagebox.showinfo("Edu", "Raamat lisati edukalt!")

            entry_title.delete(0, tk.END)
            entry_author.delete(0, tk.END)
            entry_genre.delete(0, tk.END)

            add_window.destroy()
            show_books(search_entry.get())

        except sqlite3.Error:
            messagebox.showerror("Viga", "Andmete lisamine ebaõnnestus!")


def open_add_window():
    global add_window, entry_title, entry_author, entry_genre

    add_window = tk.Toplevel(root)
    add_window.title("Lisa andmeid")
    add_window.geometry("300x180")

    tk.Label(add_window, text="Pealkiri").grid(row=0, column=0, padx=10, pady=10)
    entry_title = tk.Entry(add_window, width=25)
    entry_title.grid(row=0, column=1, padx=10, pady=10)

    tk.Label(add_window, text="Autor").grid(row=1, column=0, padx=10, pady=10)
    entry_author = tk.Entry(add_window, width=25)
    entry_author.grid(row=1, column=1, padx=10, pady=10)

    tk.Label(add_window, text="Žanr").grid(row=2, column=0, padx=10, pady=10)
    entry_genre = tk.Entry(add_window, width=25)
    entry_genre.grid(row=2, column=1, padx=10, pady=10)

    tk.Button(add_window, text="Lisa", command=insert_book).grid(row=3, column=1, pady=10)


def open_update_window():
    global update_window, update_id, update_title, update_author, update_genre

    selected = tree.selection()

    if not selected:
        messagebox.showerror("Viga", "Vali tabelist raamat!")
        return

    values = tree.item(selected[0], "values")

    update_window = tk.Toplevel(root)
    update_window.title("Muuda raamatu andmeid")
    update_window.geometry("320x200")

    update_id = values[0]

    tk.Label(update_window, text="Pealkiri").grid(row=0, column=0, padx=10, pady=10)
    update_title = tk.Entry(update_window, width=25)
    update_title.grid(row=0, column=1, padx=10, pady=10)
    update_title.insert(0, values[1])

    tk.Label(update_window, text="Autor").grid(row=1, column=0, padx=10, pady=10)
    update_author = tk.Entry(update_window, width=25)
    update_author.grid(row=1, column=1, padx=10, pady=10)
    update_author.insert(0, values[2])

    tk.Label(update_window, text="Žanr").grid(row=2, column=0, padx=10, pady=10)
    update_genre = tk.Entry(update_window, width=25)
    update_genre.grid(row=2, column=1, padx=10, pady=10)
    update_genre.insert(0, values[3])

    tk.Button(update_window, text="Salvesta", command=update_book).grid(row=3, column=1, pady=10)


def update_book():
    title = update_title.get()
    author = update_author.get()
    genre = update_genre.get()

    if title == "":
        messagebox.showerror("Viga", "Pealkiri on kohustuslik!")
        return
    if author == "":
        messagebox.showerror("Viga", "Autor on kohustuslik!")
        return

    try:
        conn = sqlite3.connect("vbilokha.db")
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE books
            SET title = ?, author = ?, genre = ?
            WHERE book_id = ?
        """, (title, author, genre, update_id))

        conn.commit()
        conn.close()

        messagebox.showinfo("Edu", "Andmed muudeti edukalt!")
        update_window.destroy()
        show_books(search_entry.get())

    except sqlite3.Error:
        messagebox.showerror("Viga", "Andmete muutmine ebaõnnestus!")


def delete_book():
    selected = tree.selection()

    if not selected:
        messagebox.showerror("Viga", "Vali tabelist raamat!")
        return

    values = tree.item(selected[0], "values")
    book_id = values[0]

    try:
        conn = sqlite3.connect("vbilokha.db")
        cursor = conn.cursor()

        cursor.execute("DELETE FROM books WHERE book_id = ?", (book_id,))

        conn.commit()
        conn.close()

        messagebox.showinfo("Edu", "Raamat kustutati edukalt!")
        show_books(search_entry.get())

    except sqlite3.Error:
        messagebox.showerror("Viga", "Kustutamine ebaõnnestus!")


root = tk.Tk()
root.title("Raamatud")
root.geometry("700x400")

top_frame = tk.Frame(root)
top_frame.pack(pady=10)

tk.Label(top_frame, text="Otsi raamatu pealkirja järgi:").pack(side=tk.LEFT, padx=5)
search_entry = tk.Entry(top_frame, width=25)
search_entry.pack(side=tk.LEFT, padx=5)

tk.Button(top_frame, text="Otsi", command=search_book).pack(side=tk.LEFT, padx=5)
tk.Button(top_frame, text="Lisa andmeid", command=open_add_window).pack(side=tk.LEFT, padx=5)
tk.Button(top_frame, text="Uuenda", command=open_update_window).pack(side=tk.LEFT, padx=5)
tk.Button(top_frame, text="Kustuta", command=delete_book).pack(side=tk.LEFT, padx=5)

table_frame = tk.Frame(root)
table_frame.pack(fill="both", expand=True)

scrollbar = tk.Scrollbar(table_frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

tree = ttk.Treeview(
    table_frame,
    columns=("book_id", "title", "author", "genre"),
    show="headings",
    yscrollcommand=scrollbar.set
)

tree.heading("book_id", text="ID")
tree.heading("title", text="Pealkiri")
tree.heading("author", text="Autor")
tree.heading("genre", text="Žanr")

tree.column("book_id", width=50)
tree.column("title", width=250)
tree.column("author", width=200)
tree.column("genre", width=150)

tree.pack(fill="both", expand=True)
scrollbar.config(command=tree.yview)

show_books()

root.mainloop()