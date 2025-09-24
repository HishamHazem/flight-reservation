import tkinter as tk
import database
from booking import booking_page
from reservations import reservations_page

# إنشاء الاتصال بقاعدة البيانات
database.connect_db()

# إنشاء النافذة الرئيسية
root = tk.Tk()
root.title("Flight Reservation System")
root.geometry("700x500")

# دالة لمسح الصفحة
def clear_frame():
    for widget in root.winfo_children():
        widget.destroy()

# الصفحة الرئيسية
def home_page():
    clear_frame()
    tk.Label(root, text="Home Page", font=("Arial", 22)).pack(pady=20)

    tk.Button(
        root, text="Book Flight", command=lambda: booking_page(root, home_page),
        fg="#ff5100", bg="#000000", font="bold 20", width=20, height=2
    ).pack(pady=10)

    tk.Button(
        root, text="View Reservations", command=lambda: reservations_page(root, home_page),
        fg="#ff5100", bg="#0B003F", font='bold 20', width=20, height=2
    ).pack(pady=10)

# أول صفحة
home_page()
root.mainloop()