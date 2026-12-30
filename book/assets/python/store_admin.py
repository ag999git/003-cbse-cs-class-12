# the store's admin menu, with six choices
import mysql.connector

def show_products():
    cur.execute("SELECT * FROM PRODUCT")
    for row in cur.fetchall():
        print(row[0], row[1], row[4])

def change_price():
    code = input("Code: ")
    price = int(input("New price: "))
    query = "UPDATE PRODUCT SET Price = %s " \
            "WHERE PCode = %s"
    cur.execute(query, (price, code))
    con.commit()
    print(cur.rowcount, "changed")

def delete_product():
    code = input("Code: ")
    query = "DELETE FROM PRODUCT WHERE PCode = %s"
    cur.execute(query, (code,))
    con.commit()
    print(cur.rowcount, "deleted")

def add_product():
    code = input("Code: ")
    name = input("Name: ")
    category = input("Category: ")
    size = input("Size: ")
    price = int(input("Price: "))
    query = "INSERT INTO PRODUCT VALUES " \
            "(%s, %s, %s, %s, %s)"
    cur.execute(query, (code, name, category, size, price))
    con.commit()
    print(cur.rowcount, "added")

def search_name():
    part = input("Part of the name: ")
    query = "SELECT * FROM PRODUCT WHERE PName LIKE %s"
    cur.execute(query, ("%" + part + "%",))
    rows = cur.fetchall()
    for row in rows:
        print(row[0], row[1], row[4])
    print(len(rows), "found")

try:
    con = mysql.connector.connect(host="localhost",
        user="root", password="your_password",
        database="Store")
    cur = con.cursor()
    menu = "1 Show 2 Price 3 Delete 4 Add 5 Search 6 Stop: "
    choice = ""
    while choice != "6":
        choice = input(menu)
        if choice == "1":
            show_products()
        elif choice == "2":
            change_price()
        elif choice == "3":
            delete_product()
        elif choice == "4":
            add_product()
        elif choice == "5":
            search_name()
    con.close()
except mysql.connector.Error:
    print("MySQL could not do this")
