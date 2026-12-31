# Expense tracker: a start for the project (section 15.3)
# Steps 1 and 2 of the plan are done; the rest is your own work.
# Expenses.csv: a header row, then one row for each expense:
# date (YYYY-MM-DD), category, amount, note
import csv

FILE = "Expenses.csv"

def ask_whole(prompt):
    """Ask until a whole number is typed, and return it."""
    while True:
        text = input(prompt)
        if text.isdigit():              # only the digits 0 to 9
            return int(text)
        print("Type a whole number, such as 3")

# ---- Step 1: add an expense, and read the file back (a test)
def add_expense():
    """Add one expense; the amount must be a whole number."""
    date = input("Date (YYYY-MM-DD): ")
    category = input("Category: ").title()   # food -> Food
    amount = ask_whole("Amount: ")
    note = input("Note: ")
    with open(FILE, "a", newline="") as f:     # "a": at the end
        csv.writer(f).writerow([date, category, amount, note])
    print("Added", amount, "for", category)

def show_all():
    """Print every row of the file."""
    with open(FILE, newline="") as f:
        for row in csv.reader(f):
            print(row)

# ---- Step 2: the total of each month
def month_totals():
    """Add up the amounts of each month in a dictionary."""
    totals = {}                         # "2026-11" -> amount
    with open(FILE, newline="") as f:
        rows = list(csv.reader(f))
    for row in rows[1:]:                # rows[0] is the header
        month = row[0][:7]              # "2026-11-02" -> "2026-11"
        totals[month] = totals.get(month, 0) + int(row[2])
    for month in totals:
        print(month, totals[month])

# ---- the menu: choice 2 is yours to write
while True:
    print("1 Add an expense  2 Category totals  3 Month totals"
          "  4 Exit")
    print("0 Show every row (a test: take it out at the end)")
    choice = input("Choice: ")
    if choice == "1":
        add_expense()
    elif choice == "3":
        month_totals()
    elif choice == "0":
        show_all()
    elif choice == "2":
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 0 to 4")
