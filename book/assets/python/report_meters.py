# store a new meter reading
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="POWER")
cur = con.cursor()

num = int(input("Meter number: "))
cur.execute("SELECT * FROM METER WHERE MeterNo = %s", (num,))
row = cur.fetchone()
if row is None:
    print("No such meter")
else:
    print("Owner:", row[1], " Old reading:", row[2])
    new = int(input("New reading: "))
    if new < row[2]:
        print("The new reading cannot be less. Nothing is changed.")
    else:
        query = "UPDATE METER SET Reading = %s WHERE MeterNo = %s"
        cur.execute(query, (new, num))
        con.commit()
        print("Units used:", new - row[2])
con.close()
