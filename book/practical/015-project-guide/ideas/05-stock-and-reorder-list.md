# Idea 5: Stock and reorder list, a start

*Chapter 15 · Section 15.3 · Idea 5 of Table 15.3 (for a small shop; Chapters 3, 6). Steps 1 and 2 of its plan on [Twelve ideas](../twelve-ideas.md#5-stock-and-reorder-list) are written and run here; every other part is yours. Every output was made by running the program with Python 3.12.*

!!! warning "A start, not a project"
    This page solves only the first two steps, so that you see how a project begins. The marks are for your own work (section 15.1): change the idea for a real user you have met, write every other step yourself, and say in the report (heading 8, Sources) that you started from this page.

**Downloads.** [stock_and_reorder_list_start.py](../../../assets/project/ideas/05-stock-and-reorder-list/stock_and_reorder_list_start.py){ download="stock_and_reorder_list_start.py" }, [Stock.dat](../../../assets/project/ideas/05-stock-and-reorder-list/Stock.dat){ download="Stock.dat" }. Put them in one folder and run the program (F5 in IDLE). The `.dat` file is a binary file: open it only from Python.

## Step 1

`add_item()` adds a record with `"ab"`; `show_all()` reads the file back to the end. A code typed in small letters is kept in capitals.

## Step 2

`sale()` is the update of section 6.5: every record into a list, one changed, the list written back with `"wb"`. A sale of more than is in stock is refused.

## The start program

Steps 1 and 2 in full, with the menu. The choices not written yet say so.

```python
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
```

## A run

What was typed is shown after each prompt, as on the screen.

```text
1 Add an item  2 A sale  3 Reorder list  4 Exit
0 Show every record (a test: take it out at the end)
Choice: 2
Code: J204
Quantity sold: 2
Sold; 1 left
1 Add an item  2 A sale  3 Reorder list  4 Exit
0 Show every record (a test: take it out at the end)
Choice: 2
Code: K101
Quantity sold: 20
Only 12 in stock
1 Add an item  2 A sale  3 Reorder list  4 Exit
0 Show every record (a test: take it out at the end)
Choice: 0
['K101', 'Kurta', 12, 5]
['J204', 'Jeans', 1, 4]
['C330', 'Cap', 0, 6]
1 Add an item  2 A sale  3 Reorder list  4 Exit
0 Show every record (a test: take it out at the end)
Choice: 3
Not written yet: this part is yours
1 Add an item  2 A sale  3 Reorder list  4 Exit
0 Show every record (a test: take it out at the end)
Choice: 4
```

`Stock.dat` after the run, one record a line:

```text
['K101', 'Kurta', 12, 5]
['J204', 'Jeans', 1, 4]
['C330', 'Cap', 0, 6]
```

## The flowchart of `sale()`

Drawn from the program above, one box for each step, and walked box by box with the tests of the table below: it prints what `sale()` prints and leaves the same files. The orange path is the first test.

![Flowchart of sale()](../../../assets/images/ch15/c15-idea-05.png){ width="560" }

## The test table

Rows 1 to 5 test the start; each was run on its own from the data of the start. Run them yourself and fill in the last column; then add a row for each step you write, before you write the next one (section 15.2).

| | Test | Typed | Expected | Got |
|---|---|---|---|---|
| 1 | Add item S110 | `1 · s110 · Scarf · 8 · 3 · 0 · 4` | Added; code stored as `S110` | |
| 2 | Sale of 2 J204 | `2 · J204 · 2 · 0 · 4` | `Sold; 1 left` | |
| 3 | Sale of 20 K101 | `2 · K101 · 20 · 4` | `Only 12 in stock`; nothing changed | |
| 4 | Sale of X999 | `2 · X999 · 1 · 4` | `No such item` | |
| 5 | Choice `3` | `3 · 4` | `Not written yet`: your Step 3 | |
| 6 | *Your Step 3* | | | |
| 7 | *Your Step 3* | | | |
| 8 | *Your Step 4* | | | |

## What is left for you

**The rest of the menu.** The whole menu of the plan is 1 Add an item · 2 A sale (the stock goes down) · 3 The reorder list · 4 Exit. Not written yet: *3 The reorder list*.

**Make it yours.** A purchase that raises the stock, and the value of the stock.

Then take out the test choice `0` of the menu, write the report under the eight headings of section 15.4, and keep the test table with it.

---

**© Anurag Gupta. Not to be reproduced without permission.** From the online companion of *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.3.
