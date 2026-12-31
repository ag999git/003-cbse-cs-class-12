# Idea 4: Clinic appointments, a start

*Chapter 15 · Section 15.3 · Idea 4 of Table 15.3 (for a doctor's clinic; Chapters 11, 13). Steps 1 and 2 of its plan on [Twelve ideas](../twelve-ideas.md#4-clinic-appointments) are written and run here; every other part is yours. Every output was made by running the program with Python 3.12 and MySQL 8.4.*

!!! warning "A start, not a project"
    This page solves only the first two steps, so that you see how a project begins. The marks are for your own work (section 15.1): change the idea for a real user you have met, write every other step yourself, and say in the report (heading 8, Sources) that you started from this page.

**Downloads.** [clinic_appointments_start.py](../../../assets/project/ideas/04-clinic-appointments/clinic_appointments_start.py){ download="clinic_appointments_start.py" }, [clinic.sql](../../../assets/project/ideas/04-clinic-appointments/clinic.sql){ download="clinic.sql" }. Run `clinic.sql` in MySQL first (`SOURCE clinic.sql;` at the `mysql>` prompt, or paste it), and put your own password in place of `your_password` in the program.

## Step 1

`day_list()` is one `SELECT ... WHERE ADate = %s ORDER BY Slot`, and a loop over `fetchall()`.

## Step 2

`book()` asks MySQL first whether the date and slot are taken; only a free slot is inserted, with the next appointment number, and `commit()` keeps it.

## The start program

Steps 1 and 2 in full, with the menu. The choices not written yet say so.

```python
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
```

## A run

What was typed is shown after each prompt, as on the screen.

```text
1 Book  2 Cancel  3 List of a day  4 Exit
Choice: 3
Date (YYYY-MM-DD): 2027-01-04
10:00 Kiran 9000000301
10:15 Lata 9000000302
1 Book  2 Cancel  3 List of a day  4 Exit
Choice: 1
Date (YYYY-MM-DD): 2027-01-04
Time (HH:MM): 10:15
That slot is taken
1 Book  2 Cancel  3 List of a day  4 Exit
Choice: 1
Date (YYYY-MM-DD): 2027-01-04
Time (HH:MM): 10:30
Patient: Meera
Phone: 9000000303
Booked: appointment 3
1 Book  2 Cancel  3 List of a day  4 Exit
Choice: 3
Date (YYYY-MM-DD): 2027-01-04
10:00 Kiran 9000000301
10:15 Lata 9000000302
10:30 Meera 9000000303
1 Book  2 Cancel  3 List of a day  4 Exit
Choice: 4
```

After the run, `SELECT * FROM APPOINTMENT;` gives:

```text
+--------+---------+------------+------------+-------+
| ApptNo | Patient | Phone      | ADate      | Slot  |
+--------+---------+------------+------------+-------+
|      1 | Kiran   | 9000000301 | 2027-01-04 | 10:00 |
|      2 | Lata    | 9000000302 | 2027-01-04 | 10:15 |
|      3 | Meera   | 9000000303 | 2027-01-04 | 10:30 |
+--------+---------+------------+------------+-------+
```

## The flowchart of `book()`

Drawn from the program above, one box for each step, and walked box by box with the tests of the table below: it prints what `book()` prints and leaves the same tables. The orange path is the first test.

![Flowchart of book()](../../../assets/images/ch15/c15-idea-04.png){ width="560" }

## The test table

Rows 1 to 5 test the start; each was run on its own from the data of the start. Run them yourself and fill in the last column; then add a row for each step you write, before you write the next one (section 15.2).

| | Test | Typed | Expected | Got |
|---|---|---|---|---|
| 1 | List of 2027-01-04 | `3 · 2027-01-04 · 4` | Kiran, then Lata | |
| 2 | List of 2027-01-05 | `3 · 2027-01-05 · 4` | `No appointments on 2027-01-05` | |
| 3 | Book 2027-01-04 10:00 | `1 · 2027-01-04 · 10:00 · 4` | `That slot is taken`; no row added | |
| 4 | Book 2027-01-04 10:30 | `1 · 2027-01-04 · 10:30 · Meera · 9000000303 · 4` | `Booked: appointment 3`; a third row | |
| 5 | Choice `2` | `2 · 4` | `Not written yet`: your Step 3 | |
| 6 | *Your Step 3* | | | |
| 7 | *Your Step 3* | | | |
| 8 | *Your Step 4* | | | |

## What is left for you

**The rest of the menu.** The whole menu of the plan is 1 Book · 2 Cancel · 3 The list of one day · 4 Exit. Not written yet: *2 Cancel*.

**Make it yours.** A message when a day is full, and the first free slot.

Then write the report under the eight headings of section 15.4, and keep the test table with it.

---

**© Anurag Gupta. Not to be reproduced without permission.** From the online companion of *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.3.
