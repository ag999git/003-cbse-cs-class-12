# Electricity bills: a start for the project (section 15.3)
# Steps 1 and 2 of the plan are done; the rest is your own work.
# Readings.csv: a header row, then the two meter readings of
# each house: house, previous, current
import csv

FILE = "Readings.csv"

# ---- Step 1: the units of a row, and the bill by slab
def units(row):
    """The units used: the current reading less the previous."""
    return int(row[2]) - int(row[1])

def bill(u):
    """100 units at 3, the next 100 at 5, the rest at 7."""
    if u <= 100:
        return u * 3
    elif u <= 200:
        return 300 + (u - 100) * 5      # 300: the first 100 units
    else:
        return 800 + (u - 200) * 7      # 800: the first 200 units

def test_bill():
    """bill() tried on the slabs: 150, 300, 550 and 1150."""
    for u in (50, 100, 150, 250):
        print(u, "units:", bill(u))

# ---- Step 2: the bill of every house
def all_bills():
    """Each house of the file, its units and its bill."""
    with open(FILE, newline="") as f:
        rows = list(csv.reader(f))
    for row in rows[1:]:                # rows[0] is the header
        u = units(row)
        print(row[0], u, "units, bill", bill(u))

# ---- the menu: choices 1 and 2 are yours to write
while True:
    print("1 Add a reading  2 Bill of a house  3 All bills  4 Exit")
    print("0 Test bill() (a test: take it out at the end)")
    choice = input("Choice: ")
    if choice == "3":
        all_bills()
    elif choice == "0":
        test_bill()
    elif choice in ("1", "2"):
        print("Not written yet: this part is yours")
    elif choice == "4":
        break
    else:
        print("Choose 0 to 4")
