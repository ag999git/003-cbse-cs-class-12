# Idea 9: Gym members, a start

*Chapter 15 · Section 15.3 · Idea 9 of Table 15.3 (for a gym; Chapters 3, 6). Steps 1 and 2 of its plan on [Twelve ideas](../twelve-ideas.md#9-gym-members) are written and run here; every other part is yours. Every output was made by running the program with Python 3.12.*

!!! warning "A start, not a project"
    This page solves only the first two steps, so that you see how a project begins. The marks are for your own work (section 15.1): change the idea for a real user you have met, write every other step yourself, and say in the report (heading 8, Sources) that you started from this page.

**Downloads.** [gym_members_start.py](../../../assets/project/ideas/09-gym-members/gym_members_start.py){ download="gym_members_start.py" }, [Members.dat](../../../assets/project/ideas/09-gym-members/Members.dat){ download="Members.dat" }. Put them in one folder and run the program (F5 in IDLE). The `.dat` file is a binary file: open it only from Python.

## Step 1

`add_member()` adds a record with `"ab"`; `show_all()` reads the file back to the end.

## Step 2

`due(month)` reads the records one by one and prints those paid till a month before the one given. Strings of the form YYYY-MM compare in the order of the months.

## The start program

Steps 1 and 2 in full, with the menu. The choices not written yet say so.

```python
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
```

## A run

What was typed is shown after each prompt, as on the screen.

```text
1 Add a member  2 Pay a fee  3 Fees due  4 Exit
0 Show every record (a test: take it out at the end)
Choice: 1
Member id: 4
Name: Kabir
Monthly or Yearly: monthly
Paid till (YYYY-MM): 2026-10
Added Kabir
1 Add a member  2 Pay a fee  3 Fees due  4 Exit
0 Show every record (a test: take it out at the end)
Choice: 3
Month (YYYY-MM): 2026-12
3 Neha paid till 2026-11
4 Kabir paid till 2026-10
2 members to pay
1 Add a member  2 Pay a fee  3 Fees due  4 Exit
0 Show every record (a test: take it out at the end)
Choice: 4
```

`Members.dat` after the run, one record a line:

```text
[1, 'Riya', 'Monthly', '2026-12']
[2, 'Arjun', 'Yearly', '2027-10']
[3, 'Neha', 'Monthly', '2026-11']
[4, 'Kabir', 'Monthly', '2026-10']
```

## The flowchart of `due(month)`

Drawn from the program above, one box for each step, and walked box by box with the tests of the table below: it prints what `due()` prints and leaves the same files. The orange path is the first test.

![Flowchart of due(month)](../../../assets/images/ch15/c15-idea-09.png){ width="560" }

## The test table

Rows 1 to 4 test the start; each was run on its own from the data of the start. Run them yourself and fill in the last column; then add a row for each step you write, before you write the next one (section 15.2).

| | Test | Typed | Expected | Got |
|---|---|---|---|---|
| 1 | Add member 4 | `1 · 4 · Kabir · monthly · 2026-10 · 0 · 4` | Added; plan stored as `Monthly` | |
| 2 | Due in 2026-12 | `3 · 2026-12 · 4` | Neha only | |
| 3 | Due in 2027-11 | `3 · 2027-11 · 4` | All three | |
| 4 | Choice `2` | `2 · 4` | `Not written yet`: your Step 3 | |
| 5 | *Your Step 3* | | | |
| 6 | *Your Step 3* | | | |
| 7 | *Your Step 4* | | | |

## What is left for you

**The rest of the menu.** The whole menu of the plan is 1 Add a member · 2 Pay a fee · 3 Members whose fee is due · 4 Exit. Not written yet: *2 Pay a fee*.

**Make it yours.** The fee of each plan, and the amount the gym should collect this month.

Then take out the test choice `0` of the menu, write the report under the eight headings of section 15.4, and keep the test table with it.

---

**© Anurag Gupta. Not to be reproduced without permission.** From the online companion of *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.3.
