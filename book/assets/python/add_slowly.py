# add a product slowly, and look at the table in between
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
cur = con.cursor()
query = "INSERT INTO PRODUCT VALUES ('P207', " \
        "'Cotton Kurta', 'Kurta', 'M', 999)"
cur.execute(query)
input("Executed. Look in MySQL, then press Enter: ")
con.commit()
input("Committed. Look again, then press Enter: ")
con.close()
