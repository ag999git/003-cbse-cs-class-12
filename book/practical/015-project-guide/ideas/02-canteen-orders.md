# Idea 2: Canteen orders, a start

*Chapter 15 · Section 15.3 · Idea 2 of Table 15.3 (for the school canteen; Chapters 3, 6). Steps 1 and 2 of its plan on [Twelve ideas](../twelve-ideas.md#2-canteen-orders) are written and run here; every other part is yours. Every output was made by running the program with Python 3.12.*

!!! warning "A start, not a project"
    This page solves only the first two steps, so that you see how a project begins. The marks are for your own work (section 15.1): change the idea for a real user you have met, write every other step yourself, and say in the report (heading 8, Sources) that you started from this page.

**Downloads.** [canteen_orders_start.py](../../../assets/project/ideas/02-canteen-orders/canteen_orders_start.py){ download="canteen_orders_start.py" }, [Canteen.csv](../../../assets/project/ideas/02-canteen-orders/Canteen.csv){ download="Canteen.csv" }. Put them in one folder and run the program (F5 in IDLE).

## Step 1

`add_order()` asks for the items of one order until Enter is pressed alone, and adds a row for each with mode `"a"` and `newline=""` (Chapter 6). `show_all()` reads the file back.

## Step 2

`item_totals()` adds up the amount of each item in a dictionary, as section 6.7 counts; `get()` gives 0 for an item not met yet.

## The start program

Steps 1 and 2 in full, with the menu. The choices not written yet say so.

```python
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
```

## A run

What was typed is shown after each prompt, as on the screen.

```text
1 Add an order  2 Item totals  3 Day's total  4 Exit
0 Show every row (a test: take it out at the end)
Choice: 2
Samosa 75
Tea 10
1 Add an order  2 Item totals  3 Day's total  4 Exit
0 Show every row (a test: take it out at the end)
Choice: 1
Time (HH:MM): 10:20
Item (Enter alone to end): tea
Qty: 2
Price: 10
Item (Enter alone to end): 
1 rows added
1 Add an order  2 Item totals  3 Day's total  4 Exit
0 Show every row (a test: take it out at the end)
Choice: 2
Samosa 75
Tea 30
1 Add an order  2 Item totals  3 Day's total  4 Exit
0 Show every row (a test: take it out at the end)
Choice: 3
Not written yet: this part is yours
1 Add an order  2 Item totals  3 Day's total  4 Exit
0 Show every row (a test: take it out at the end)
Choice: 4
```

`Canteen.csv` after the run:

```text
Time,Item,Qty,Price
10:05,Samosa,2,15
10:07,Tea,1,10
10:12,Samosa,3,15
10:20,Tea,2,10
```

## The flowchart of `item_totals()`

Drawn from the program above, one box for each step, and walked box by box with the tests of the table below: it prints what `item_totals()` prints and leaves the same files. The orange path is the first test.

![Flowchart of item_totals()](../../../assets/images/ch15/c15-idea-02.png){ width="420" }

## The test table

Rows 1 to 4 test the start; each was run on its own from the data of the start. Run them yourself and fill in the last column; then add a row for each step you write, before you write the next one (section 15.2).

| | Test | Typed | Expected | Got |
|---|---|---|---|---|
| 1 | An order of two items | `1 · 10:30 · Samosa · 1 · 15 · Tea · 1 · 10 · Enter · 0 · 4` | `2 rows added`; two rows at the end | |
| 2 | Qty `two` | `1 · 10:30 · Tea · two · 2 · 10 · Enter · 4` | Asked again; then added | |
| 3 | Item totals | `2 · 4` | `Samosa 75`, `Tea 10` | |
| 4 | Choice `3` | `3 · 4` | `Not written yet`: your Step 3 | |
| 5 | *Your Step 3* | | | |
| 6 | *Your Step 3* | | | |
| 7 | *Your Step 4* | | | |

## What is left for you

**The rest of the menu.** The whole menu of the plan is 1 Add an order · 2 Total of each item · 3 Total of the day · 4 Exit. Not written yet: *3 Total of the day*.

**Make it yours.** The item sold most, and the busiest half hour.

Then take out the test choice `0` of the menu, write the report under the eight headings of section 15.4, and keep the test table with it.

---

**© Anurag Gupta. Not to be reproduced without permission.** From the online companion of *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.3.
