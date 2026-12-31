# The store's orders and GST invoice (a Class XII project)
# Orders.csv has one row for each line of an order:
# order number, item, category, quantity, price
import csv

FILE = "Orders.csv"
GST = {"Clothing": 5, "Footwear": 12, "Bags": 18}  # per cent

def add_line():
    """Ask for one line of an order and add it to the file."""
    order = input("Order no: ")
    item = input("Item: ")
    category = input("Category: ").title()   # bags -> Bags
    if category not in GST:
        print("Category must be one of", list(GST))
        return
    try:
        qty = int(input("Quantity: "))
        price = int(input("Price: "))
    except ValueError:                       # a word, not a number
        print("Quantity and price must be whole numbers")
        return
    with open(FILE, "a", newline="") as f:   # a: add at the end
        csv.writer(f).writerow([order, item, category, qty, price])
    print("Added to order", order)

def lines_of(order):
    """The rows of one order, as lists; [] if there are none."""
    rows = []
    try:
        with open(FILE, newline="") as f:
            for row in csv.reader(f):
                if row[0] == order:
                    rows.append(row)
    except FileNotFoundError:                # no order made yet
        print("No orders yet")
    return rows

def invoice():
    """Print the invoice of one order, grouped by category."""
    order = input("Order no: ")
    rows = lines_of(order)
    if len(rows) == 0:
        print("No such order")
        return
    print("Invoice for order", order)
    totals = {}                              # category: amount
    for no, item, category, qty, price in rows:
        amount = int(qty) * int(price)       # the file holds text
        print(" ", item, qty, "x", price, "=", amount)
        totals[category] = totals.get(category, 0) + amount
    to_pay = 0
    for category in totals:
        tax = totals[category] * GST[category] / 100
        print(" ", category, totals[category], "+ GST",
              GST[category], "% =", round(tax, 2))
        to_pay = to_pay + totals[category] + tax
    print("To pay:", round(to_pay, 2))

while True:                                  # the menu
    print("1 Add a line  2 Invoice  3 Exit")
    choice = input("Choice: ")
    if choice == "1":
        add_line()
    elif choice == "2":
        invoice()
    elif choice == "3":
        break
    else:
        print("Choose 1 to 3")
