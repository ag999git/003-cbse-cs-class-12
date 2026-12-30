# show my films
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="MyList")
cur = con.cursor()
query = "SELECT * FROM FILM"
cur.execute(query)
rows = cur.fetchall()
for row in rows:
    print(row[0], row[1], row[2], "minutes")
con.close()
