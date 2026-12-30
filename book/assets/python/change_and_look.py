# change a price, and look at the table at once
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "UPDATE PRODUCT SET Price = 1599 WHERE PCode = 'P204'"
cur.execute(query)
con.commit()
print(cur.rowcount, "changed")

query = "SELECT PCode, PName, Price FROM PRODUCT"
cur.execute(query)
for row in cur.fetchall():
    print(row)
con.close()
