import sqlite3

def connect_db():
    conn = sqlite3.connect("flights.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            flight_number TEXT,
            departure TEXT,
            destination TEXT,
            date TEXT,
            seat_number TEXT
        )
    """)
    conn.commit()
    conn.close()

def insert_reservation(name, flight_number, departure, destination, date, seat_number):
    conn = sqlite3.connect("flights.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number) VALUES (?,?,?,?,?,?)",
                (name, flight_number, departure, destination, date, seat_number))
    conn.commit()
    conn.close()

def get_reservations():
    conn = sqlite3.connect("flights.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM reservations")
    rows = cur.fetchall()
    conn.close()
    return rows

def update_reservation(id, name, flight_number, departure, destination, date, seat_number):
    conn = sqlite3.connect("flights.db")
    cur = conn.cursor()
    cur.execute("UPDATE reservations SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=? WHERE id=?",
                (name, flight_number, departure, destination, date, seat_number, id))
    conn.commit()
    conn.close()

def delete_reservation(id):
    conn = sqlite3.connect("flights.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM reservations WHERE id=?", (id,))
    conn.commit()
    conn.close()