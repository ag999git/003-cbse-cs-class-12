# Idea 12: Electricity bills, a start

*Chapter 15 · Section 15.3 · Idea 12 of Table 15.3 (for a housing society; Chapters 3, 6). Steps 1 and 2 of its plan on [Twelve ideas](../twelve-ideas.md#12-electricity-bills) are written and run here; every other part is yours. Every output was made by running the program with Python 3.12.*

!!! warning "A start, not a project"
    This page solves only the first two steps, so that you see how a project begins. The marks are for your own work (section 15.1): change the idea for a real user you have met, write every other step yourself, and say in the report (heading 8, Sources) that you started from this page.

**Downloads.** [electricity_bills_start.py](../../../assets/project/ideas/12-electricity-bills/electricity_bills_start.py){ download="electricity_bills_start.py" }, [Readings.csv](../../../assets/project/ideas/12-electricity-bills/Readings.csv){ download="Readings.csv" }. Put them in one folder and run the program (F5 in IDLE).

## Step 1

`units(row)` is the current reading less the previous; `bill(u)` works out the bill slab by slab. `test_bill()` tries `bill()` on the four amounts of the plan before anything else is written.

## Step 2

`all_bills()` reads the file, leaves out the header, and prints each house with its units and its bill, using both functions of Step 1.

## The start program

Steps 1 and 2 in full, with the menu. The choices not written yet say so.

```python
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
```

## A run

What was typed is shown after each prompt, as on the screen.

```text
1 Add a reading  2 Bill of a house  3 All bills  4 Exit
0 Test bill() (a test: take it out at the end)
Choice: 0
50 units: 150
100 units: 300
150 units: 550
250 units: 1150
1 Add a reading  2 Bill of a house  3 All bills  4 Exit
0 Test bill() (a test: take it out at the end)
Choice: 3
A-101 175 units, bill 675
A-102 70 units, bill 210
B-201 280 units, bill 1360
1 Add a reading  2 Bill of a house  3 All bills  4 Exit
0 Test bill() (a test: take it out at the end)
Choice: 2
Not written yet: this part is yours
1 Add a reading  2 Bill of a house  3 All bills  4 Exit
0 Test bill() (a test: take it out at the end)
Choice: 4
```

`Readings.csv` after the run:

```text
House,Previous,Current
A-101,4210,4385
A-102,3120,3190
B-201,5600,5880
```

## The flowchart of `all_bills()`

Drawn from the program above, one box for each step, and walked box by box with the tests of the table below: it prints what `all_bills()` prints and leaves the same files. The orange path is the first test.

![Flowchart of all_bills()](../../../assets/images/ch15/c15-idea-12.png){ width="420" }

## The test table

Rows 1 to 3 test the start; each was run on its own from the data of the start. Run them yourself and fill in the last column; then add a row for each step you write, before you write the next one (section 15.2).

| | Test | Typed | Expected | Got |
|---|---|---|---|---|
| 1 | Test bill() | `0 · 4` | 150, 300, 550, 1150 | |
| 2 | All bills | `3 · 4` | A-101 675, A-102 210, B-201 1360 | |
| 3 | Choice `1` | `1 · 4` | `Not written yet`: your Step 3 | |
| 4 | *Your Step 3* | | | |
| 5 | *Your Step 3* | | | |
| 6 | *Your Step 4* | | | |

## What is left for you

**The rest of the menu.** The whole menu of the plan is 1 Add a reading · 2 The bill of a house · 3 Bills of all houses · 4 Exit. Not written yet: *1 Add a reading* and *2 The bill of a house*.

**Make it yours.** The slabs in a list at the top, so that new rates are one change.

Then take out the test choice `0` of the menu, write the report under the eight headings of section 15.4, and keep the test table with it.

---

**© Anurag Gupta. Not to be reproduced without permission.** From the online companion of *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.3.
