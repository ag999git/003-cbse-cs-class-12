# Canteen orders: a start for the project (section 15.3)
# Steps 1 and 2 of the plan are done; the rest is your own work.
# Canteen.csv: a header row, then one row for each item of an
# order: time, item, quantity, price
import csv

FILE = "Canteen.csv"

def ask_whole(prompt):
    """Ask until a whole number is typed, and return it."""
    while True:
        text = input(prompt)
        if text.isdigit():              # only the digits 0 to 9
            return int(text)
        print("Type a whole number, such as 3")

# ---- Step 1: add an order, and read the file back (a test)
def add_order():
    """Add the items of one order, a row for each item."""
    time = input("Time (HH:MM): ")
    rows = []
    while True:
        item = input("Item (Enter alone to end): ")
        if item == "":
            break
        qty = ask_whole("Qty: ")
        price = ask_whole("Price: ")
        rows.append([time, item.title(), qty, price])
    with open(FILE, "a", newline="") as f:     # "a": at the end
        csv.writer(f).writerows(rows)
    print(len(rows), "rows added")

def show_all():
    """Print every row of the file."""
    with open(FILE, newline="") as f:
        for row in csv.reader(f):
            print(row)

# ---- Step 2: the total of each item
def item_totals():
    """Add up the amount of each item in a dictionary."""
    totals = {}                         # item -> amount
    with open(FILE, newline="") as f:
        rows = list(csv.reader(f))
    for row in rows[1:]:                # rows[0] is the header
        amount = int(row[2]) * int(row[3])
        totals[row[1]] = totals.get(row[1], 0) + amount
    for item in totals:
        print(item, totals[item])

# ---- the menu: choice 3 is yours to write
while True:
    print("1 Add an order  2 Item totals  3 Day's total  4 Exit")
    print("0 Show every row (a test: take it out at the end)")
    choice = input("Choice: ")
    if choice == "1":
        add_order()
    elif choice == "2":
        item_totals()
    elif choice == "0":
        show_all()
    elif choice == "3":
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 0 to 4")
