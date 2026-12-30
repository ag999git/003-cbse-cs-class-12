# show my songs
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="MyList")
cur = con.cursor()
query = "SELECT * FROM SONG"
cur.execute(query)
rows = cur.fetchall()
for row in rows:
    print(row)
con.close()
