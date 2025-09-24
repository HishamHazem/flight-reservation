import tkinter as tk
from tkinter import messagebox
import database

def booking_page(root, home_page):
    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="Book a Flight", font=("Arial", 22)).pack(pady=20)

    labels = ["Name", "Flight Number", "Departure", "Destination", "Date", "Seat Number"]
    entries = {}

    for label in labels:
        tk.Label(root, text=label).pack()
        entry = tk.Entry(root)
        entry.pack()
        entries[label] = entry

    def save_booking():
        database.insert_reservation(
            entries["Name"].get(),
            entries["Flight Number"].get(),
            entries["Departure"].get(),
            entries["Destination"].get(),
            entries["Date"].get(),
            entries["Seat Number"].get()
        )
        messagebox.showinfo("Success", "Booking Saved!")
        home_page()

    tk.Button(root, text="Save", fg="#2bff00", bg="#000000", font='bold',
              command=save_booking).pack(pady=10)
    tk.Button(root, text="Back", fg="#ffffff", bg="#000000", font='bold',
              command=home_page).pack()