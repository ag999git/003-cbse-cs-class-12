# Clinic appointments: a start for the project (section 15.3)
# Steps 1 and 2 of the plan are done; the rest is your own work.
# The table APPOINTMENT of the database clinic: run clinic.sql
# in MySQL first. One row for each appointment.
import mysql.connector

# ---- Step 1: the list of one day
def day_list():
    """The appointments of one day, in the order of time."""
    day = input("Date (YYYY-MM-DD): ")
    cur = con.cursor()
    cur.execute("SELECT Slot, Patient, Phone FROM APPOINTMENT"
                " WHERE ADate = %s ORDER BY Slot", (day,))
    rows = cur.fetchall()
    if len(rows) == 0:
        print("No appointments on", day)
    for slot, patient, phone in rows:
        print(slot, patient, phone)

# ---- Step 2: book a slot, never the same slot twice
def book():
    """Look for the date and slot first; book only if free."""
    day = input("Date (YYYY-MM-DD): ")
    slot = input("Time (HH:MM): ")
    cur = con.cursor()
    cur.execute("SELECT ApptNo FROM APPOINTMENT"
                " WHERE ADate = %s AND Slot = %s", (day, slot))
    taken = cur.fetchone()              # None: the slot is free
    if taken is not None:
        print("That slot is taken")
    else:
        patient = input("Patient: ")
        phone = input("Phone: ")
        cur.execute("SELECT MAX(ApptNo) FROM APPOINTMENT")
        last = cur.fetchone()[0]        # None: no row yet
        number = 1 if last is None else last + 1
        cur.execute("INSERT INTO APPOINTMENT VALUES"
                    " (%s, %s, %s, %s, %s)",
                    (number, patient, phone, day, slot))
        con.commit()                    # keep the new row
        print("Booked: appointment", number)

con = mysql.connector.connect(host="localhost", user="root",
                              password="your_password",
                              database="clinic")
# ---- the menu: choice 2 is yours to write
while True:
    print("1 Book  2 Cancel  3 List of a day  4 Exit")
    choice = input("Choice: ")
    if choice == "1":
        book()
    elif choice == "3":
        day_list()
    elif choice == "2":
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 1 to 4")
con.close()
