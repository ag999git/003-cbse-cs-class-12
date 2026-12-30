# add donors until the user says no
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="BLOODBANK")
cur = con.cursor()

query = "INSERT INTO DONOR VALUES (%s, %s, %s, %s)"
again = "y"
while again == "y":
    num = int(input("Donor number: "))
    name = input("Name: ")
    group = input("Blood group: ")
    phone = input("Phone: ")
    try:
        cur.execute(query, (num, name, group, phone))
        con.commit()
        print("Added")
    except mysql.connector.Error:
        print("Not added: is the number", num, "used already?")
    again = input("Another donor (y/n)? ")

cur.execute("SELECT * FROM DONOR")
for row in cur.fetchall():
    print(row)
con.close()
