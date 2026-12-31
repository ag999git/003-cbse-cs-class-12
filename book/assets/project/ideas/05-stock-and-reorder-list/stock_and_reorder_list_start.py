# Stock and reorder list: a start for the project (section 15.3)
# Steps 1 and 2 of the plan are done; the rest is your own work.
# Stock.dat: one pickled record for each item:
# [code, name, in stock, reorder level]
import pickle

FILE = "Stock.dat"

def ask_whole(prompt):
    """Ask until a whole number is typed, and return it."""
    while True:
        text = input(prompt)
        if text.isdigit():              # only the digits 0 to 9
            return int(text)
        print("Type a whole number, such as 3")

# ---- Step 1: add an item, and show every record (a test)
def add_item():
    """Add one item at the end of the file."""
    code = input("Code: ").upper()      # k101 -> K101
    name = input("Name: ")
    stock = ask_whole("In stock: ")
    level = ask_whole("Reorder level: ")
    with open(FILE, "ab") as f:         # "ab": add at the end
        pickle.dump([code, name, stock, level], f)
    print("Added", name)

def show_all():
    """Print every record of the file, one a line."""
    with open(FILE, "rb") as f:
        try:
            while True:
                print(pickle.load(f))
        except EOFError:                # the end of the file
            pass

# ---- Step 2: a sale: the stock goes down, never below 0
def sale():
    """Read every record, change one, write them all back."""
    code = input("Code: ")
    qty = ask_whole("Quantity sold: ")
    items = []
    with open(FILE, "rb") as f:
        try:
            while True:
                items.append(pickle.load(f))
        except EOFError:
            pass
    result = "No such item"
    for rec in items:
        if rec[0] == code.upper():
            if qty > rec[2]:            # more than there is
                result = "Only " + str(rec[2]) + " in stock"
            else:
                rec[2] = rec[2] - qty
                result = "Sold; " + str(rec[2]) + " left"
    with open(FILE, "wb") as f:         # "wb": write the list back
        for rec in items:
            pickle.dump(rec, f)
    print(result)

# ---- the menu: choice 3 is yours to write
while True:
    print("1 Add an item  2 A sale  3 Reorder list  4 Exit")
    print("0 Show every record (a test: take it out at the end)")
    choice = input("Choice: ")
    if choice == "1":
        add_item()
    elif choice == "2":
        sale()
    elif choice == "0":
        show_all()
    elif choice == "3":
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 0 to 4")
