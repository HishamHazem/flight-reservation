import tkinter as tk
from tkinter import ttk, messagebox
import database
from edit_reservation import edit_reservation_page

def reservations_page(root, home_page):
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="Reservations", font=("Arial", 22)).pack(pady=20)

    tree = ttk.Treeview(root, columns=("id","name","flight","from","to","date","seat"), show="headings")
    tree.pack(fill="both", expand=True)

    for col in ("id","name","flight","from","to","date","seat"):
        tree.heading(col, text=col.capitalize())

    rows = database.get_reservations()
    for row in rows:
        tree.insert("", "end", values=row)

    def edit_selected():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select a reservation to edit")
            return
        item = tree.item(selected[0])["values"]
        edit_reservation_page(root, item, reservations_page, home_page)

    def delete_selected():
        selected = tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Select a reservation to delete")
            return
        item = tree.item(selected[0])["values"]
        database.delete_reservation(item[0])
        messagebox.showinfo("Deleted", "Reservation deleted!")
        reservations_page(root, home_page)

    tk.Button(root, text="Edit", fg="#eaff00", bg="#000000", font='bold',
              command=edit_selected).pack(pady=5)
    tk.Button(root, text="Delete", fg="#ff0000", bg="#000000", font='bold',
              command=delete_selected).pack(pady=5)
    tk.Button(root, text="Back", fg="#00fbff", bg="#000000", font='bold',
              command=home_page).pack(pady=10)