# Can Python talk to MySQL?
import mysql.connector
con = mysql.connector.connect(host="localhost",
    user="root", password="your_password",
    database="Store")
print("Connected:", con.is_connected())
con.close()
