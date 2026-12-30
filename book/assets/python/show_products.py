# show the products of the store
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "SELECT PCode, PName, Price FROM PRODUCT"
cur.execute(query)
rows = cur.fetchall()
for row in rows:
    print(row[0], row[1], row[2])
print("Products found:", len(rows))
con.close()
