# Idea 8: Expense tracker, a start

*Chapter 15 · Section 15.3 · Idea 8 of Table 15.3 (for a family, or a student; Chapters 3, 6). Steps 1 and 2 of its plan on [Twelve ideas](../twelve-ideas.md#8-expense-tracker) are written and run here; every other part is yours. Every output was made by running the program with Python 3.12.*

!!! warning "A start, not a project"
    This page solves only the first two steps, so that you see how a project begins. The marks are for your own work (section 15.1): change the idea for a real user you have met, write every other step yourself, and say in the report (heading 8, Sources) that you started from this page.

**Downloads.** [expense_tracker_start.py](../../../assets/project/ideas/08-expense-tracker/expense_tracker_start.py){ download="expense_tracker_start.py" }, [Expenses.csv](../../../assets/project/ideas/08-expense-tracker/Expenses.csv){ download="Expenses.csv" }. Put them in one folder and run the program (F5 in IDLE).

## Step 1

`add_expense()` asks for the amount by `ask_whole()`, so that a word is never written into the file, and adds the row with `"a"` and `newline=""`.

## Step 2

`month_totals()` takes the month from the date with a slice, `row[0][:7]`, and adds up the amounts of each month in a dictionary.

## The start program

Steps 1 and 2 in full, with the menu. The choices not written yet say so.

```python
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
```

## A run

What was typed is shown after each prompt, as on the screen.

```text
1 Add an expense  2 Category totals  3 Month totals  4 Exit
0 Show every row (a test: take it out at the end)
Choice: 1
Date (YYYY-MM-DD): 2026-12-04
Category: travel
Amount: 90
Note: Metro
Added 90 for Travel
1 Add an expense  2 Category totals  3 Month totals  4 Exit
0 Show every row (a test: take it out at the end)
Choice: 3
2026-11 300
2026-12 270
1 Add an expense  2 Category totals  3 Month totals  4 Exit
0 Show every row (a test: take it out at the end)
Choice: 2
Not written yet: this part is yours
1 Add an expense  2 Category totals  3 Month totals  4 Exit
0 Show every row (a test: take it out at the end)
Choice: 4
```

`Expenses.csv` after the run:

```text
Date,Category,Amount,Note
2026-11-02,Food,240,Lunch
2026-11-05,Travel,60,Bus
2026-12-01,Food,180,Dinner
2026-12-04,Travel,90,Metro
```

## The flowchart of `month_totals()`

Drawn from the program above, one box for each step, and walked box by box with the tests of the table below: it prints what `month_totals()` prints and leaves the same files. The orange path is the first test.

![Flowchart of month_totals()](../../../assets/images/ch15/c15-idea-08.png){ width="420" }

## The test table

Rows 1 to 4 test the start; each was run on its own from the data of the start. Run them yourself and fill in the last column; then add a row for each step you write, before you write the next one (section 15.2).

| | Test | Typed | Expected | Got |
|---|---|---|---|---|
| 1 | Add an expense | `1 · 2026-12-04 · travel · 90 · Metro · 0 · 4` | A row at the end | |
| 2 | Amount `ninety` | `1 · 2026-12-04 · Travel · ninety · 90 · Metro · 4` | Asked again; then added | |
| 3 | Month totals | `3 · 4` | `2026-11 300`, `2026-12 180` | |
| 4 | Choice `2` | `2 · 4` | `Not written yet`: your Step 3 | |
| 5 | *Your Step 3* | | | |
| 6 | *Your Step 3* | | | |
| 7 | *Your Step 4* | | | |

## What is left for you

**The rest of the menu.** The whole menu of the plan is 1 Add an expense · 2 Total of each category · 3 Total of each month · 4 Exit. Not written yet: *2 Total of each category*.

**Make it yours.** A monthly limit for each category, and a warning when it is passed.

Then take out the test choice `0` of the menu, write the report under the eight headings of section 15.4, and keep the test table with it.

---

**© Anurag Gupta. Not to be reproduced without permission.** From the online companion of *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.3.
