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
