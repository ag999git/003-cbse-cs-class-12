# cancel a booking
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="THEATRE")
cur = con.cursor()

num = int(input("Booking number: "))
cur.execute("SELECT * FROM BOOKING WHERE BookNo = %s", (num,))
row = cur.fetchone()
if row is None:
    print("No such booking")
else:
    print(row[1], "-", row[2], "seats on", row[3])
    sure = input("Cancel this booking (y/n)? ")
    if sure == "y":
        cur.execute("DELETE FROM BOOKING WHERE BookNo = %s", (num,))
        con.commit()
        print(cur.rowcount, "booking cancelled")
    else:
        print("Nothing is changed")
cur.execute("SELECT COUNT(*) FROM BOOKING")
print("Bookings in the table:", cur.fetchone()[0])
con.close()
