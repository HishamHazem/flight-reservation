import tkinter as tk
from tkinter import messagebox
import database

def edit_reservation_page(root, reservation, reservations_page, home_page):
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="Edit Reservation", font=("Arial", 22)).pack(pady=20)

    labels = ["Name", "Flight Number", "Departure", "Destination", "Date", "Seat Number"]
    entries = {}

    for i, label in enumerate(labels):
        tk.Label(root, text=label).pack()
        entry = tk.Entry(root)
        entry.insert(0, reservation[i+1])
        entry.pack()
        entries[label] = entry

    def update_booking():
        database.update_reservation(
            reservation[0],
            entries["Name"].get(),
            entries["Flight Number"].get(),
            entries["Departure"].get(),
            entries["Destination"].get(),
            entries["Date"].get(),
            entries["Seat Number"].get()
        )
        messagebox.showinfo("Updated", "Reservation updated!")
        reservations_page(root, home_page)

    tk.Button(root, text="Update", fg="#ff5100", bg="#000000", font='bold',
              command=update_booking).pack(pady=10)
    tk.Button(root, text="Back", fg="#ff5100", bg="#000000", font='bold',
              command=lambda: reservations_page(root, home_page)).pack()