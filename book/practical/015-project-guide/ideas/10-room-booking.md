# Idea 10: Room booking, a start

*Chapter 15 · Section 15.3 · Idea 10 of Table 15.3 (for a guest house; Chapters 12, 13). Steps 1 and 2 of its plan on [Twelve ideas](../twelve-ideas.md#10-room-booking) are written and run here; every other part is yours. Every output was made by running the program with Python 3.12 and MySQL 8.4.*

!!! warning "A start, not a project"
    This page solves only the first two steps, so that you see how a project begins. The marks are for your own work (section 15.1): change the idea for a real user you have met, write every other step yourself, and say in the report (heading 8, Sources) that you started from this page.

**Downloads.** [room_booking_start.py](../../../assets/project/ideas/10-room-booking/room_booking_start.py){ download="room_booking_start.py" }, [guesthouse.sql](../../../assets/project/ideas/10-room-booking/guesthouse.sql){ download="guesthouse.sql" }. Run `guesthouse.sql` in MySQL first (`SOURCE guesthouse.sql;` at the `mysql>` prompt, or paste it), and put your own password in place of `your_password` in the program.

## Step 1

Step 1 is in MySQL: run `guesthouse.sql` (the database, both tables and their rows), then try the equi-join of the booked rooms of a day (Chapter 12) at the `mysql>` prompt.

```sql
SELECT ROOM.RoomNo, Kind, Guest
FROM ROOM, BOOKING
WHERE ROOM.RoomNo = BOOKING.RoomNo
  AND BDate = '2027-01-15';
```

```text
+--------+--------+-------+
| RoomNo | Kind   | Guest |
+--------+--------+-------+
|    102 | Double | Farah |
+--------+--------+-------+
```

## Step 2

`free_rooms(day)` reads every room, then the rooms booked that day by the same join, and prints the rooms that are not in the list of booked ones.

## The start program

Steps 1 and 2 in full, with the menu. The choices not written yet say so.

```python
# Room booking: a start for the project (section 15.3)
# Steps 1 and 2 of the plan are done; the rest is your own work.
# The tables ROOM and BOOKING of the database guesthouse: run
# guesthouse.sql in MySQL first.
import mysql.connector

# ---- Step 1 is in MySQL: the join of the booked rooms of a day
# ---- Step 2: the rooms that are free on a day
def free_rooms(day):
    """All the rooms, less the ones booked on that day."""
    cur = con.cursor()
    cur.execute("SELECT RoomNo, Kind, Rate FROM ROOM"
                " ORDER BY RoomNo")
    rooms = cur.fetchall()
    cur.execute("SELECT ROOM.RoomNo FROM ROOM, BOOKING"
                " WHERE ROOM.RoomNo = BOOKING.RoomNo"
                " AND BDate = %s", (day,))
    booked = []
    for row in cur.fetchall():
        booked.append(row[0])
    for room in rooms:
        if room[0] not in booked:
            print(room[0], room[1], room[2])

con = mysql.connector.connect(host="localhost", user="root",
                              password="your_password",
                              database="guesthouse")
# ---- the menu: choices 1 and 3 are yours to write
while True:
    print("1 Book a room  2 Free rooms of a day  3 Bookings"
          " of a guest  4 Exit")
    choice = input("Choice: ")
    if choice == "2":
        day = input("Date (YYYY-MM-DD): ")
        free_rooms(day)
    elif choice in ("1", "3"):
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
1 Book a room  2 Free rooms of a day  3 Bookings of a guest  4 Exit
Choice: 2
Date (YYYY-MM-DD): 2027-01-15
101 Single 1800
103 Double 2600
1 Book a room  2 Free rooms of a day  3 Bookings of a guest  4 Exit
Choice: 2
Date (YYYY-MM-DD): 2027-01-16
101 Single 1800
102 Double 2600
103 Double 2600
1 Book a room  2 Free rooms of a day  3 Bookings of a guest  4 Exit
Choice: 1
Not written yet: this part is yours
1 Book a room  2 Free rooms of a day  3 Bookings of a guest  4 Exit
Choice: 4
```

After the run, `SELECT * FROM ROOM;` gives:

```text
+--------+--------+------+
| RoomNo | Kind   | Rate |
+--------+--------+------+
|    101 | Single | 1800 |
|    102 | Double | 2600 |
|    103 | Double | 2600 |
+--------+--------+------+
```

After the run, `SELECT * FROM BOOKING;` gives:

```text
+-----------+--------+-------+------------+
| BookingNo | RoomNo | Guest | BDate      |
+-----------+--------+-------+------------+
|         1 |    102 | Farah | 2027-01-15 |
+-----------+--------+-------+------------+
```

## The flowchart of `free_rooms(day)`

Drawn from the program above, one box for each step, and walked box by box with the tests of the table below: it prints what `free_rooms()` prints and leaves the same tables. The orange path is the first test.

![Flowchart of free_rooms(day)](../../../assets/images/ch15/c15-idea-10.png){ width="560" }

## The test table

Rows 1 to 3 test the start; each was run on its own from the data of the start. Run them yourself and fill in the last column; then add a row for each step you write, before you write the next one (section 15.2).

| | Test | Typed | Expected | Got |
|---|---|---|---|---|
| 1 | Free on 2027-01-15 | `2 · 2027-01-15 · 4` | 101 and 103 (102 is booked) | |
| 2 | Free on 2027-01-16 | `2 · 2027-01-16 · 4` | All three rooms | |
| 3 | Choice `3` | `3 · 4` | `Not written yet`: your Step 3 | |
| 4 | *Your Step 3* | | | |
| 5 | *Your Step 3* | | | |
| 6 | *Your Step 4* | | | |

## What is left for you

**The rest of the menu.** The whole menu of the plan is 1 Book a room · 2 The free rooms of a day · 3 The bookings of a guest · 4 Exit. Not written yet: *1 Book a room* and *3 The bookings of a guest*.

**Make it yours.** The bill of a stay: the rate times the number of nights.

Then write the report under the eight headings of section 15.4, and keep the test table with it.

---

**© Anurag Gupta. Not to be reproduced without permission.** From the online companion of *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.3.
