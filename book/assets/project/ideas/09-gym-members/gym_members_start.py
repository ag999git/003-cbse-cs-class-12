# Gym members: a start for the project (section 15.3)
# Steps 1 and 2 of the plan are done; the rest is your own work.
# Members.dat: one pickled record for each member:
# [id, name, plan, paid till]; the month as YYYY-MM
import pickle

FILE = "Members.dat"

def ask_whole(prompt):
    """Ask until a whole number is typed, and return it."""
    while True:
        text = input(prompt)
        if text.isdigit():              # only the digits 0 to 9
            return int(text)
        print("Type a whole number, such as 3")

# ---- Step 1: add a member, and show every record (a test)
def add_member():
    """Add one member at the end of the file."""
    num = ask_whole("Member id: ")
    name = input("Name: ")
    plan = input("Monthly or Yearly: ").title()
    till = input("Paid till (YYYY-MM): ")
    with open(FILE, "ab") as f:         # "ab": add at the end
        pickle.dump([num, name, plan, till], f)
    print("Added", name)

def show_all():
    """Print every record of the file, one a line."""
    with open(FILE, "rb") as f:
        try:
            while True:
                print(pickle.load(f))
        except EOFError:                # the end of the file
            pass

# ---- Step 2: the members whose fee is due in a month
def due(month):
    """Members paid only till a month before the one given."""
    count = 0
    with open(FILE, "rb") as f:
        try:
            while True:
                rec = pickle.load(f)
                if rec[3] < month:      # "2026-11" < "2026-12"
                    print(rec[0], rec[1], "paid till", rec[3])
                    count = count + 1
        except EOFError:
            pass
    print(count, "members to pay")

# ---- the menu: choice 2 is yours to write
while True:
    print("1 Add a member  2 Pay a fee  3 Fees due  4 Exit")
    print("0 Show every record (a test: take it out at the end)")
    choice = input("Choice: ")
    if choice == "1":
        add_member()
    elif choice == "3":
        month = input("Month (YYYY-MM): ")
        due(month)
    elif choice == "0":
        show_all()
    elif choice == "2":
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 0 to 4")
