# The store's orders and GST invoice, with MySQL (a Class XII project)
# The table ORDERLINE has one row for each line of an order:
# line number, order number, item, category, quantity, price
import mysql.connector

GST = {"Clothing": 5, "Footwear": 12, "Bags": 18}  # per cent

def add_line(con):
    """Ask for one line of an order and add it to the table."""
    try:
        order = int(input("Order no: "))
        item = input("Item: ")
        category = input("Category: ").title()   # bags -> Bags
        if category not in GST:
            print("Category must be one of", list(GST))
            return
        qty = int(input("Quantity: "))
        price = int(input("Price: "))
    except ValueError:                       # a word, not a number
        print("Order no, quantity and price must be whole numbers")
        return
    cur = con.cursor()
    cur.execute("SELECT MAX(LineNo) FROM ORDERLINE")
    last = cur.fetchone()[0]                 # None: no line yet
    line = 1 if last is None else last + 1
    cur.execute("INSERT INTO ORDERLINE VALUES"
                " (%s, %s, %s, %s, %s, %s)",
                (line, order, item, category, qty, price))
    con.commit()                             # keep the new row
    print("Added to order", order)

def invoice(con):
    """Print the invoice of one order, grouped by category."""
    order = input("Order no: ")
    cur = con.cursor()
    cur.execute("SELECT Item, Qty, Price FROM ORDERLINE"
                " WHERE OrderNo = %s ORDER BY LineNo", (order,))
    rows = cur.fetchall()                    # a list of tuples
    if len(rows) == 0:
        print("No such order")
        return
    print("Invoice for order", order)
    for item, qty, price in rows:
        print(" ", item, qty, "x", price, "=", qty * price)
    cur.execute("SELECT Category, SUM(Qty * Price) FROM ORDERLINE"
                " WHERE OrderNo = %s GROUP BY Category"
                " ORDER BY MIN(LineNo)", (order,))
    to_pay = 0
    for category, amount in cur.fetchall():
        amount = int(amount)                 # SUM() gives a Decimal
        tax = amount * GST[category] / 100
        print(" ", category, amount, "+ GST",
              GST[category], "% =", round(tax, 2))
        to_pay = to_pay + amount + tax
    print("To pay:", round(to_pay, 2))

con = mysql.connector.connect(host="localhost", user="root",
                              password="your_password",
                              database="store")
while True:                                  # the menu
    print("1 Add a line  2 Invoice  3 Exit")
    choice = input("Choice: ")
    if choice == "1":
        add_line(con)
    elif choice == "2":
        invoice(con)
    elif choice == "3":
        break
    else:
        print("Choose 1 to 3")
con.close()
